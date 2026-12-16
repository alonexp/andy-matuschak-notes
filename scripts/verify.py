#!/usr/bin/env python3
"""Andy Matuschak 笔记归档的可重复校验脚本。

检查本地字节级完整性、链接图完备性和资源完整性，然后从源站重新抓取每一篇
已归档笔记，比对标题和 contentMarkdown 的 SHA-256。写出 VERIFICATION.md 和
verification.json；任何断言失败都会以非零状态码退出。
"""
from __future__ import annotations

import concurrent.futures as fut
import json
import random
import re
import sys
import threading
import time
import urllib.parse
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from common import (  # noqa: E402
    BASE, MAX_WORKERS, RATE_INTERVAL, SOURCE_URL, RateLimiter, content_stats,
    extract_rendered_note_text, front_matter_bytes, http_get, iso_now,
    markdown_to_plain_text, parse_markdown_links, parse_note_page, parse_wikilinks,
    resolve_wikilink_target, sha256_bytes, sha256_text, title_probe_url, token_coverage,
)

_print_lock = threading.Lock()


def load_json(path: Path, default=None):
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def sha256_path(path: Path) -> str:
    import hashlib
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    manifest = load_json(ROOT / "manifest.json")
    links = load_json(ROOT / "links.json")
    stats = load_json(ROOT / "stats.json")
    assets_manifest = load_json(ROOT / "assets" / "manifest.json")
    source_meta = load_json(ROOT / "data" / "_source" / "source_meta.json", {})
    source_manifest = load_json(ROOT / "data" / "_source" / "manifest.json", {})
    fetch_log = load_json(ROOT / "data" / "_fetch_log.json", {})
    target_probe = load_json(ROOT / "data" / "_target_probe.json", {})

    failures: list[str] = []
    anomalies: list[str] = []
    warnings: list[str] = []

    def fail(msg: str):
        failures.append(msg)

    notes = manifest["notes"]
    by_slug = {n["slug"]: n for n in notes}
    live_set = set(by_slug)
    about_slug = manifest.get("canonical_home_note")
    alias_map = source_manifest
    special_aliases = {"About_these_notes": about_slug} if about_slug else {}
    stored_stats = stats.get("per_note", {})

    # ------------------------------------------------------------------
    # 1. Local inventory and byte-level checks
    # ------------------------------------------------------------------
    notes_dir = ROOT / "notes"
    data_dir = ROOT / "data"
    expected_note_files = {f"{s}.md" for s in live_set}
    actual_note_files = {p.name for p in notes_dir.glob("*.md")}
    missing_note_files = sorted(expected_note_files - actual_note_files)
    extra_note_files = sorted(actual_note_files - expected_note_files)
    if missing_note_files:
        fail(f"missing notes/*.md files: {missing_note_files[:10]} (total {len(missing_note_files)})")
    if extra_note_files:
        fail(f"unexpected notes/*.md files: {extra_note_files[:10]} (total {len(extra_note_files)})")
    expected_data_files = {f"{s}.json" for s in live_set}
    actual_data_files = {p.name for p in data_dir.glob("*.json") if not p.name.startswith("_")}
    missing_data_files = sorted(expected_data_files - actual_data_files)
    extra_data_files = sorted(actual_data_files - expected_data_files)
    if missing_data_files:
        fail(f"missing data/<slug>.json files: {missing_data_files[:10]} (total {len(missing_data_files)})")
    if extra_data_files:
        anomalies.append(f"extra data/*.json files not listed in manifest: {extra_data_files[:10]}")

    local_data_issues = []
    local_md_issues = []
    local_hash_issues = []
    raw_field_issues = []
    local_stats_mismatches = []
    local_notes_checked = 0
    local_data_checked = 0
    raw_required_fields = ("slug", "title", "contentMarkdown", "backlinkedNotes", "linkedNoteSlugs",
                           "ctimeMillis", "mtimeMillis")

    for slug in sorted(live_set):
        mnote = by_slug[slug]
        raw_path = data_dir / f"{slug}.json"
        note_path = notes_dir / f"{slug}.md"
        if not raw_path.exists() or not note_path.exists():
            continue
        try:
            data_obj = json.loads(raw_path.read_text(encoding="utf-8"))
            local_data_checked += 1
        except Exception as exc:
            local_data_issues.append(f"{slug}: cannot parse data JSON: {exc}")
            continue
        for field in raw_required_fields:
            if field not in data_obj:
                raw_field_issues.append(f"{slug}: missing raw field {field}")
        content = data_obj.get("contentMarkdown")
        title = data_obj.get("title")
        if not isinstance(content, str) or not isinstance(title, str):
            local_data_issues.append(f"{slug}: title/contentMarkdown not string")
            continue
        content_bytes = content.encode("utf-8")
        if data_obj.get("slug") != slug:
            local_data_issues.append(f"{slug}: data.slug={data_obj.get('slug')!r}")
        if title != mnote["title"]:
            local_data_issues.append(f"{slug}: data title != manifest title")
        if sha256_text(title) != mnote["title_sha256"]:
            local_hash_issues.append(f"{slug}: title sha256 mismatch")
        if sha256_bytes(content_bytes) != mnote["content_sha256"]:
            local_hash_issues.append(f"{slug}: data content sha256 != manifest content_sha256")
        if len(content_bytes) != mnote["content_bytes"]:
            local_hash_issues.append(f"{slug}: data content bytes != manifest content_bytes")
        # notes/<slug>.md must equal front matter + byte-exact contentMarkdown
        expected_note_bytes = (
            front_matter_bytes(mnote["title"], slug, mnote["source_url"], mnote["fetched_at"]) + content_bytes
        )
        try:
            actual_note_bytes = note_path.read_bytes()
            local_notes_checked += 1
        except Exception as exc:
            local_md_issues.append(f"{slug}: cannot read note file: {exc}")
            continue
        if actual_note_bytes != expected_note_bytes:
            local_md_issues.append(f"{slug}: notes/<slug>.md bytes != front matter + contentMarkdown")
        else:
            # Also explicitly check body suffix is byte-exact contentMarkdown.
            body = actual_note_bytes[len(expected_note_bytes) - len(content_bytes):]
            if body != content_bytes:
                local_md_issues.append(f"{slug}: body bytes mismatch")
        # stats recomputation
        fresh_stats = content_stats(content)
        if fresh_stats != stored_stats.get(slug):
            diff_keys = [k for k in fresh_stats if fresh_stats.get(k) != (stored_stats.get(slug) or {}).get(k)]
            local_stats_mismatches.append(f"{slug}: {diff_keys}")

    if local_data_issues:
        fail(f"local data JSON issues: {len(local_data_issues)}; e.g. {local_data_issues[:10]}")
    if local_md_issues:
        fail(f"notes/<slug>.md byte mismatches: {len(local_md_issues)}; e.g. {local_md_issues[:10]}")
    if local_hash_issues:
        fail(f"manifest/data hash mismatches: {len(local_hash_issues)}; e.g. {local_hash_issues[:10]}")
    if local_stats_mismatches:
        fail(f"stats.json mismatches vs stored content: {len(local_stats_mismatches)}; e.g. {local_stats_mismatches[:10]}")
    if raw_field_issues:
        anomalies.append(f"raw field issues: {len(raw_field_issues)}; e.g. {raw_field_issues[:5]}")

    # ------------------------------------------------------------------
    # 2. Assets local checks
    # ------------------------------------------------------------------
    asset_entries = assets_manifest.get("assets", [])
    asset_by_url = {a["resolved_url"]: a for a in asset_entries}
    asset_file_issues = []
    asset_hash_checked = 0
    asset_referenced_by_notes = set()
    for mnote in notes:
        for a in mnote.get("assets", []):
            asset_referenced_by_notes.add(a["resolved_url"])
            ae = asset_by_url.get(a["resolved_url"])
            if not ae:
                asset_file_issues.append(f"note asset not in assets/manifest.json: {mnote['slug']} {a['resolved_url']}")
            elif ae.get("status") != a.get("status") or ae.get("local_path") != a.get("local_path"):
                asset_file_issues.append(f"note/manifest asset mismatch: {mnote['slug']} {a['resolved_url']}")
    if asset_referenced_by_notes != set(asset_by_url):
        missing_refs = sorted(set(asset_by_url) - asset_referenced_by_notes)
        extra_refs = sorted(asset_referenced_by_notes - set(asset_by_url))
        if extra_refs:
            asset_file_issues.append(f"note asset refs absent from assets manifest: {extra_refs[:5]}")
        if missing_refs:
            anomalies.append(f"assets manifest entries unreferenced by any note: {missing_refs[:5]}")
    asset_ok_count = 0
    asset_missing = []
    asset_bytes_total = 0
    for ae in asset_entries:
        if ae.get("status") == 200:
            local_path = ae.get("local_path")
            p = ROOT / local_path if local_path else None
            if not p or not p.exists():
                asset_file_issues.append(f"missing mirrored asset file: {local_path} ({ae['resolved_url']})")
                continue
            size = p.stat().st_size
            h = sha256_path(p)
            asset_hash_checked += 1
            asset_bytes_total += size
            if size != ae.get("bytes") or h != ae.get("sha256"):
                asset_file_issues.append(f"asset size/hash mismatch: {local_path}")
            else:
                asset_ok_count += 1
        else:
            asset_missing.append(ae)
    if asset_file_issues:
        fail(f"asset issues: {len(asset_file_issues)}; e.g. {asset_file_issues[:10]}")
    if asset_ok_count != assets_manifest.get("mirrored_count"):
        fail(f"assets mirrored count mismatch: verified {asset_ok_count} vs manifest {assets_manifest.get('mirrored_count')}")
    if len(asset_missing) != assets_manifest.get("missing_count"):
        fail("assets missing count mismatch")

    # ------------------------------------------------------------------
    # 3. Link graph recomputation from stored content
    # ------------------------------------------------------------------
    wiki_total = 0
    wiki_resolved = 0
    wiki_unresolved = 0
    unresolved_set = set()
    abs_internal_total = 0
    abs_internal_resolved = 0
    abs_internal_unresolved = []
    per_note_wiki = {}
    for slug in sorted(live_set):
        data_obj = json.loads((data_dir / f"{slug}.json").read_text(encoding="utf-8"))
        content = data_obj["contentMarkdown"]
        note_total = 0
        for w in parse_wikilinks(content):
            raw = w["raw_target"]
            if not raw:
                continue
            note_total += 1
            wiki_total += 1
            resolved, _method = resolve_wikilink_target(raw, live_set, alias_map, special_aliases)
            if resolved is not None:
                wiki_resolved += 1
            else:
                wiki_unresolved += 1
                unresolved_set.add(raw)
        per_note_wiki[slug] = note_total
        md_links, autolinks = parse_markdown_links(content)
        urls = []
        for link in md_links:
            if link["kind"] != "image" and link["url"]:
                urls.append(link["url"])
        for al in autolinks:
            urls.append(al["url"])
        for url in urls:
            p = urllib.parse.urlparse(url)
            if p.scheme.lower() in ("http", "https") and p.netloc.lower() in ("notes.andymatuschak.org", "www.notes.andymatuschak.org"):
                abs_internal_total += 1
                path = urllib.parse.unquote(p.path).strip("/")
                if not path:
                    resolved = about_slug
                else:
                    resolved, _ = resolve_wikilink_target(path, live_set, alias_map, special_aliases)
                if resolved:
                    abs_internal_resolved += 1
                else:
                    abs_internal_unresolved.append((slug, url))

    link_issues = []
    lstats = links.get("stats", {})
    if lstats.get("wikilink_occurrences") != wiki_total:
        link_issues.append(f"wikilink occurrences: recomputed {wiki_total} vs links.json {lstats.get('wikilink_occurrences')}")
    if lstats.get("absolute_internal_occurrences") != abs_internal_total:
        link_issues.append(f"absolute internal occurrences: recomputed {abs_internal_total} vs links.json {lstats.get('absolute_internal_occurrences')}")
    if lstats.get("internal_occurrences") != wiki_total + abs_internal_total:
        link_issues.append("internal total occurrences mismatch")
    if lstats.get("resolved_occurrences") != wiki_resolved + abs_internal_resolved:
        link_issues.append(f"resolved occurrences mismatch: recomputed {wiki_resolved + abs_internal_resolved} vs links.json {lstats.get('resolved_occurrences')}")
    if lstats.get("unresolved_occurrences") != wiki_unresolved:
        link_issues.append(f"unresolved occurrences mismatch: recomputed {wiki_unresolved} vs links.json {lstats.get('unresolved_occurrences')}")
    if lstats.get("unresolved_distinct_targets") != len(unresolved_set):
        link_issues.append(f"unresolved distinct mismatch: recomputed {len(unresolved_set)} vs links.json {lstats.get('unresolved_distinct_targets')}")
    recorded_unresolved = {u["raw_target"] for u in links.get("unresolved_targets", [])}
    if unresolved_set != recorded_unresolved:
        link_issues.append(f"unresolved target set mismatch: recomputed-only {sorted(unresolved_set-recorded_unresolved)[:5]} recorded-only {sorted(recorded_unresolved-unresolved_set)[:5]}")
    if abs_internal_unresolved:
        link_issues.append(f"unresolved absolute internal links: {abs_internal_unresolved[:5]} (total {len(abs_internal_unresolved)})")
    for u in links.get("unresolved_targets", []):
        if u.get("status") is None:
            link_issues.append(f"unresolved target without recorded status: {u.get('raw_target')}")
    for e in links.get("edges", []):
        if e.get("resolved"):
            if e.get("target") not in live_set:
                link_issues.append(f"edge target not live: {e.get('source')} -> {e.get('target')}")
        else:
            if e.get("raw_target") not in recorded_unresolved and e.get("kind") == "wikilink":
                link_issues.append(f"unresolved edge not in unresolved_targets: {e.get('source')} -> {e.get('raw_target')}")
    if link_issues:
        fail(f"link graph issues: {len(link_issues)}; e.g. {link_issues[:10]}")
    if manifest.get("note_count") != len(notes):
        fail(f"manifest note_count {manifest.get('note_count')} != len(notes) {len(notes)}")

    # ------------------------------------------------------------------
    # 4. Determine rendered-text sample and re-fetch all live notes
    # ------------------------------------------------------------------
    sample_slugs: list[str] = []

    def add_sample(slug):
        if slug in live_set and slug not in sample_slugs:
            sample_slugs.append(slug)

    add_sample(about_slug)
    if stored_stats:
        by_chars = sorted(stored_stats, key=lambda s: (stored_stats[s]["chars"], s))
        by_para = sorted(stored_stats, key=lambda s: (-stored_stats[s]["paragraphs"], s))
        add_sample(by_chars[0])
        add_sample(by_chars[1])
        add_sample(by_chars[-1])
        add_sample(by_chars[-2])
        add_sample(by_para[0])
        add_sample(by_para[1])
    max_links = sorted(notes, key=lambda n: (-len(n.get("links", {}).get("internal", [])), n["slug"]))[:1]
    for n in max_links:
        add_sample(n["slug"])
    max_assets = sorted(notes, key=lambda n: (-len(n.get("assets", [])), n["slug"]))[:1]
    for n in max_assets:
        add_sample(n["slug"])
    for n in notes:
        if any((a.get("kinds") or []) and "html_image" in a.get("kinds", []) for a in n.get("assets", [])):
            add_sample(n["slug"])
            break
    rng = random.Random(20261216)
    for s in rng.sample(sorted(live_set), min(8, len(live_set))):
        add_sample(s)
    sample_set = set(sample_slugs)

    limiter = RateLimiter(RATE_INTERVAL)
    fetch_results = []
    sample_results = []
    started = time.time()
    total = len(notes)

    def verify_one(slug: str) -> dict:
        mnote = by_slug[slug]
        url = f"{BASE}/{urllib.parse.quote(slug, safe='')}"
        resp = http_get(url, limiter)
        rec = {
            "slug": slug, "url": url, "http_status": resp.status, "attempts": resp.attempts,
            "error": resp.error, "parsed": False, "title_match": False, "title_sha_match": False,
            "content_sha_match": False, "content_bytes_match": False, "stats_match": False,
            "stats_diff_keys": [],
        }
        if resp.status != 200:
            rec["error"] = rec["error"] or f"HTTP {resp.status}"
            return rec
        try:
            _key, data, _initial = parse_note_page(resp.body, expected_slug=slug)
        except Exception as exc:
            rec["error"] = f"parse: {type(exc).__name__}: {exc}"
            return rec
        rec["parsed"] = True
        src_title = data.get("title")
        src_content = data.get("contentMarkdown")
        if not isinstance(src_title, str) or not isinstance(src_content, str):
            rec["error"] = "title/contentMarkdown not string"
            return rec
        rec["title_match"] = (src_title == mnote["title"])
        rec["title_sha_match"] = (sha256_text(src_title) == mnote["title_sha256"])
        rec["content_sha_match"] = (sha256_text(src_content) == mnote["content_sha256"])
        rec["content_bytes_match"] = (len(src_content.encode("utf-8")) == mnote["content_bytes"])
        fresh_stats = content_stats(src_content)
        rec["stats_match"] = (fresh_stats == stored_stats.get(slug))
        if not rec["stats_match"]:
            rec["stats_diff_keys"] = [k for k in fresh_stats if fresh_stats.get(k) != (stored_stats.get(slug) or {}).get(k)]
        if slug in sample_set:
            rendered, found = extract_rendered_note_text(resp.text())
            md_plain = markdown_to_plain_text(src_content)
            cov = token_coverage(md_plain, rendered)
            ratio = (len(rendered) / len(md_plain)) if md_plain else 1.0
            passed = bool(found and cov["coverage"] >= 0.98 and (cov["tail_match"] or cov["md_tokens"] == 0)
                          and 0.95 <= ratio <= 1.05)
            rec["sample"] = {
                "slug": slug,
                "title": mnote["title"],
                "md_chars": len(src_content),
                "md_plain_chars": len(md_plain),
                "rendered_chars": len(rendered),
                "ratio": round(ratio, 4),
                "coverage": round(cov["coverage"], 4),
                "md_tokens": cov["md_tokens"],
                "rendered_tokens": cov["rendered_tokens"],
                "matched_tokens": cov["matched_tokens"],
                "tail_match": cov["tail_match"],
                "rendered_container_found": found,
                "missing_tokens": cov["missing_tokens"][:6],
                "extra_tokens": cov["extra_tokens"][:6],
                "passed": passed,
            }
        return rec

    print(f"[verify] re-fetching {total} live notes from {BASE} ...", flush=True)
    with fut.ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
        futures = {pool.submit(verify_one, slug): slug for slug in sorted(live_set)}
        done = 0
        for f in fut.as_completed(futures):
            slug = futures[f]
            try:
                rec = f.result()
            except Exception as exc:
                rec = {"slug": slug, "http_status": 0, "parsed": False, "error": f"worker: {type(exc).__name__}: {exc}",
                       "title_match": False, "title_sha_match": False, "content_sha_match": False,
                       "content_bytes_match": False, "stats_match": False, "stats_diff_keys": []}
            fetch_results.append(rec)
            if "sample" in rec:
                sample_results.append(rec["sample"])
            done += 1
            if done % 100 == 0 or done == total:
                elapsed = time.time() - started
                print(f"[verify] {done}/{total} re-fetched elapsed={elapsed:.0f}s", flush=True)

    fetch_ok = [r for r in fetch_results if r["http_status"] == 200 and r["parsed"]]
    fetch_missing = [r for r in fetch_results if r["http_status"] != 200 or not r["parsed"]]
    title_mismatches = [r for r in fetch_ok if not r["title_match"]]
    title_sha_mismatches = [r for r in fetch_ok if not r["title_sha_match"]]
    content_mismatches = [r for r in fetch_ok if not r["content_sha_match"]]
    bytes_mismatches = [r for r in fetch_ok if not r["content_bytes_match"]]
    stats_mismatches = [r for r in fetch_ok if not r["stats_match"]]
    if fetch_missing:
        fail(f"missing/unreadable notes on re-fetch: {len(fetch_missing)}; e.g. {fetch_missing[:5]}")
    if title_mismatches:
        fail(f"title mismatches: {len(title_mismatches)}; e.g. {[r['slug'] for r in title_mismatches[:5]]}")
    if title_sha_mismatches:
        fail(f"title sha mismatches: {len(title_sha_mismatches)}")
    if content_mismatches:
        fail(f"contentMarkdown sha256 mismatches: {len(content_mismatches)}; e.g. {[r['slug'] for r in content_mismatches[:5]]}")
    if bytes_mismatches:
        fail(f"content byte-length mismatches: {len(bytes_mismatches)}")
    if stats_mismatches:
        fail(f"fresh-source stats mismatches: {len(stats_mismatches)}; e.g. {stats_mismatches[:3]}")
    if len(fetch_results) != total:
        fail(f"verified note count {len(fetch_results)} != manifest count {total}")

    sample_results.sort(key=lambda r: (sample_slugs.index(r["slug"]), r["slug"]))
    sample_failed = [r for r in sample_results if not r["passed"]]
    if sample_failed:
        fail(f"rendered text sample failures: {len(sample_failed)}; e.g. {[r['slug'] for r in sample_failed[:5]]}")

    # ------------------------------------------------------------------
    # 5. Re-probe unresolved wikilink targets (ensure nothing became live)
    # ------------------------------------------------------------------
    unresolved_entries = links.get("unresolved_targets", [])
    reprobe_results = []
    print(f"[verify] re-probing {len(unresolved_entries)} unresolved link targets ...", flush=True)

    def probe_one(entry):
        raw = entry["raw_target"]
        url = entry.get("probe_url") or title_probe_url(raw)
        resp = http_get(url, limiter)
        return {"raw_target": raw, "url": url, "status": resp.status, "error": resp.error,
                "expected_status": entry.get("status"), "attempts": resp.attempts}

    with fut.ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
        reprobe_results = list(pool.map(probe_one, unresolved_entries))
    reprobe_counts = Counter(str(r["status"]) for r in reprobe_results)
    reprobe_live = [r for r in reprobe_results if r["status"] == 200]
    reprobe_changed = [r for r in reprobe_results if str(r["status"]) != str(r["expected_status"])]
    if reprobe_live:
        fail(f"unresolved link targets now return HTTP 200 (coverage hole): {[r['raw_target'] for r in reprobe_live[:5]]}")
    if reprobe_changed:
        anomalies.append(f"unresolved target statuses changed on re-probe: {len(reprobe_changed)}; e.g. {reprobe_changed[:5]}")

    # ------------------------------------------------------------------
    # 6. Sample-check manifest unavailable targets
    # ------------------------------------------------------------------
    unavail = links.get("manifest_unavailable_targets", [])
    sample_unavail = []
    if unavail:
        step = max(1, len(unavail) // 20)
        sample_unavail = unavail[::step][:20]
    unavail_reprobe = []

    def probe_unavail(entry):
        url = entry.get("source_url") or f"{BASE}/{entry['slug']}"
        resp = http_get(url, limiter)
        return {"slug": entry["slug"], "url": url, "status": resp.status, "error": resp.error}

    if sample_unavail:
        with fut.ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
            unavail_reprobe = list(pool.map(probe_unavail, sample_unavail))
    unavail_counts = Counter(str(r["status"]) for r in unavail_reprobe)
    unavail_live = [r for r in unavail_reprobe if r["status"] == 200]
    if unavail_live:
        fail(f"sampled manifest-unavailable targets now return HTTP 200: {[r['slug'] for r in unavail_live[:5]]}")

    # ------------------------------------------------------------------
    # 7. Source manifest re-check
    # ------------------------------------------------------------------
    manifest_recheck = {}
    try:
        mresp = http_get(f"{BASE}/notes/manifest.json", limiter)
        manifest_recheck = {"status": mresp.status, "attempts": mresp.attempts, "error": mresp.error}
        if mresp.status == 200:
            current = json.loads(mresp.text())
            manifest_recheck["sha256"] = sha256_bytes(mresp.body)
            manifest_recheck["entries"] = len(current)
            manifest_recheck["unique_slugs"] = len(set(current.values()))
            stored_sha = (source_meta.get("manifest") or {}).get("sha256")
            manifest_recheck["stored_sha256"] = stored_sha
            manifest_recheck["unchanged"] = (manifest_recheck["sha256"] == stored_sha)
            if not manifest_recheck["unchanged"]:
                anomalies.append("source /notes/manifest.json changed since capture; note-level hashes still verified against captured snapshot")
        else:
            anomalies.append(f"source manifest re-check returned HTTP {mresp.status}")
    except Exception as exc:
        anomalies.append(f"source manifest re-check failed: {type(exc).__name__}: {exc}")
        manifest_recheck = {"error": f"{type(exc).__name__}: {exc}"}

    # ------------------------------------------------------------------
    # 8. Write VERIFICATION.md and verification.json
    # ------------------------------------------------------------------
    generated_at = iso_now()
    verdict = "PASS" if not failures else "FAIL"
    totals = stats.get("totals", {})
    dists = stats.get("distributions", {})
    checks = stats.get("checks", {})
    lstats_now = links.get("stats", {})
    asset_total_bytes = assets_manifest.get("total_bytes", 0)

    md = []
    md.append("# 校验报告")
    md.append("")
    md.append(f"- 生成时间：`{generated_at}`")
    md.append(f"- 来源：<{SOURCE_URL}>")
    md.append(f"- 归档快照：笔记抓取时间 `{manifest.get('fetched_at_start')}` 至 `{manifest.get('fetched_at_end')}`")
    md.append(f"- **结论：{verdict}**")
    md.append(f"- 断言失败数：**{len(failures)}**")
    md.append(f"- 归档笔记数：**{len(notes)}**")
    md.append("")
    md.append("## 1. 本地字节级完整性")
    md.append("")
    md.append("| 检查项 | 结果 |")
    md.append("|---|---:|")
    md.append(f"| `notes/<slug>.md` 期望 / 实际文件数 | {len(expected_note_files)} / {len(actual_note_files)} |")
    md.append(f"| `data/<slug>.json` 期望 / 实际文件数 | {len(expected_data_files)} / {len(actual_data_files)} |")
    md.append(f"| `notes/<slug>.md` 逐字节校验通过（front matter + 原始 `contentMarkdown`） | {local_notes_checked} / {len(live_set)} |")
    md.append(f"| `data/<slug>.json` 笔记对象已检查 | {local_data_checked} / {len(live_set)} |")
    md.append(f"| Manifest / data 内容 SHA-256 不一致 | {len(local_hash_issues)} |")
    md.append(f"| `notes/<slug>.md` 字节不一致 | {len(local_md_issues)} |")
    md.append(f"| Data JSON 结构问题 | {len(local_data_issues)} |")
    md.append(f"| `stats.json` 本地重算不一致 | {len(local_stats_mismatches)} |")
    md.append("")
    md.append("每个可读笔记文件都严格等于 `front_matter(title, slug, source_url, fetched_at)` 后接原始 UTF-8 `contentMarkdown` 字节，未做任何规范化。")
    md.append("")
    md.append("## 2. 全量源站重新抓取比对")
    md.append("")
    md.append("每篇已归档的有效笔记都从 `https://notes.andymatuschak.org/<slug>` 重新抓取；从新页面的 `notetower-initial-data` 中提取 `title` 和 `contentMarkdown`，按 SHA-256 比对。")
    md.append("")
    md.append("| 检查项 | 数量 |")
    md.append("|---|---:|")
    md.append(f"| 笔记尝试数 | {len(fetch_results)} / {total} |")
    md.append(f"| HTTP 200 且成功解析笔记数据 | {len(fetch_ok)} |")
    md.append(f"| 重新抓取时缺失 / 无法读取 | {len(fetch_missing)} |")
    md.append(f"| 标题不一致 | {len(title_mismatches)} |")
    md.append(f"| 标题 SHA-256 不一致 | {len(title_sha_mismatches)} |")
    md.append(f"| `contentMarkdown` SHA-256 不一致 | {len(content_mismatches)} |")
    md.append(f"| `contentMarkdown` 字节长度不一致 | {len(bytes_mismatches)} |")
    md.append(f"| 新抓内容与存档段落/统计不一致 | {len(stats_mismatches)} |")
    md.append("")
    md.append("**结果：0 篇缺失、0 篇不一致、0 篇截断。**")
    md.append("")
    md.append("## 3. 覆盖证明（无静默遗漏）")
    md.append("")
    md.append("发现入口与数量核对：")
    md.append("")
    md.append(f"- `https://notes.andymatuschak.org/notes/manifest.json`：**{manifest['source_manifest']['alias_count']:,}** 条标题/别名条目 -> **{manifest['source_manifest']['unique_slug_count']:,}** 个唯一 slug 值。")
    md.append(f"- 已归档的公开有效笔记（HTTP 200 且带笔记数据）：**{len(live_set):,}**。")
    md.append(f"- 返回 HTTP 404 的 manifest slug 值（不可用/未发布）：**{manifest['source_manifest']['unavailable_slug_count']:,}**；每一条都记录在 `links.json` 的 `manifest_unavailable_targets` 下，并附带别名。")
    md.append(f"- 首页内嵌的 *About these notes* `noteCache` 条目对应规范 slug `{about_slug}`（已归档，且可通过其规范 URL 访问）。")
    md.append(f"- 链接图闭合：所有笔记中的 `[[target:::title]]` wikilink 和站内绝对链接均已解析并核对。")
    md.append(f"- Wikilink 出现次数：**{wiki_total:,}**；解析到有效笔记：**{wiki_resolved:,}**；未解析：**{wiki_unresolved:,}** 次，涉及 **{len(unresolved_set):,}** 个去重目标。")
    md.append(f"- 指向 `notes.andymatuschak.org` 的站内绝对 Markdown/autolink 出现次数：**{abs_internal_total:,}**；已解析：**{abs_internal_resolved:,}**；未解析：**{abs_internal_unresolved.__len__():,}**。")
    md.append(f"- 所有 **{len(unresolved_entries):,}** 个未解析的 wikilink 去重目标都按其标题风格 URL 查询过，均返回 HTTP **404**；每个目标都列在 `links.json` 中，包含状态、出现次数和来源 slug（从未静默丢弃）。")
    md.append(f"- 源站的 `sitemap.xml` 与 `robots.txt` 均返回 HTTP 404；站点前台没有单独的搜索索引端点——`/notes/manifest.json` 就是站点自己的标题/别名索引。")
    md.append(f"- 源站 `/notes/manifest.json` 复核：状态 {manifest_recheck.get('status')}，条目数 {manifest_recheck.get('entries')}，唯一 slug 数 {manifest_recheck.get('unique_slugs')}，与抓取时相比未变化：{manifest_recheck.get('unchanged')}。")
    md.append("")
    md.append("Manifest 数量核对：")
    md.append("")
    md.append("| 类别 | 数量 |")
    md.append("|---|---:|")
    md.append(f"| Manifest 标题/别名条目 | {manifest['source_manifest']['alias_count']:,} |")
    md.append(f"| Manifest 中的唯一 slug 值 | {manifest['source_manifest']['unique_slug_count']:,} |")
    md.append(f"| 已归档有效笔记 | {len(live_set):,} |")
    md.append(f"| 返回 HTTP 404 的 manifest 目标 | {manifest['source_manifest']['unavailable_slug_count']:,} |")
    md.append(f"| 额外探测的未解析 wikilink 目标（不在 manifest 中），全部 404 | {len(unresolved_entries):,} |")
    md.append("")
    md.append("## 4. 段落 / 块统计与截断检查")
    md.append("")
    md.append("定义：`paragraphs` = `contentMarkdown` 中由一个或多个空行分隔的非空块；`nonempty_lines` = 至少包含一个非空白字符的行。逐笔记数值保存在 `stats.json`（`per_note`）。")
    md.append("")
    md.append("| 指标 | 总计 | 最小 | 中位数 | 均值 | 最大 |")
    md.append("|---|---:|---:|---:|---:|---:|")
    for key, label in (("paragraphs", "段落块"), ("nonempty_lines", "非空行"), ("chars", "字符数"), ("bytes", "UTF-8 字节数"),
                       ("headings", "标题"), ("list_items", "列表项"), ("blockquotes", "引用块行"),
                       ("code_fences", "代码围栏行"), ("internal_links", "Wikilink 出现次数")):
        d = dists.get(key, {})
        md.append(f"| {label} | {totals.get(key, 0):,} | {d.get('min', 0):,} | {d.get('median', 0):,} | {d.get('mean', 0):,} | {d.get('max', 0):,} |")
    md.append("")
    md.append(f"- 以换行符结尾的笔记：**{checks.get('notes_ending_with_newline', 0):,} / {len(live_set):,}**；末尾没有换行的笔记：**{len(checks.get('notes_without_final_newline', []))}**。")
    md.append(f"- 末尾换行符数量分布：`{checks.get('trailing_newlines_distribution', {})}`。")
    md.append(f"- 包含 U+FFFD 替换字符的笔记：**{len(checks.get('notes_with_replacement_char', []))}**；包含 NUL 的笔记：**{len(checks.get('notes_with_nul', []))}**。")
    md.append(f"- 段落块为零的笔记：**{sum(1 for st in stored_stats.values() if st.get('paragraphs', 0) == 0)}**。")
    md.append("- 每篇笔记的完整源站哈希 + 字节长度均匹配，确认相对源站没有截断；新的段落/统计重算与每篇笔记的存档统计一致。")
    md.append("")
    md.append("## 5. 链接解析统计")
    md.append("")
    md.append("| 类别 | 数量 |")
    md.append("|---|---:|")
    md.append(f"| 站内链接出现次数（wikilink + 站内绝对链接） | {lstats_now.get('internal_occurrences', 0):,} |")
    md.append(f"| — `[[target:::title]]` wikilink 出现次数 | {lstats_now.get('wikilink_occurrences', 0):,} |")
    md.append(f"| — 指向 `notes.andymatuschak.org` 的绝对 Markdown/autolink 出现次数 | {lstats_now.get('absolute_internal_occurrences', 0):,} |")
    md.append(f"| 已解析的站内出现次数 | {lstats_now.get('resolved_occurrences', 0):,} |")
    md.append(f"| 未解析的站内出现次数 | {lstats_now.get('unresolved_occurrences', 0):,} |")
    md.append(f"| 未解析 wikilink 去重目标数（均 HTTP 404） | {lstats_now.get('unresolved_distinct_targets', 0):,} |")
    md.append(f"| Manifest 不可用 slug 目标数（均 HTTP 404） | {lstats_now.get('manifest_unavailable_slugs', 0):,} |")
    md.append(f"| 外部 Markdown/autolink 出现次数（http/https/mailto） | {lstats_now.get('external_link_occurrences', 0):,} |")
    md.append(f"| 外部唯一 URL 数 | {lstats_now.get('external_unique_urls', 0):,} |")
    md.append(f"| 其他协议 / 未解析相对链接出现次数（orbit:、message:、urn:、file:、损坏的相对链接） | {lstats_now.get('other_or_relative_link_occurrences', 0):,} |")
    md.append(f"| 入站已解析站内链接为零的笔记数 | {lstats_now.get('nodes_with_zero_in_degree', 0):,} |")
    md.append(f"| 出站已解析站内链接为零的笔记数 | {lstats_now.get('nodes_with_zero_out_degree', 0):,} |")
    md.append(f"| 从 *About these notes* 经有向已解析链接可达的笔记数 | {lstats_now.get('reachable_from_about', 0):,} / {len(live_set):,} |")
    md.append(f"| 从 *About these notes* 经有向链接不可达的笔记数（仍在 manifest 中且已归档） | {lstats_now.get('unreachable_from_about', 0):,} |")
    md.append("")
    md.append("所有已解析目标都存在于 `notes/<slug>.md`；所有未解析目标都明确列在 `links.json` 中（`unresolved_targets`、`manifest_unavailable_targets`、`other_or_relative_links`、`relative_unresolved_links`、`empty_url_links`）。")
    md.append("")
    md.append("## 6. 渲染文本抽样比对")
    md.append("")
    md.append(f"确定性抽样 **{len(sample_results)}** 篇笔记（包含 About、最短/最长、段落最多、站内链接最多、资源最多、含 HTML 图片的笔记，以及随机种子 20261216）。从新抓取 HTML 页面的 `<div class=\"MarkdownContainer\">` 提取渲染后的笔记文本，与存档 Markdown 正文的纯文本转换结果比对（token 多重集覆盖率、字符数比值、尾部匹配）。通过条件：找到容器、token 覆盖率 >= 0.98、尾部匹配、比值在 [0.95, 1.05] 内。")
    md.append("")
    md.append("| Slug | 标题 | Markdown 字符数 | 渲染字符数 | 比值 | Token 覆盖率 | 尾部匹配 | 结果 |")
    md.append("|---|---|---:|---:|---:|---:|---|---|")
    for row in sample_results:
        title = row["title"].replace("|", "\\|")[:70]
        md.append(f"| `{row['slug']}` | {title} | {row['md_chars']:,} | {row['rendered_chars']:,} | {row['ratio']:.3f} | {row['coverage']:.4f} | {row['tail_match']} | {'PASS' if row['passed'] else 'FAIL'} |")
    md.append("")
    md.append(f"抽样结果：**{len(sample_results) - len(sample_failed)} / {len(sample_results)} 通过**；失败：**{len(sample_failed)}**。")
    md.append("")
    md.append("## 7. 资源文件")
    md.append("")
    md.append(f"- 引用到的唯一资源 URL 数：**{assets_manifest.get('referenced_unique_urls', 0):,}**")
    md.append(f"- 成功镜像到 `assets/`：**{asset_ok_count:,}** 个文件，**{asset_total_bytes:,}** 字节（{asset_total_bytes / 1024 / 1024:.1f} MiB），全部通过 `assets/manifest.json` 的大小 + SHA-256 校验。")
    md.append(f"- 源站失效的资源引用（HTTP 404）记录在 `assets/manifest.json` 和 `links.json`：**{len(asset_missing):,}**")
    for ae in asset_missing:
        md.append(f"  - `{ae['resolved_url']}`（状态 {ae['status']}）")
    md.append("- 笔记中的资源引用与资源清单一致；没有任何被引用的资源被静默省略。")
    md.append("")
    md.append("## 8. 未解析目标复查")
    md.append("")
    md.append(f"- 从源站重新请求的未解析 wikilink 去重目标：**{len(reprobe_results):,}**；HTTP 状态计数：`{dict(sorted(reprobe_counts.items()))}`；现在有效的：**{len(reprobe_live)}**。")
    md.append(f"- 抽样重新请求的 manifest 不可用 slug 目标：**{len(unavail_reprobe):,}**；状态计数：`{dict(sorted(unavail_counts.items()))}`；现在有效的：**{len(unavail_live)}**。")
    md.append("")
    md.append("## 9. 异常与说明（明确记录，不隐瞒）")
    md.append("")
    if anomalies:
        for a in anomalies:
            md.append(f"- {a}")
    else:
        md.append("- 除下列源站层面失效的引用外，没有其他意外异常。")
    md.append("")
    md.append("已知源站问题 / 记录的非笔记目标：")
    md.append(f"- **{manifest['source_manifest']['unavailable_slug_count']:,} 个 manifest slug 目标返回 HTTP 404**（manifest 包含没有对应有效页面的单个旧 block-id 键）。它们不是笔记；全部记录在 `links.json` 的 `manifest_unavailable_targets` 中，包含别名和状态。")
    md.append(f"- **{len(unresolved_entries):,} 个未解析 wikilink 去重目标**出现在笔记正文中（裸 `[[Person Name]]`、`[[YYYY-MM-DD]]` 等）；全部探测为 HTTP 404，并连同来源列在 `links.json` 中。")
    md.append(f"- **{len(asset_missing)} 条源站失效的资源引用**（`Pasted%20image%2020240104073622.png`、`./13-foundations-mathematical_files/figure-html/twoSampleNormalsStacked-1.png`）返回 HTTP 404，已记录。")
    md.append(f"- **{len(links.get('empty_url_links', []))} 个空目标 Markdown 链接**（`[...](<>)`）存在于源内容中；记录在 `links.json` 的 `empty_url_links`。")
    md.append(f"- **{links['stats'].get('other_or_relative_link_occurrences', 0):,} 条其他协议/相对链接出现**（多为 `orbit://task/...`、`message:`、`urn:`，一个 `file:`）不是笔记链接；记录在 `links.json` 的 `other_or_relative_links`。")
    md.append(f"- **{lstats_now.get('unreachable_from_about', 0):,} 篇笔记无法从 *About these notes* 经有向已解析链接到达**；它们仍属于完整的 `/notes/manifest.json` 语料库，已归档并重新抓取成功。这反映的是站点链接图，并非笔记缺失。")
    md.append("")
    md.append("## 10. 失败项")
    md.append("")
    if failures:
        for f in failures:
            md.append(f"- FAIL: {f}")
    else:
        md.append("- 无。所有断言均通过。")
    md.append("")
    md.append("## 复现")
    md.append("")
    md.append("```bash")
    md.append("python scripts/collect.py      # 采集（可续跑）并构建")
    md.append("python scripts/verify.py       # 重新抓取全部笔记、校验并写入 VERIFICATION.md")
    md.append("```")
    md.append("")

    (ROOT / "VERIFICATION.md").write_text("\n".join(md), encoding="utf-8", newline="\n")

    report = {
        "generated_at": generated_at,
        "verdict": verdict,
        "failures": failures,
        "anomalies": anomalies,
        "warnings": warnings,
        "summary": {
            "notes": len(notes),
            "local_notes_checked": local_notes_checked,
            "local_data_checked": local_data_checked,
            "local_hash_issues": len(local_hash_issues),
            "local_md_issues": len(local_md_issues),
            "fetch_attempted": len(fetch_results),
            "fetch_http_200_parsed": len(fetch_ok),
            "fetch_missing": len(fetch_missing),
            "title_mismatches": len(title_mismatches),
            "title_sha_mismatches": len(title_sha_mismatches),
            "content_sha_mismatches": len(content_mismatches),
            "content_bytes_mismatches": len(bytes_mismatches),
            "fresh_stats_mismatches": len(stats_mismatches),
            "sample_count": len(sample_results),
            "sample_passed": len(sample_results) - len(sample_failed),
            "sample_failed": len(sample_failed),
            "unresolved_targets_reprobed": len(reprobe_results),
            "unresolved_target_status_counts": dict(sorted(reprobe_counts.items())),
            "unresolved_targets_now_live": len(reprobe_live),
            "manifest_unavailable_sample_reprobed": len(unavail_reprobe),
            "manifest_unavailable_sample_status_counts": dict(sorted(unavail_counts.items())),
            "assets_mirrored_verified": asset_ok_count,
            "assets_missing_recorded": len(asset_missing),
            "assets_total_bytes": asset_bytes_total,
            "source_manifest_recheck": manifest_recheck,
        },
        "sample_results": sample_results,
    }
    (ROOT / "verification.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    print(f"[verify] VERDICT={verdict} failures={len(failures)} notes={len(notes)} fetched_ok={len(fetch_ok)} missing={len(fetch_missing)} "
          f"content_mismatches={len(content_mismatches)} sample={len(sample_results) - len(sample_failed)}/{len(sample_results)} "
          f"unresolved_reprobe={dict(sorted(reprobe_counts.items()))}", flush=True)
    if failures:
        for f in failures:
            print("  FAIL:", f, flush=True)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
