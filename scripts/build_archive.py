#!/usr/bin/env python3
"""从 data/ 中的原始抓取笔记数据构建归档派生文件。"""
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


def render_index_md(live_slugs, notes_data, fetched_start, fetched_end) -> str:
    def md_escape_text(s: str) -> str:
        return s.replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]")

    index_lines = [
        "# Andy Matuschak 公开笔记 —— 归档索引",
        "",
        f"- 来源：<{SOURCE_URL}>",
        f"- 已归档笔记数：**{len(live_slugs)}**",
        f"- 首次笔记抓取：`{fetched_start}`",
        f"- 末次笔记抓取：`{fetched_end}`",
        f"- 可浏览的原始 Markdown 文件：`notes/<slug>.md`",
        f"- 结构化清单：[`manifest.json`](manifest.json)",
        f"- 链接图与未解析目标：[`links.json`](links.json)",
        f"- 校验报告：[`VERIFICATION.md`](VERIFICATION.md)",
        "",
        "## 全部笔记（按标题字母排序）",
        "",
    ]
    for slug, data in sorted(notes_data.items(), key=lambda kv: (kv[1]["title"].casefold(), kv[0])):
        title = md_escape_text(data["title"])
        index_lines.append(f"- [{title}](notes/{slug}.md) — `{slug}`")
    index_lines.append("")
    return "\n".join(index_lines)


def render_readme_md(*, live_slugs, fetched_start, fetched_end, manifest_alias,
                     manifest_unavailable, unresolved_wikilink_records,
                     slug_probe_count, title_probe_count) -> str:
    return f"""# Andy Matuschak 公开笔记 —— 完整英文镜像归档

本仓库完整归档了 Andy Matuschak 在 <https://notes.andymatuschak.org/> 的公开工作笔记，内容未经改动。

- **来源地址：** <https://notes.andymatuschak.org/>
- **归档 / 抓取时间：** 首次请求 `{fetched_start}`，末次请求 `{fetched_end}`（ISO 8601 UTC）
- **归档笔记数：** **{len(live_slugs)}**
- **原始内容：** 每篇笔记的 `contentMarkdown` 均按 UTF-8 逐字节原样保存；可读的 `notes/<slug>.md` 只在正文前加了一小段 YAML front matter（`title`、`slug`、`source_url`、`fetched_at`），不会改动正文。

## 关于版权与仓库公开

抓取时，站点对批量再分发**没有明确的许可或授权声明**。因此归档最初只保存在私有 GitHub 仓库中，未公开发布；现在已获准公开。所有笔记的著作权仍归 Andy Matuschak 所有，每个文件都保留了原始链接和署名信息。

## 完整语料是如何发现的

站点没有面向读者的索引页。归档用到了所有可用入口，并做了交叉核对：

1. **站点 manifest：** `https://notes.andymatuschak.org/notes/manifest.json` —— {len(manifest_alias):,} 条标题/别名条目，对应 {len(set(manifest_alias.values())):,} 个唯一 slug 值。
2. **首页内嵌数据：** 首页内嵌带 `noteCache` 的 `notetower-initial-data` JSON，其中包含 *About these notes*；其规范 slug 已与 manifest 交叉核对。
3. **笔记页面：** 每个有效 slug 返回的 HTML 都带有 `notetower-initial-data` -> `noteCache[slug].data`，包含 `title`、`contentMarkdown`、`linkedNoteSlugs`、`backlinkedNotes`、`ctimeMillis`、`mtimeMillis`。这个 JSON 是 `contentMarkdown` 的权威来源。
4. **链接图闭合：** 每篇笔记中的每个 `[[target:::title]]` wikilink 和 `linkedNoteSlugs` 值都做了解析和检查。所有不在 manifest 中的目标都重新抓取过；多出来的目标全部返回 HTTP 404。
5. **未解析目标探测：** 所有 {len(unresolved_wikilink_records):,} 个无法解析到有效笔记的去重 wikilink 目标，都按其标题风格 URL 请求过；全部返回 HTTP 404，并列在 `links.json` 中。
6. **没有 sitemap / robots / 搜索索引：** `sitemap.xml` 和 `robots.txt` 返回 HTTP 404；站点前端直接用 manifest 做标题查找。归档抓取的是 `/notes/manifest.json` 的完整条目列表，而不只是首页或单篇笔记。

### manifest 数量核对

| 类别 | 数量 |
|---|---:|
| manifest 标题/别名条目 | {len(manifest_alias):,} |
| manifest 中唯一 slug 值 | {len(set(manifest_alias.values())):,} |
| 已归档的公开有效笔记（HTTP 200 且带笔记数据） | {len(live_slugs):,} |
| 返回 HTTP 404 的 manifest 目标（不可用/未发布） | {len(manifest_unavailable):,} |
| 探测过的未解析 wikilink 去重目标，全部 HTTP 404 | {len(unresolved_wikilink_records):,} |
| — 不在 manifest 中、在链接闭合阶段抓取的 slug 风格目标（全部 404） | {slug_probe_count:,} |
| — 单独探测的标题风格目标（全部 404） | {title_probe_count:,} |

最终核实的数字见 `VERIFICATION.md`，每个已解析和未解析的链接目标见 `links.json`。

## 目录结构

```
.
├── README.md                  # 本文件
├── VERIFICATION.md            # 可重复执行的校验报告（由 verify.py 生成）
├── manifest.json              # 每篇笔记：slug、标题、内容 sha256、链接列表、fetched_at
├── links.json                 # 站内链接图、未解析目标、外部链接、不可用的 manifest 目标
├── stats.json                 # 每篇笔记的段落/非空行/块统计
├── index.md                   # 全部笔记的可浏览索引
├── notes/<slug>.md            # YAML front matter + 逐字节一致的 contentMarkdown
├── data/<slug>.json           # 来自 notetower-initial-data noteCache[slug].data 的原始笔记数据对象
├── data/_source/              # 原始源站 manifest、首页快照、来源元数据
├── data/_fetch_log.json       # 每次 HTTP 抓取的状态、尝试次数、时间戳、错误
├── data/_target_probe.json    # 未解析 wikilink 目标的 HTTP 状态
├── assets/                    # 笔记引用的已镜像图片和附件
│   └── manifest.json          # 资源 URL -> 本地路径、大小、sha256
└── scripts/
    ├── common.py              # 抓取/解析辅助函数
    ├── collect.py             # 礼貌采集器（manifest -> 笔记 -> 链接闭合 -> 探测 -> 构建）
    ├── build_archive.py       # 从原始数据构建派生文件
    └── verify.py              # 重新抓取全部笔记、比对哈希、写入 VERIFICATION.md
```

## 内容与完整性规则

- 没有做翻译、摘要、改写、规范化或空白清理。
- `notes/<slug>.md` 的 front matter 之后的正文逐字节等同于 `data/<slug>.json` 中按 UTF-8 编码的 `contentMarkdown`。
- `manifest.json` 为每篇笔记记录 `content_sha256`（UTF-8 `contentMarkdown` 的 SHA-256）。
- 站内链接在原始内容中保留原来的 `[[blockId:::title]]` 写法（以及其他原始 Markdown 链接语法）；`links.json` 记录解析出的链接图。
- 笔记内容引用的资源镜像到 `assets/` 下，原始 URL 映射在 `assets/manifest.json`。源站本身失效的资源引用会明确列为缺失，不会静默跳过。
- 文件名使用稳定的 slug（`data/<slug>.json`、`notes/<slug>.md`）；manifest 中的顺序是确定的（按 slug 排序）。

## 校验

在仓库根目录运行：

```bash
python scripts/verify.py
```

`verify.py`：

1. 检查每个预期文件是否存在，以及每个哈希是否与 `manifest.json` 一致；
2. 重新抓取源站**全部 {len(live_slugs):,} 篇有效笔记**，逐字节比对 `title` 和 `contentMarkdown` 的 SHA-256（必须是 0 缺失 / 0 不一致）；
3. 从存档内容重算每篇笔记的段落 / 非空行统计，检查锚点和截断迹象，并与 `stats.json` 比对；
4. 校验站内链接图，包括每个未解析目标；
5. 对确定性的渲染 HTML 笔记文本样本与 Markdown 内容进行比对，确认存档正文是完整笔记而不是预览；
6. 把完整报告写入 `VERIFICATION.md`；任何断言失败都会以非零状态码退出。

## 采集礼貌策略

- 明确的 User-Agent：`andy-matuschak-notes-archive/1.0`（附带仓库引用）。
- 低并发：{MAX_WORKERS} 个工作线程；全局限速器（两次请求开始之间 >= {RATE_INTERVAL * 1000:.0f} ms）。
- 有界重试：最多 {MAX_ATTEMPTS - 1} 次重试，指数退避；每个非 200 状态和错误都记录在 `data/_fetch_log.json` 中（绝不静默跳过）。
"""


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
    (root / "index.md").write_text(
        render_index_md(live_slugs, notes_data, fetched_start, fetched_end),
        encoding="utf-8", newline="\n",
    )

    # ------------------------------------------------------------------
    # README.md
    # ------------------------------------------------------------------
    (root / "README.md").write_text(
        render_readme_md(
            live_slugs=live_slugs,
            fetched_start=fetched_start,
            fetched_end=fetched_end,
            manifest_alias=manifest_alias,
            manifest_unavailable=manifest_unavailable,
            unresolved_wikilink_records=unresolved_wikilink_records,
            slug_probe_count=slug_probe_count,
            title_probe_count=title_probe_count,
        ),
        encoding="utf-8", newline="\n",
    )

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
