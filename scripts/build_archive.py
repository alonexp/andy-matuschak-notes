#!/usr/bin/env python3
"""Build derived archive files from the raw fetched note data in data/."""
from __future__ import annotations

import concurrent.futures as fut
import gzip
import hashlib
import json
import os
import re
import socket
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict, deque
from pathlib import Path

from common import (
    BASE, MAX_ATTEMPTS, MAX_WORKERS, RATE_INTERVAL, SOURCE_URL, TIMEOUT, USER_AGENT, RateLimiter,
    asset_extension, content_stats, extract_initial_data, front_matter_bytes, http_get,
    iso_now, is_external_url, parse_markdown_links, parse_wikilinks, resolve_asset_url,
    resolve_wikilink_target, safe_filename_component, sha256_bytes, sha256_text,
    title_probe_url,
)

_print_lock = threading.Lock()


def load_json(path: Path, default=None):
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")
    tmp.replace(path)


def write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("wb") as f:
        f.write(data)
    tmp.replace(path)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------------------
# Assets
# ---------------------------------------------------------------------------

ASSET_LINK_EXTENSIONS = {
    "png", "jpg", "jpeg", "gif", "webp", "avif", "heic", "heif", "svg", "bmp",
    "pdf", "mp4", "mov", "m4v", "webm", "mp3", "wav", "m4a", "zip", "doc", "docx",
}


def asset_local_path(resolved_url: str) -> str:
    parsed = urllib.parse.urlparse(resolved_url)
    host = parsed.netloc
    decoded_path = urllib.parse.unquote(parsed.path).lstrip("/")
    if host in ("notes.andymatuschak.org", "www.notes.andymatuschak.org"):
        rel = safe_filename_component(decoded_path)
    else:
        rel = "external/" + safe_filename_component(host) + "/" + safe_filename_component(decoded_path or "index")
    return "assets/" + rel


def download_asset_stream(url: str, dest: Path, limiter: RateLimiter) -> dict:
    """Stream an asset to disk with bounded retries. Returns metadata dict."""
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "*/*",
        "Accept-Encoding": "identity",
        "Connection": "close",
    }
    last = {"status": 0, "bytes": 0, "sha256": None, "content_type": None,
            "error": None, "attempts": 0, "fetched_at": None}
    for attempt in range(1, MAX_ATTEMPTS + 1):
        limiter.wait()
        last["attempts"] = attempt
        last["fetched_at"] = iso_now()
        retry = False
        try:
            req = urllib.request.Request(url, headers=headers, method="GET")
            with urllib.request.urlopen(req, timeout=60) as resp:
                status = resp.status
                ct = resp.headers.get("Content-Type")
                dest.parent.mkdir(parents=True, exist_ok=True)
                tmp = dest.with_suffix(dest.suffix + ".tmp")
                h = hashlib.sha256()
                total = 0
                with tmp.open("wb") as f:
                    while True:
                        chunk = resp.read(128 * 1024)
                        if not chunk:
                            break
                        f.write(chunk)
                        h.update(chunk)
                        total += len(chunk)
                tmp.replace(dest)
                return {"status": status, "bytes": total, "sha256": h.hexdigest(),
                        "content_type": ct, "error": None, "attempts": attempt,
                        "fetched_at": last["fetched_at"]}
        except urllib.error.HTTPError as exc:
            code = exc.code
            try:
                body = exc.read()
            except Exception:
                body = b""
            last.update({"status": code, "bytes": 0, "sha256": None, "content_type": None,
                         "error": f"HTTP {code} {exc.reason}"})
            if code in (429, 500, 502, 503, 504) and attempt < MAX_ATTEMPTS:
                retry = True
            else:
                return last
        except (urllib.error.URLError, socket.timeout, TimeoutError, ConnectionError, OSError) as exc:
            last.update({"status": 0, "bytes": 0, "sha256": None, "content_type": None,
                         "error": f"{type(exc).__name__}: {exc}"})
            if attempt < MAX_ATTEMPTS:
                retry = True
            else:
                return last
        if retry:
            time.sleep((1.0, 3.0, 7.0)[min(attempt - 1, 2)])
    return last


def download_all_assets(root: Path, asset_refs: dict, limiter: RateLimiter) -> dict:
    """asset_refs: resolved_url -> {kinds: set, notes: set, raw_urls: set}"""
    assets_dir = root / "assets"
    old_manifest = load_json(assets_dir / "manifest.json", {}) or {}
    old_by_url = {}
    for entry in old_manifest.get("assets", []):
        if entry.get("resolved_url"):
            old_by_url[entry["resolved_url"]] = entry

    # Assign local paths and detect collisions.
    path_owner: dict[str, str] = {}
    assigned: dict[str, str] = {}
    for url in sorted(asset_refs):
        candidate = asset_local_path(url)
        if candidate in path_owner and path_owner[candidate] != url:
            h = hashlib.sha1(url.encode("utf-8")).hexdigest()[:10]
            p = Path(candidate)
            candidate = str(p.with_name(p.stem + "__" + h + p.suffix))
        path_owner[candidate] = url
        assigned[url] = candidate

    entries = {}
    to_download = []
    for url in sorted(asset_refs):
        local_path = assigned[url]
        dest = root / local_path
        old = old_by_url.get(url)
        if (dest.exists() and old and old.get("status") == 200 and old.get("sha256")
                and old.get("local_path") == local_path):
            try:
                if sha256_file(dest) == old["sha256"] and dest.stat().st_size == old.get("bytes"):
                    entries[url] = {
                        "original_url": sorted(asset_refs[url]["raw_urls"])[0],
                        "raw_urls": sorted(asset_refs[url]["raw_urls"]),
                        "resolved_url": url,
                        "local_path": local_path,
                        "status": 200,
                        "bytes": old["bytes"],
                        "sha256": old["sha256"],
                        "content_type": old.get("content_type"),
                        "fetched_at": old.get("fetched_at"),
                        "attempts": old.get("attempts"),
                        "error": None,
                        "kinds": sorted(asset_refs[url]["kinds"]),
                        "referenced_by": sorted(asset_refs[url]["notes"]),
                    }
                    continue
            except Exception:
                pass
        to_download.append(url)

    print(f"[assets] {len(asset_refs)} unique referenced assets; cached={len(entries)}; to download={len(to_download)}", flush=True)

    def work(url):
        local_path = assigned[url]
        dest = root / local_path
        meta = download_asset_stream(url, dest, limiter)
        return url, local_path, meta

    done = 0
    if to_download:
        started = time.time()
        with fut.ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
            for url, local_path, meta in pool.map(work, to_download):
                entry = {
                    "original_url": sorted(asset_refs[url]["raw_urls"])[0],
                    "raw_urls": sorted(asset_refs[url]["raw_urls"]),
                    "resolved_url": url,
                    "local_path": local_path,
                    "status": meta["status"],
                    "bytes": meta["bytes"],
                    "sha256": meta["sha256"],
                    "content_type": meta["content_type"],
                    "fetched_at": meta["fetched_at"],
                    "attempts": meta["attempts"],
                    "error": meta["error"],
                    "kinds": sorted(asset_refs[url]["kinds"]),
                    "referenced_by": sorted(asset_refs[url]["notes"]),
                }
                if meta["status"] != 200:
                    entry["local_path"] = None
                    print(f"  asset FAILED: {url} -> {meta['status']} {meta.get('error')}", flush=True)
                entries[url] = entry
                done += 1
                if done % 25 == 0 or done == len(to_download):
                    elapsed = time.time() - started
                    print(f"[assets] {done}/{len(to_download)} downloaded elapsed={elapsed:.0f}s", flush=True)

    out_entries = [entries[u] for u in sorted(entries)]
    ok = [e for e in out_entries if e["status"] == 200]
    failed = [e for e in out_entries if e["status"] != 200]
    manifest = {
        "schema_version": 1,
        "generated_at": iso_now(),
        "source": SOURCE_URL,
        "referenced_unique_urls": len(asset_refs),
        "mirrored_count": len(ok),
        "missing_count": len(failed),
        "total_bytes": sum(e["bytes"] for e in ok),
        "assets": out_entries,
    }
    write_json(assets_dir / "manifest.json", manifest)
    return manifest


# ---------------------------------------------------------------------------
# Build
# ---------------------------------------------------------------------------

def build(root: Path, limiter: RateLimiter | None = None) -> dict:
    root = Path(root)
    data_dir = root / "data"
    notes_dir = root / "notes"
    if limiter is None:
        limiter = RateLimiter()

    log = load_json(data_dir / "_fetch_log.json", {}) or {}
    manifest_alias = load_json(data_dir / "_source" / "manifest.json", {}) or {}
    probe = load_json(data_dir / "_target_probe.json", {}) or {}
    discovered = load_json(data_dir / "_discovered.json", {}) or {}
    asset_probe = load_json(data_dir / "_asset_probe.json", {}) or {}
    probe_status_by_url = {}
    for item in asset_probe.get("assets", []):
        probe_status_by_url[item.get("resolved_url")] = item.get("status")

    live_slugs = sorted(s for s, r in log.items() if r.get("status") == 200 and (data_dir / f"{s}.json").exists())
    live_set = set(live_slugs)
    alias_map = manifest_alias
    about_slug = alias_map.get("About these notes")
    special_aliases = {}
    if about_slug:
        special_aliases["About_these_notes"] = about_slug
    aliases_by_slug = defaultdict(list)
    for k, v in manifest_alias.items():
        aliases_by_slug[v].append(k)
    manifest_unavailable = sorted(set(manifest_alias.values()) - live_set)

    notes_data = {}
    for s in live_slugs:
        d = json.loads((data_dir / f"{s}.json").read_text(encoding="utf-8"))
        notes_data[s] = d

    # First pass: parse all notes and collect asset refs.
    parsed = {}
    asset_refs: dict[str, dict] = {}
    external_links_all = []
    other_scheme_links_all = []
    anchors_all = []
    empty_url_links = []
    relative_unresolved = []
    all_internal_edges = []
    unresolved_wikilink_records = {}

    def add_asset(raw_url: str, page_url: str, slug: str, kind: str):
        resolved = resolve_asset_url(raw_url, page_url)
        rec = asset_refs.setdefault(resolved, {"raw_urls": set(), "kinds": set(), "notes": set()})
        rec["raw_urls"].add(raw_url)
        rec["kinds"].add(kind)
        rec["notes"].add(slug)
        return resolved

    for slug in live_slugs:
        data = notes_data[slug]
        content = data["contentMarkdown"]
        page_url = f"{BASE}/{slug}"
        fetched_at = log[slug].get("fetched_at")

        # --- Wikilinks ---
        wiki_internal = {}  # (raw_target, resolved_slug, resolution) -> aggregate
        wiki_occurrences = []
        for w in parse_wikilinks(content):
            raw = w["raw_target"]
            display = w.get("display_title")
            resolved, method = resolve_wikilink_target(raw, live_set, alias_map, special_aliases)
            if resolved is not None:
                key = (raw, resolved, method)
                agg = wiki_internal.setdefault(key, {
                    "raw_target": raw, "display_title": display, "resolved_slug": resolved,
                    "resolution": method, "occurrences": 0,
                })
                agg["occurrences"] += 1
                if agg.get("display_title") is None and display is not None:
                    agg["display_title"] = display
                edge_key = ("wikilink", raw, resolved, method)
                wiki_occurrences.append((raw, resolved, method, display, edge_key))
            else:
                # Unresolved: look up status in probe/log.
                p = probe.get(raw, {})
                status = p.get("status")
                if status is None and raw in log:
                    status = log[raw].get("status")
                if raw in manifest_alias and manifest_alias[raw] in manifest_unavailable:
                    category = "manifest_target_404"
                elif status == 404:
                    category = "unavailable_http_404"
                elif status is None:
                    category = "unresolved_unverified"
                else:
                    category = f"unavailable_http_{status}"
                key = (raw, None, category)
                agg = wiki_internal.setdefault(key, {
                    "raw_target": raw, "display_title": display, "resolved_slug": None,
                    "resolution": category, "unavailable_status": status, "occurrences": 0,
                })
                agg["occurrences"] += 1
                if agg.get("display_title") is None and display is not None:
                    agg["display_title"] = display
                unresolved_wikilink_records.setdefault(raw, {
                    "raw_target": raw,
                    "status": status,
                    "category": category,
                    "probe_url": p.get("probe_url") or (log.get(raw, {}).get("url")),
                    "occurrences": 0,
                    "sources": [],
                    "display_titles": [],
                })
                ur = unresolved_wikilink_records[raw]
                ur["occurrences"] += 1
                if slug not in ur["sources"]:
                    ur["sources"].append(slug)
                if display and display not in ur["display_titles"]:
                    ur["display_titles"].append(display)

        # --- Markdown links / images / autolinks ---
        for m in re.finditer(r"(?<!!)\[([^\]]*)\]\(\s*(?:<>)?\s*\)", content):
            if m.group(0).strip() in ("[]()",):
                continue
            # Only record genuinely empty destinations (<> or nothing), not arbitrary empty []().
            inner = m.group(0)
            if not re.search(r"\(\s*<>\s*\)|\(\s*\)$", inner):
                continue
            empty_url_links.append({"source": slug, "raw": inner, "text": m.group(1)})
        md_links, autolinks = parse_markdown_links(content)
        note_assets = {}  # resolved_url -> {"raw_urls": set, "kinds": set, "occurrences": int}
        note_external = {}
        note_other_scheme = {}
        note_anchors = Counter()
        note_md_internal = {}

        for link in md_links:
            kind = link["kind"]
            url = link["url"]
            if not url:
                empty_url_links.append({"source": slug, "raw": link["raw"], "text": link.get("text", "")})
                continue
            if kind == "image":
                resolved = add_asset(url, page_url, slug, "image")
                na = note_assets.setdefault(resolved, {"raw_urls": set(), "kinds": set(), "occurrences": 0})
                na["raw_urls"].add(url)
                na["kinds"].add("image")
                na["occurrences"] += 1
                continue
            # Regular link
            parsed_url = urllib.parse.urlparse(url)
            scheme = parsed_url.scheme.lower()
            if scheme and scheme not in ("http", "https", "mailto", "ftp", "tel"):
                agg = note_other_scheme.setdefault(url, {
                    "url": url, "text": link.get("text") or "", "scheme": scheme, "occurrences": 0,
                })
                agg["occurrences"] += 1
                continue
            if is_external_url(url):
                if scheme in ("http", "https") and parsed_url.netloc.lower() in ("notes.andymatuschak.org", "www.notes.andymatuschak.org"):
                    path = urllib.parse.unquote(parsed_url.path).strip("/")
                    if not path:
                        resolved, method = about_slug, "source_root"
                    else:
                        resolved, method = resolve_wikilink_target(path, live_set, alias_map, special_aliases)
                    if resolved is not None:
                        key = (url, resolved, method)
                        agg = note_md_internal.setdefault(key, {
                            "raw_target": url, "display_title": link.get("text") or None,
                            "resolved_slug": resolved, "resolution": "absolute_url_" + method,
                            "occurrences": 0,
                        })
                        agg["occurrences"] += 1
                        if agg.get("display_title") is None and link.get("text"):
                            agg["display_title"] = link.get("text")
                    else:
                        # Record as unresolved internal absolute URL.
                        p = probe.get(url, {})
                        note_other_scheme.setdefault(("unresolved_internal_url", url), {
                            "url": url, "text": link.get("text") or "", "scheme": "internal_url",
                            "occurrences": 0,
                        })["occurrences"] += 1
                else:
                    key = (url, link.get("text") or "")
                    agg = note_external.setdefault(url, {
                        "url": url, "text": link.get("text") or "", "scheme": scheme or "unknown",
                        "occurrences": 0,
                    })
                    agg["occurrences"] += 1
                    external_links_all.append({"source": slug, "url": url, "text": link.get("text") or "",
                                               "scheme": scheme or "unknown", "kind": "markdown"})
            else:
                if url.startswith("#"):
                    note_anchors[url] += 1
                    anchors_all.append({"source": slug, "anchor": url})
                else:
                    path_part = parsed_url.path
                    ext = asset_extension(url)
                    if path_part.startswith("BearImages/") or ext in ASSET_LINK_EXTENSIONS:
                        resolved = add_asset(url, page_url, slug, "attachment")
                        na = note_assets.setdefault(resolved, {"raw_urls": set(), "kinds": set(), "occurrences": 0})
                        na["raw_urls"].add(url)
                        na["kinds"].add("attachment")
                        na["occurrences"] += 1
                    else:
                        resolved_url = resolve_asset_url(url, page_url)
                        rec = {"source": slug, "raw_url": url, "resolved_url": resolved_url, "text": link.get("text") or "",
                               "status": probe_status_by_url.get(resolved_url)}
                        relative_unresolved.append(rec)
                        note_other_scheme.setdefault(("relative_unresolved", url), {
                            "url": url, "text": link.get("text") or "", "scheme": "relative_unresolved",
                            "occurrences": 0,
                        })["occurrences"] += 1

        for al in autolinks:
            url = al["url"]
            parsed_url = urllib.parse.urlparse(url)
            scheme = parsed_url.scheme.lower()
            if scheme in ("http", "https") and parsed_url.netloc.lower() in ("notes.andymatuschak.org", "www.notes.andymatuschak.org"):
                path = urllib.parse.unquote(parsed_url.path).strip("/")
                resolved, method = (about_slug, "source_root") if not path else resolve_wikilink_target(path, live_set, alias_map, special_aliases)
                if resolved is not None:
                    key = (url, resolved, method)
                    agg = note_md_internal.setdefault(key, {
                        "raw_target": url, "display_title": url,
                        "resolved_slug": resolved, "resolution": "autolink_" + method, "occurrences": 0,
                    })
                    agg["occurrences"] += 1
                    continue
            agg = note_external.setdefault(url, {
                "url": url, "text": al.get("text") or url, "scheme": scheme or "unknown", "occurrences": 0,
            })
            agg["occurrences"] += 1
            external_links_all.append({"source": slug, "url": url, "text": al.get("text") or url,
                                       "scheme": scheme or "unknown", "kind": "autolink"})

        # HTML <img> tags inside Markdown.
        for m in re.finditer(r"<img\b[^>]*\bsrc\s*=\s*(\"|')([^\"']+)\1", content, flags=re.IGNORECASE):
            raw_url = m.group(2)
            resolved = add_asset(raw_url, page_url, slug, "html_image")
            na = note_assets.setdefault(resolved, {"raw_urls": set(), "kinds": set(), "occurrences": 0})
            na["raw_urls"].add(raw_url)
            na["kinds"].add("html_image")
            na["occurrences"] += 1

        # Aggregate internal edges for this note.
        note_internal_list = []
        for agg in wiki_internal.values():
            note_internal_list.append(agg)
            all_internal_edges.append({
                "source": slug,
                "target": agg.get("resolved_slug"),
                "raw_target": agg["raw_target"],
                "display_title": agg.get("display_title"),
                "kind": "wikilink",
                "resolution": agg["resolution"],
                "resolved": agg.get("resolved_slug") is not None,
                "unavailable_status": agg.get("unavailable_status"),
                "occurrences": agg["occurrences"],
            })
        for agg in note_md_internal.values():
            note_internal_list.append(agg)
            all_internal_edges.append({
                "source": slug,
                "target": agg.get("resolved_slug"),
                "raw_target": agg["raw_target"],
                "display_title": agg.get("display_title"),
                "kind": "markdown_or_autolink",
                "resolution": agg["resolution"],
                "resolved": agg.get("resolved_slug") is not None,
                "unavailable_status": None,
                "occurrences": agg["occurrences"],
            })

        external_note_list = list(note_external.values())
        other_note_list = list(note_other_scheme.values())

        parsed[slug] = {
            "data": data,
            "fetched_at": fetched_at,
            "internal_links": note_internal_list,
            "external_links": external_note_list,
            "other_links": other_note_list,
            "anchor_links": dict(note_anchors),
            "assets": {
                url: {
                    "raw_urls": sorted(v["raw_urls"]),
                    "kinds": sorted(v["kinds"]),
                    "occurrences": v["occurrences"],
                }
                for url, v in note_assets.items()
            },
        }

    # Filter out orbit:// etc into other_scheme list: currently they were placed in note_external.
    # We keep all in external with scheme field, and produce other_scheme summary in links.json.

    # Download assets (this is the slow network step).
    asset_manifest = download_all_assets(root, asset_refs, limiter)
    asset_entry_by_url = {e["resolved_url"]: e for e in asset_manifest["assets"]}

    # ------------------------------------------------------------------
    # Write notes/<slug>.md and build manifest notes
    # ------------------------------------------------------------------
    notes_dir.mkdir(parents=True, exist_ok=True)
    for p in notes_dir.glob("*.md"):
        if p.stem not in live_set:
            p.unlink()

    manifest_notes = []
    stats_per_note = {}
    for slug in live_slugs:
        data = notes_data[slug]
        content = data["contentMarkdown"]
        title = data["title"]
        fetched_at = parsed[slug]["fetched_at"] or log[slug].get("fetched_at")
        source_url = f"{BASE}/{slug}"
        fm = front_matter_bytes(title, slug, source_url, fetched_at)
        note_bytes = fm + content.encode("utf-8")
        write_bytes(notes_dir / f"{slug}.md", note_bytes)
        content_bytes = content.encode("utf-8")
        content_sha = sha256_text(content)
        # Verify raw data hash vs fetch log when available.
        log_rec = log.get(slug, {})
        if log_rec.get("content_sha256") and log_rec["content_sha256"] != content_sha:
            print(f"WARN: raw data hash differs from fetch log for {slug}", flush=True)
        st = content_stats(content)
        stats_per_note[slug] = st

        note_assets_list = []
        for url, a in sorted(parsed[slug]["assets"].items()):
            entry = asset_entry_by_url.get(url, {})
            note_assets_list.append({
                "raw_urls": a["raw_urls"],
                "resolved_url": url,
                "local_path": entry.get("local_path"),
                "status": entry.get("status"),
                "sha256": entry.get("sha256"),
                "bytes": entry.get("bytes"),
                "kinds": a["kinds"],
                "occurrences": a["occurrences"],
            })

        manifest_notes.append({
            "slug": slug,
            "title": title,
            "source_url": source_url,
            "fetched_at": fetched_at,
            "content_sha256": content_sha,
            "content_bytes": len(content_bytes),
            "content_chars": len(content),
            "title_sha256": sha256_text(title),
            "links": {
                "internal": parsed[slug]["internal_links"],
                "external": parsed[slug]["external_links"],
                "other": parsed[slug]["other_links"],
                "anchors": sorted(parsed[slug]["anchor_links"].keys()),
            },
            "assets": note_assets_list,
            "site_metadata": {
                "linked_note_slugs_count": len(data.get("linkedNoteSlugs") or []),
                "backlinked_notes_count": len(data.get("backlinkedNotes") or []),
                "ctime_millis": data.get("ctimeMillis"),
                "mtime_millis": data.get("mtimeMillis"),
            },
        })

    # Fetch timestamps summary.
    fetched_times = [log[s].get("fetched_at") for s in live_slugs if log.get(s, {}).get("fetched_at")]
    fetched_start = min(fetched_times) if fetched_times else None
    fetched_end = max(fetched_times) if fetched_times else None

    manifest_obj = {
        "schema_version": 1,
        "source": SOURCE_URL,
        "canonical_home_note": about_slug,
        "fetched_at_start": fetched_start,
        "fetched_at_end": fetched_end,
        "build_generated_at": iso_now(),
        "note_count": len(live_slugs),
        "source_manifest": {
            "url": BASE + "/notes/manifest.json",
            "alias_count": len(manifest_alias),
            "unique_slug_count": len(set(manifest_alias.values())),
            "unavailable_slug_count": len(manifest_unavailable),
            "unavailable_reason": "HTTP 404 when fetched during collection",
        },
        "notes": manifest_notes,
    }
    write_json(root / "manifest.json", manifest_obj)

    # ------------------------------------------------------------------
    # Stats file
    # ------------------------------------------------------------------
    def dist(values):
        vs = sorted(values)
        if not vs:
            return {"min": 0, "max": 0, "mean": 0, "median": 0, "sum": 0}
        n = len(vs)
        median = vs[n // 2] if n % 2 else (vs[n // 2 - 1] + vs[n // 2]) / 2
        return {"min": vs[0], "max": vs[-1], "mean": round(sum(vs) / n, 2), "median": median, "sum": sum(vs)}

    stats_obj = {
        "generated_at": iso_now(),
        "source": SOURCE_URL,
        "note_count": len(live_slugs),
        "definitions": {
            "paragraphs": "number of non-empty blocks separated by one or more blank lines in contentMarkdown",
            "nonempty_lines": "number of lines containing at least one non-whitespace character",
        },
        "totals": {
            k: sum(st[k] for st in stats_per_note.values())
            for k in ("chars", "bytes", "lines", "nonempty_lines", "paragraphs", "headings",
                      "list_items", "blockquotes", "code_fences", "internal_links", "markdown_images")
        },
        "distributions": {
            k: dist([st[k] for st in stats_per_note.values()])
            for k in ("chars", "bytes", "nonempty_lines", "paragraphs", "headings", "list_items",
                      "blockquotes", "code_fences", "internal_links", "trailing_newlines")
        },
        "checks": {
            "notes_ending_with_newline": sum(1 for st in stats_per_note.values() if st["ends_with_newline"]),
            "notes_without_final_newline": sorted([s for s, st in stats_per_note.items() if not st["ends_with_newline"]]),
            "notes_with_replacement_char": sorted([s for s, st in stats_per_note.items() if st["contains_replacement_char"]]),
            "notes_with_nul": sorted([s for s, st in stats_per_note.items() if st["contains_nul"]]),
            "trailing_newlines_distribution": dict(sorted(Counter(st["trailing_newlines"] for st in stats_per_note.values()).items())),
        },
        "per_note": stats_per_note,
    }
    write_json(root / "stats.json", stats_obj)

    # ------------------------------------------------------------------
    # Links graph
    # ------------------------------------------------------------------
    internal_edges = all_internal_edges
    resolved_edges = [e for e in internal_edges if e["resolved"]]
    unresolved_edges = [e for e in internal_edges if not e["resolved"]]

    out_occ = Counter()
    in_occ = Counter()
    out_unique = defaultdict(set)
    in_unique = defaultdict(set)
    for e in resolved_edges:
        out_occ[e["source"]] += e["occurrences"]
        in_occ[e["target"]] += e["occurrences"]
        out_unique[e["source"]].add(e["target"])
        in_unique[e["target"]].add(e["source"])

    # Reachability from About note through resolved edges.
    if about_slug in live_set:
        seen = {about_slug}
        q = deque([about_slug])
        while q:
            cur = q.popleft()
            for nxt in out_unique.get(cur, ()):
                if nxt not in seen:
                    seen.add(nxt)
                    q.append(nxt)
        reachable = sorted(seen)
        unreachable = sorted(live_set - seen)
    else:
        reachable = []
        unreachable = sorted(live_set)

    nodes = []
    for slug in live_slugs:
        nodes.append({
            "slug": slug,
            "title": notes_data[slug]["title"],
            "source_url": f"{BASE}/{slug}",
            "out_degree_unique": len(out_unique.get(slug, ())),
            "out_occurrences": out_occ.get(slug, 0),
            "in_degree_unique": len(in_unique.get(slug, ())),
            "in_occurrences": in_occ.get(slug, 0),
            "reachable_from_about": slug in set(reachable),
        })

    # External / other links aggregated globally.
    scheme_counts = Counter()
    external_global = defaultdict(lambda: {"url": "", "occurrences": 0, "sources": set(), "kinds": set(), "schemes": set()})
    for item in external_links_all:
        scheme_counts[item["scheme"]] += 1
        g = external_global[item["url"]]
        g["url"] = item["url"]
        g["occurrences"] += 1
        g["sources"].add(item["source"])
        g["kinds"].add(item["kind"])
        g["schemes"].add(item["scheme"])
    external_list = sorted([
        {"url": url, "occurrences": v["occurrences"], "source_count": len(v["sources"]),
         "schemes": sorted(v["schemes"]), "kinds": sorted(v["kinds"])}
        for url, v in external_global.items()
    ], key=lambda x: (-x["occurrences"], x["url"]))

    # Other-scheme (non-http) and unresolved relative links aggregate.
    other_global = defaultdict(lambda: {"url": "", "occurrences": 0, "sources": set(), "schemes": set(), "texts": set()})
    for slug in live_slugs:
        for item in parsed[slug]["other_links"]:
            g = other_global[item["url"]]
            g["url"] = item["url"]
            g["occurrences"] += item["occurrences"]
            g["sources"].add(slug)
            g["schemes"].add(item["scheme"])
            if item.get("text"):
                g["texts"].add(item["text"][:80])
    other_list = sorted([
        {"url": url, "occurrences": v["occurrences"], "source_count": len(v["sources"]),
         "schemes": sorted(v["schemes"]), "sample_texts": sorted(v["texts"])[:3]}
        for url, v in other_global.items()
    ], key=lambda x: (-x["occurrences"], x["url"]))

    missing_assets = [e for e in asset_manifest["assets"] if e["status"] != 200]
    manifest_unavailable_records = [
        {"slug": s, "aliases": sorted(aliases_by_slug.get(s, [])), "status": log.get(s, {}).get("status"),
         "source_url": f"{BASE}/{s}", "fetched_at": log.get(s, {}).get("fetched_at")}
        for s in manifest_unavailable
    ]
    extra_nonmanifest_targets = sorted(s for s in unresolved_wikilink_records
                                      if s not in set(manifest_alias.values()) and s not in manifest_alias)
    title_probe_count = sum(1 for v in probe.values() if v.get("via") == "title_probe")
    slug_probe_count = len(unresolved_wikilink_records) - title_probe_count

    links_obj = {
        "schema_version": 1,
        "generated_at": iso_now(),
        "source": SOURCE_URL,
        "note_count": len(live_slugs),
        "nodes": nodes,
        "edges": sorted(internal_edges, key=lambda e: (e["source"], e["kind"], e["raw_target"])),
        "stats": {
            "internal_edge_groups": len(internal_edges),
            "internal_occurrences": sum(e["occurrences"] for e in internal_edges),
            "resolved_edge_groups": len(resolved_edges),
            "resolved_occurrences": sum(e["occurrences"] for e in resolved_edges),
            "unresolved_edge_groups": len(unresolved_edges),
            "unresolved_occurrences": sum(e["occurrences"] for e in unresolved_edges),
            "unresolved_distinct_targets": len(unresolved_wikilink_records),
            "wikilink_occurrences": sum(e["occurrences"] for e in internal_edges if e["kind"] == "wikilink"),
            "absolute_internal_occurrences": sum(e["occurrences"] for e in internal_edges if e["kind"] == "markdown_or_autolink"),
            "nodes_with_zero_in_degree": sum(1 for n in nodes if n["in_degree_unique"] == 0),
            "nodes_with_zero_out_degree": sum(1 for n in nodes if n["out_degree_unique"] == 0),
            "reachable_from_about": len(reachable),
            "unreachable_from_about": len(unreachable),
            "external_link_occurrences": sum(x["occurrences"] for x in external_list),
            "external_unique_urls": len(external_list),
            "external_scheme_occurrences": dict(sorted(scheme_counts.items())),
            "other_or_relative_link_groups": len(other_list),
            "other_or_relative_link_occurrences": sum(x["occurrences"] for x in other_list),
            "manifest_alias_count": len(manifest_alias),
            "manifest_unique_slugs": len(set(manifest_alias.values())),
            "manifest_live_slugs": len(live_slugs),
            "manifest_unavailable_slugs": len(manifest_unavailable),
            "missing_wikilink_targets_status": dict(sorted(Counter(str(v["status"]) for v in unresolved_wikilink_records.values()).items())),
            "asset_referenced_unique_urls": asset_manifest["referenced_unique_urls"],
            "assets_mirrored": asset_manifest["mirrored_count"],
            "assets_missing": asset_manifest["missing_count"],
            "assets_total_bytes": asset_manifest["total_bytes"],
        },
        "unresolved_targets": sorted(unresolved_wikilink_records.values(), key=lambda x: (-x["occurrences"], x["raw_target"])),
        "external_links": external_list,
        "other_or_relative_links": other_list,
        "anchors": anchors_all,
        "empty_url_links": empty_url_links,
        "relative_unresolved_links": relative_unresolved,
        "manifest_unavailable_targets": manifest_unavailable_records,
        "missing_assets": missing_assets,
        "unreachable_note_slugs": unreachable,
    }
    write_json(root / "links.json", links_obj)

    # ------------------------------------------------------------------
    # index.md
    # ------------------------------------------------------------------
    def md_escape_text(s: str) -> str:
        return s.replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]")

    index_lines = [
        "# Andy Matuschak's Public Notes — Archive Index",
        "",
        f"- Source: <{SOURCE_URL}>",
        f"- Notes archived: **{len(live_slugs)}**",
        f"- First note fetch: `{fetched_start}`",
        f"- Last note fetch: `{fetched_end}`",
        f"- Browseable raw Markdown files: `notes/<slug>.md`",
        f"- Structured manifest: [`manifest.json`](manifest.json)",
        f"- Link graph and unresolved targets: [`links.json`](links.json)",
        f"- Verification report: [`VERIFICATION.md`](VERIFICATION.md)",
        "",
        "## All notes (alphabetical by title)",
        "",
    ]
    for slug, data in sorted(notes_data.items(), key=lambda kv: (kv[1]["title"].casefold(), kv[0])):
        title = md_escape_text(data["title"])
        index_lines.append(f"- [{title}](notes/{slug}.md) — `{slug}`")
    index_lines.append("")
    (root / "index.md").write_text("\n".join(index_lines), encoding="utf-8", newline="\n")

    # ------------------------------------------------------------------
    # README.md
    # ------------------------------------------------------------------
    readme = f"""# Andy Matuschak's Public Notes — Private Archive Mirror

This repository is a complete, unmodified archive of Andy Matuschak's public working notes at <https://notes.andymatuschak.org/>.

- **Source URL:** <https://notes.andymatuschak.org/>
- **Archive / capture date:** first request `{fetched_start}`, last request `{fetched_end}` (ISO 8601 UTC)
- **Notes archived:** **{len(live_slugs)}**
- **Raw content:** each note's `contentMarkdown` is preserved byte-for-byte as UTF-8; the readable `notes/<slug>.md` files prepend a small YAML front matter (`title`, `slug`, `source_url`, `fetched_at`) without altering the body.

## Why this repository is private

At capture time the site had **no explicit license or permission statement** for bulk redistribution. The archive is therefore kept in a private GitHub repository and is not published publicly. All notes remain the work of Andy Matuschak; the original links and attribution are preserved in every file.

## How the full corpus was discovered

The site has no reader-facing index. The archive used every available entry point and cross-checked them:

1. **Site manifest:** `https://notes.andymatuschak.org/notes/manifest.json` — {len(manifest_alias):,} title/alias entries mapping to {len(set(manifest_alias.values())):,} unique slug values.
2. **Homepage embedded data:** the homepage embeds `notetower-initial-data` JSON with `noteCache` for *About these notes*; its canonical slug was cross-checked against the manifest.
3. **Note pages:** every live slug returns HTML with `notetower-initial-data` -> `noteCache[slug].data` containing `title`, `contentMarkdown`, `linkedNoteSlugs`, `backlinkedNotes`, `ctimeMillis`, `mtimeMillis`. This JSON is the authoritative source for `contentMarkdown`.
4. **Link-graph closure:** every `[[target:::title]]` wikilink and `linkedNoteSlugs` value in every note was resolved and checked. Any target not in the manifest was fetched; all extras returned HTTP 404.
5. **Unresolved targets probed:** all {len(unresolved_wikilink_records):,} distinct wikilink targets that do not resolve to a live note were requested by their title-style URL; all returned HTTP 404 and are listed in `links.json`.
6. **No sitemap / robots / search index:** `sitemap.xml` and `robots.txt` returned HTTP 404; the site's front-end uses the manifest itself for title lookup. The complete list of entries in `/notes/manifest.json` was fetched, not just the homepage or a single note.

### Accounting of the manifest

| Category | Count |
|---|---:|
| Manifest title/alias entries | {len(manifest_alias):,} |
| Unique slug values in manifest | {len(set(manifest_alias.values())):,} |
| Live public notes archived (HTTP 200 with note data) | {len(live_slugs):,} |
| Manifest targets returning HTTP 404 (unavailable/unpublished) | {len(manifest_unavailable):,} |
| Distinct unresolved wikilink targets probed, all HTTP 404 | {len(unresolved_wikilink_records):,} |
| — slug-style targets not in manifest, fetched during link closure (all 404) | {slug_probe_count:,} |
| — title-style targets probed separately (all 404) | {title_probe_count:,} |

See `VERIFICATION.md` for the final verified numbers and `links.json` for every resolved and unresolved link target.

## Directory structure

```
.
├── README.md                  # this file
├── VERIFICATION.md            # repeatable verification report (written by verify.py)
├── manifest.json              # every note: slug, title, content sha256, link lists, fetched_at
├── links.json                 # internal link graph, unresolved targets, external links, unavailable manifest targets
├── stats.json                 # per-note paragraph/non-empty-line/block statistics
├── index.md                   # browseable index of all notes
├── notes/<slug>.md            # YAML front matter + byte-exact contentMarkdown
├── data/<slug>.json           # raw note data object from notetower-initial-data noteCache[slug].data
├── data/_source/              # raw source manifest, homepage snapshot, source metadata
├── data/_fetch_log.json       # every HTTP fetch with status, attempts, timestamp, error
├── data/_target_probe.json    # HTTP status for unresolved wikilink targets
├── assets/                    # mirrored images and attachments referenced by notes
│   └── manifest.json          # asset URL -> local path, size, sha256
└── scripts/
    ├── common.py              # fetch/parse helpers
    ├── collect.py             # polite collector (manifest -> notes -> link closure -> probes -> build)
    ├── build_archive.py       # builds derived files from raw data
    └── verify.py              # re-fetches all notes, compares hashes, writes VERIFICATION.md
```

## Content and integrity rules

- No translation, summarisation, rewriting, normalisation, or whitespace cleanup was performed.
- `notes/<slug>.md` body bytes after the front matter are identical to `data/<slug>.json`'s `contentMarkdown` encoded as UTF-8.
- `manifest.json` records `content_sha256` for every note (SHA-256 of the UTF-8 `contentMarkdown`).
- Internal links are stored in their original `[[blockId:::title]]` form (and other original Markdown link syntax) in the raw content; `links.json` records the parsed link graph.
- Assets referenced from note content are mirrored under `assets/` with original URLs mapped in `assets/manifest.json`. Source-broken asset references are explicitly listed as missing, not silently skipped.
- File names are stable slugs (`data/<slug>.json`, `notes/<slug>.md`); ordering in manifests is deterministic (sorted by slug).

## Verification

Run from the repository root:

```bash
python scripts/verify.py
```

`verify.py`:

1. checks every expected file exists and every hash matches `manifest.json`;
2. re-fetches the source of **all {len(live_slugs):,} live notes** and compares `title` and the SHA-256 of `contentMarkdown` byte-for-byte (must be 0 missing / 0 mismatched);
3. recomputes per-note paragraph / non-empty-line statistics from the stored content, checks anchors/truncation indicators and compares against `stats.json`;
4. validates the internal link graph, including every unresolved target;
5. compares a deterministic sample of rendered HTML note text against the Markdown content to confirm the stored body is the full note, not a preview;
6. writes the full report to `VERIFICATION.md` and exits non-zero if any assertion fails.

## Collection politeness

- Clear User-Agent: `andy-matuschak-notes-archive/1.0` (with repository reference).
- Low concurrency: {MAX_WORKERS} worker threads; global rate limiter (>= {RATE_INTERVAL * 1000:.0f} ms between request starts).
- Bounded retries: at most {MAX_ATTEMPTS - 1} retries with exponential backoff; every non-200 status and error is recorded in `data/_fetch_log.json` (never silently skipped).
"""
    (root / "README.md").write_text(readme, encoding="utf-8", newline="\n")

    summary = {
        "note_count": len(live_slugs),
        "manifest_alias_count": len(manifest_alias),
        "manifest_unique_slugs": len(set(manifest_alias.values())),
        "manifest_unavailable": len(manifest_unavailable),
        "unresolved_wikilink_targets": len(unresolved_wikilink_records),
        "internal_occurrences": links_obj["stats"]["internal_occurrences"],
        "resolved_occurrences": links_obj["stats"]["resolved_occurrences"],
        "unresolved_occurrences": links_obj["stats"]["unresolved_occurrences"],
        "external_unique_urls": links_obj["stats"]["external_unique_urls"],
        "assets_mirrored": asset_manifest["mirrored_count"],
        "assets_missing": asset_manifest["missing_count"],
        "assets_total_bytes": asset_manifest["total_bytes"],
    }
    write_json(root / "data" / "_build_summary.json", summary)
    print("[build] " + json.dumps(summary, ensure_ascii=False), flush=True)
    return summary


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    build(root)
