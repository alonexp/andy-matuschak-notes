"""Shared helpers for the Andy Matuschak notes archive.

Standard-library only (Python 3.9+). No external packages, no credentials.
"""
from __future__ import annotations

import gzip
import hashlib
import html
import json
import re
import socket
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from html.parser import HTMLParser
from threading import Lock

BASE = "https://notes.andymatuschak.org"
SOURCE_URL = BASE + "/"
HOST = "notes.andymatuschak.org"

USER_AGENT = (
    "andy-matuschak-notes-archive/1.0 "
    "(low-rate archival mirror of public notes; https://github.com/alonexp)"
)

# Politeness settings: at most ~8.3 requests/second globally, 4 workers,
# 3 retries maximum with exponential backoff.
RATE_INTERVAL = 0.12
MAX_WORKERS = 4
MAX_ATTEMPTS = 4          # initial try + at most 3 retries
TIMEOUT = 30
RETRY_STATUSES = {429, 500, 502, 503, 504}
RETRY_BACKOFF = (1.0, 3.0, 7.0)


def iso_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_text(text: str) -> str:
    return sha256_bytes(text.encode("utf-8"))


class RateLimiter:
    """Global request pacer shared by all worker threads."""

    def __init__(self, interval: float = RATE_INTERVAL):
        self.interval = interval
        self.lock = Lock()
        self.next_slot = 0.0

    def wait(self) -> None:
        with self.lock:
            now = time.monotonic()
            slot = max(now, self.next_slot)
            self.next_slot = slot + self.interval
            delay = slot - now
        if delay > 0:
            time.sleep(delay)


class HttpResponse:
    __slots__ = ("url", "status", "body", "content_type", "attempts", "error", "fetched_at", "final_url")

    def __init__(self, url, status=None, body=b"", content_type=None, attempts=0, error=None,
                 fetched_at=None, final_url=None):
        self.url = url
        self.status = status
        self.body = body
        self.content_type = content_type
        self.attempts = attempts
        self.error = error
        self.fetched_at = fetched_at or iso_now()
        self.final_url = final_url or url

    def text(self) -> str:
        return self.body.decode("utf-8")


def http_get(url: str, limiter: RateLimiter) -> HttpResponse:
    """Fetch URL politely, returning a response even for HTTP errors.

    Retries only network errors and 429/5xx responses, at most MAX_ATTEMPTS
    total attempts, honouring Retry-After up to 30 seconds.
    """
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "text/html,application/json;q=0.9,*/*;q=0.8",
        "Accept-Encoding": "gzip",
        "Connection": "close",
    }
    last_status = None
    last_body = b""
    last_ct = None
    last_error = None
    last_url = url

    for attempt in range(1, MAX_ATTEMPTS + 1):
        limiter.wait()
        retry_after = None
        try:
            req = urllib.request.Request(url, headers=headers, method="GET")
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                body = resp.read()
                encoding = (resp.headers.get("Content-Encoding") or "").lower()
                if encoding == "gzip" and body:
                    body = gzip.decompress(body)
                return HttpResponse(
                    url=url,
                    status=resp.status,
                    body=body,
                    content_type=resp.headers.get("Content-Type"),
                    attempts=attempt,
                    error=None,
                    fetched_at=iso_now(),
                    final_url=resp.geturl(),
                )
        except urllib.error.HTTPError as exc:
            body = b""
            try:
                body = exc.read()
                encoding = (exc.headers.get("Content-Encoding") or "").lower() if exc.headers else ""
                if encoding == "gzip" and body:
                    body = gzip.decompress(body)
            except Exception:
                pass
            last_status = exc.code
            last_body = body
            last_ct = exc.headers.get("Content-Type") if exc.headers else None
            last_error = f"HTTP {exc.code} {exc.reason}"
            last_url = exc.geturl() if hasattr(exc, "geturl") else url
            if exc.code in RETRY_STATUSES and attempt < MAX_ATTEMPTS:
                ra = exc.headers.get("Retry-After") if exc.headers else None
                if ra:
                    try:
                        retry_after = min(30.0, max(0.0, float(ra)))
                    except ValueError:
                        retry_after = None
                time.sleep(retry_after if retry_after is not None else RETRY_BACKOFF[min(attempt - 1, len(RETRY_BACKOFF) - 1)])
                continue
            return HttpResponse(url=url, status=last_status, body=last_body, content_type=last_ct,
                                attempts=attempt, error=last_error, fetched_at=iso_now(), final_url=last_url)
        except (urllib.error.URLError, socket.timeout, TimeoutError, ConnectionError, OSError) as exc:
            last_error = f"{type(exc).__name__}: {exc}"
            if attempt < MAX_ATTEMPTS:
                time.sleep(RETRY_BACKOFF[min(attempt - 1, len(RETRY_BACKOFF) - 1)])
                continue
            return HttpResponse(url=url, status=0, body=b"", content_type=None, attempts=attempt,
                                error=last_error, fetched_at=iso_now(), final_url=url)

    return HttpResponse(url=url, status=last_status or 0, body=last_body, content_type=last_ct,
                        attempts=MAX_ATTEMPTS, error=last_error, fetched_at=iso_now(), final_url=last_url)


INITIAL_DATA_RE = re.compile(
    r'<script[^>]*id="notetower-initial-data"[^>]*>(.*?)</script>', re.DOTALL
)


def extract_initial_data_json(html_text: str) -> str:
    match = INITIAL_DATA_RE.search(html_text)
    if not match:
        raise ValueError("notetower-initial-data script not found in HTML")
    return match.group(1)


def extract_initial_data(html_text: str) -> dict:
    return json.loads(extract_initial_data_json(html_text))


def parse_note_page(body: bytes, expected_slug: str | None = None) -> dict:
    """Return (note_cache_key, data_dict, full_initial_data) from a note HTML page."""
    text = body.decode("utf-8")
    initial = extract_initial_data(text)
    cache = initial.get("noteCache") or {}
    if not isinstance(cache, dict) or not cache:
        raise ValueError("noteCache missing or empty in initial data")
    if expected_slug and expected_slug in cache:
        key = expected_slug
    elif len(cache) == 1:
        key = next(iter(cache))
    else:
        raise ValueError(f"cannot identify note entry in noteCache keys={list(cache)[:5]}")
    entry = cache[key]
    if not isinstance(entry, dict):
        raise ValueError(f"noteCache entry is not an object: {type(entry)}")
    if "error" in entry and "data" not in entry:
        raise ValueError(f"noteCache entry has error: {entry.get('error')!r}")
    data = entry.get("data")
    if not isinstance(data, dict):
        raise ValueError("noteCache entry has no data object")
    required = ("slug", "title", "contentMarkdown")
    for field in required:
        if field not in data:
            raise ValueError(f"note data missing field {field!r}")
    return key, data, initial


# ---------------------------------------------------------------------------
# Link / markdown extraction
# ---------------------------------------------------------------------------

WIKILINK_RE = re.compile(r"\[\[(.*?)\]\]", re.DOTALL)

# Matches inline Markdown links and images. The URL part supports one level
# of balanced parentheses (common in Wikipedia URLs) and optional titles.
MD_LINK_RE = re.compile(
    r"(?P<bang>!?)\[(?P<text>[^\]]*)\]\((?P<inner>(?:[^()\n]|\([^()\n]*\))*)\)"
)

AUTOLINK_RE = re.compile(r"<(?P<url>(?:https?://|mailto:)[^>\s]+)>")

FENCE_RE = re.compile(r"(?m)^(?P<indent>[ \t]*)(?P<fence>`{3,}|~{3,})[^\n]*\n.*?\n(?P=indent)(?P=fence)[ \t]*$", re.DOTALL)


def mask_code(text: str) -> str:
    """Blank out fenced code blocks and inline code spans so links inside code are not counted."""
    def blank(match: re.Match) -> str:
        return re.sub(r"[^\n]", " ", match.group(0))

    masked = FENCE_RE.sub(blank, text)
    # Inline code spans (same number of backticks on both sides), never across newlines.
    def blank_inline(match: re.Match) -> str:
        return re.sub(r"[^\n]", " ", match.group(0))

    masked = re.sub(r"(`+)([^\n`]*?)\1", blank_inline, masked)
    return masked


def parse_wikilinks(content: str) -> list[dict]:
    """Parse [[target:::title]] links, preserving every occurrence."""
    out = []
    for idx, match in enumerate(WIKILINK_RE.finditer(content)):
        inner = match.group(1)
        if ":::" in inner:
            raw_target, display = inner.split(":::", 1)
        elif "|" in inner:
            raw_target, display = inner.split("|", 1)
        else:
            raw_target, display = inner, None
        out.append({
            "index": idx,
            "raw_inner": inner,
            "raw_target": raw_target.strip(),
            "display_title": display.strip() if display is not None else None,
        })
    return out


def _split_url_and_title(inner: str) -> tuple[str, str | None]:
    inner = inner.strip()
    if inner.startswith("<") and ">" in inner:
        end = inner.index(">")
        url = inner[1:end]
        title = inner[end + 1:].strip() or None
        return url, title
    parts = inner.split(None, 1)
    if not parts:
        return "", None
    url = parts[0]
    title = parts[1].strip() if len(parts) > 1 else None
    if title and len(title) >= 2 and title[0] == title[-1] and title[0] in "\"'":
        title = title[1:-1]
    return url, title


def parse_markdown_links(content: str) -> tuple[list[dict], list[dict]]:
    """Return (markdown_links, autolinks). Images are included in markdown_links with kind=image."""
    masked = mask_code(content)
    links = []
    spans = []
    for match in MD_LINK_RE.finditer(masked):
        inner = match.group("inner")
        url, title = _split_url_and_title(inner)
        if not url:
            continue
        kind = "image" if match.group("bang") == "!" else "link"
        links.append({
            "kind": kind,
            "text": match.group("text"),
            "url": url,
            "title": title,
            "raw": content[match.start():match.end()],
            "start": match.start(),
            "end": match.end(),
        })
        spans.append((match.start(), match.end()))
    autolinks = []
    for match in AUTOLINK_RE.finditer(masked):
        if any(s <= match.start() < e for s, e in spans):
            continue
        autolinks.append({
            "kind": "autolink",
            "url": match.group("url"),
            "text": match.group("url"),
            "raw": content[match.start():match.end()],
            "start": match.start(),
            "end": match.end(),
        })
    return links, autolinks


MD_ESCAPE_RE = re.compile(r"\\([!-/:-@\[-`{-~])")


def unescape_markdown(text: str) -> str:
    """Undo Markdown backslash escapes (e.g. \\/ -> /), used for alias lookups."""
    return MD_ESCAPE_RE.sub(r"\1", text)


def resolve_wikilink_target(raw_target: str, live_set: set, alias_map: dict, special_aliases: dict) -> tuple[str | None, str | None]:
    """Resolve a [[target:::title]] target to a canonical live slug.

    Resolution order mirrors the site's own behavior: direct slug, known title/
    alias in /notes/manifest.json, then Markdown-unescaped variants.
    Returns (canonical_slug, method) or (None, None).
    """
    candidates = [raw_target]
    unescaped = unescape_markdown(raw_target)
    if unescaped != raw_target:
        candidates.append(unescaped)
    for cand in candidates:
        if cand in special_aliases and special_aliases[cand] in live_set:
            return special_aliases[cand], "special_alias"
        if cand in live_set:
            return cand, "slug"
        if cand in alias_map and alias_map[cand] in live_set:
            return alias_map[cand], "alias"
        title_like = cand.replace("_", " ")
        if title_like in live_set:
            return title_like, "slug_space"
        if title_like in alias_map and alias_map[title_like] in live_set:
            return alias_map[title_like], "alias_space"
        decoded = urllib.parse.unquote(cand)
        if decoded in live_set:
            return decoded, "slug_urldecoded"
        if decoded in alias_map and alias_map[decoded] in live_set:
            return alias_map[decoded], "alias_urldecoded"
    return None, None


def title_probe_url(raw_target: str) -> str:
    """Build the URL the site uses for a title-style reference (spaces -> underscores)."""
    title = unescape_markdown(raw_target)
    title = re.sub(r" - \d{4}-\d{2}-\d{2}_\d{4}", "", title)
    path = title.replace(" ", "_")
    return BASE + "/" + urllib.parse.quote(path, safe="")


def is_external_url(url: str) -> bool:
    lower = url.lower()
    if lower.startswith(("http://", "https://", "mailto:", "ftp://", "tel:")):
        return True
    if lower.startswith("//"):
        return True
    return False


def resolve_asset_url(raw_url: str, page_url: str) -> str:
    """Resolve relative asset URLs the way a browser would against the note page."""
    return urllib.parse.urljoin(page_url, raw_url)


def asset_extension(url: str) -> str:
    path = urllib.parse.urlparse(url).path
    base = path.rsplit("/", 1)[-1]
    if "." in base:
        return base.rsplit(".", 1)[-1].lower()
    return ""


# ---------------------------------------------------------------------------
# Rendered HTML text extraction (for sampling against Markdown)
# ---------------------------------------------------------------------------

BLOCK_TAGS = {
    "p", "div", "h1", "h2", "h3", "h4", "h5", "h6", "li", "ul", "ol",
    "blockquote", "pre", "tr", "br", "hr", "section", "table", "figure",
    "figcaption", "dl", "dt", "dd",
}


class _MarkdownContainerTextParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_target = False
        self.target_found = False
        self.depth = 0
        self.skip_depth = 0
        self.parts: list[str] = []

    def handle_starttag(self, tag, attrs):
        attrs_d = dict(attrs)
        if not self.in_target:
            if tag == "div" and "MarkdownContainer" in (attrs_d.get("class") or ""):
                self.in_target = True
                self.target_found = True
                self.depth = 1
            return
        if tag == "div":
            self.depth += 1
        if tag in ("style", "script"):
            self.skip_depth += 1
        if tag in BLOCK_TAGS:
            self.parts.append("\n")
        if tag == "img":
            self.parts.append(" ")

    def handle_startendtag(self, tag, attrs):
        if self.in_target and tag in BLOCK_TAGS:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if not self.in_target:
            return
        if tag in ("style", "script") and self.skip_depth > 0:
            self.skip_depth -= 1
        if tag in BLOCK_TAGS and tag not in ("br", "hr"):
            self.parts.append("\n")
        if tag == "div":
            self.depth -= 1
            if self.depth == 0:
                self.in_target = False

    def handle_data(self, data):
        if self.in_target and self.skip_depth == 0:
            self.parts.append(data)


def extract_rendered_note_text(html_text: str) -> tuple[str, bool]:
    parser = _MarkdownContainerTextParser()
    parser.feed(html_text)
    text = "".join(parser.parts)
    text = re.sub(r"\s+", " ", text).strip()
    return text, parser.target_found


def markdown_to_plain_text(md: str) -> str:
    """Best-effort plain-text rendering of contentMarkdown for comparison only."""
    t = FENCE_RE.sub(lambda m: re.sub(r"^[ \t]*(`{3,}|~{3,})[^\n]*\n|\n[ \t]*(`{3,}|~{3,})[ \t]*$", "", m.group(0)), md)
    # Images contribute no text in HTML rendering (alt is an attribute).
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)
    t = re.sub(r"<img\b[^>]*>", "", t, flags=re.IGNORECASE)
    # Wikilinks render as their display title (or target if no title).
    def wiki_repl(m):
        inner = m.group(1)
        if ":::" in inner:
            return inner.split(":::", 1)[1]
        if "|" in inner:
            return inner.split("|", 1)[1]
        return inner
    t = WIKILINK_RE.sub(wiki_repl, t)
    # Markdown links render as their text.
    t = re.sub(r"(?<!!)\[([^\]]*)\]\((?:[^()\n]|\([^()\n]*\))*\)", r"\1", t)
    # Autolinks render as the URL text.
    t = re.sub(r"<((?:https?://|mailto:)[^>\s]+)>", r"\1", t)
    # Inline code.
    t = re.sub(r"(`+)([^`\n]*?)\1", r"\2", t)
    # Headings, blockquotes, list markers, horizontal rules.
    t = re.sub(r"^\s{0,3}#{1,6}\s+", "", t, flags=re.M)
    t = re.sub(r"^\s{0,3}>\s?", "", t, flags=re.M)
    t = re.sub(r"^\s*[-*+]\s+", "", t, flags=re.M)
    t = re.sub(r"^\s*\d+[.)]\s+", "", t, flags=re.M)
    t = re.sub(r"^\s*[-*_]\s*[-*_]\s*[-*_][-*_\s]*$", "", t, flags=re.M)
    # Emphasis markers.
    t = t.replace("**", "").replace("__", "")
    t = re.sub(r"(?<![\w*])\*(?!\s)([^*\n]+?)\*(?![\w*])", r"\1", t)
    t = re.sub(r"(?<![\w_])_(?!\s)([^_\n]+?)_(?![\w_])", r"\1", t)
    # Remaining HTML tags (e.g. <br>) become spaces.
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t)
    return re.sub(r"\s+", " ", t).strip()


def token_coverage(md_plain: str, rendered: str) -> dict:
    """Multiset token recall of markdown-derived text in rendered text."""
    a = Counter(re.findall(r"\w+", md_plain, re.UNICODE))
    b = Counter(re.findall(r"\w+", rendered, re.UNICODE))
    total = sum(a.values())
    matched = sum((a & b).values())
    missing = a - b
    extra = b - a
    md_tokens = [w for w in re.findall(r"\w+", md_plain, re.UNICODE) if w]
    rd_tokens = [w for w in re.findall(r"\w+", rendered, re.UNICODE) if w]
    tail_match = False
    if md_tokens and rd_tokens:
        tail = md_tokens[-min(6, len(md_tokens)):]
        tail_match = rd_tokens[-len(tail):] == tail
    return {
        "md_tokens": total,
        "rendered_tokens": sum(b.values()),
        "matched_tokens": matched,
        "coverage": (matched / total) if total else 1.0,
        "missing_tokens": missing.most_common(12),
        "extra_tokens": extra.most_common(12),
        "tail_match": tail_match,
    }


# ---------------------------------------------------------------------------
# Content stats
# ---------------------------------------------------------------------------

def content_stats(content: str) -> dict:
    lines = content.split("\n")
    non_empty_lines = [line for line in lines if line.strip()]
    # Blank-line-separated paragraph blocks.
    blocks = 0
    in_block = False
    for line in lines:
        if line.strip():
            if not in_block:
                blocks += 1
                in_block = True
        else:
            in_block = False
    masked = mask_code(content)
    stats = {
        "chars": len(content),
        "bytes": len(content.encode("utf-8")),
        "lines": len(lines),
        "nonempty_lines": len(non_empty_lines),
        "paragraphs": blocks,
        "headings": len(re.findall(r"(?m)^\s{0,3}#{1,6}\s+", masked)),
        "list_items": len(re.findall(r"(?m)^\s*(?:[-*+]|\d+[.)])\s+", masked)),
        "blockquotes": len(re.findall(r"(?m)^\s{0,3}>\s?", masked)),
        "code_fences": len(re.findall(r"(?m)^\s*(?:`{3,}|~{3,})", content)),
        "internal_links": len(WIKILINK_RE.findall(content)),
        "markdown_images": len(re.findall(r"!\[[^\]]*\]\([^)]*\)", content)),
        "trailing_newlines": len(content) - len(content.rstrip("\n")),
        "ends_with_newline": content.endswith("\n"),
        "contains_replacement_char": "\ufffd" in content,
        "contains_nul": "\x00" in content,
    }
    return stats


def front_matter_bytes(title: str, slug: str, source_url: str, fetched_at: str) -> bytes:
    fm = (
        "---\n"
        f"title: {json.dumps(title, ensure_ascii=False)}\n"
        f"slug: {json.dumps(slug, ensure_ascii=False)}\n"
        f"source_url: {json.dumps(source_url, ensure_ascii=False)}\n"
        f"fetched_at: {json.dumps(fetched_at, ensure_ascii=False)}\n"
        "---\n\n"
    )
    return fm.encode("utf-8")


SAFE_SLUG_RE = re.compile(r"^[A-Za-z0-9_-]+$")


def safe_filename_component(name: str) -> str:
    name = urllib.parse.unquote(name)
    name = name.replace("\\", "/")
    parts = [p for p in name.split("/") if p not in ("", ".", "..")]
    cleaned = []
    for part in parts:
        part = re.sub(r'[<>:"|?*\x00-\x1f]', "_", part)
        part = part.strip(" .") or "_"
        cleaned.append(part)
    return "/".join(cleaned)
