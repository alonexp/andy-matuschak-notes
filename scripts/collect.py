#!/usr/bin/env python3
"""Collect every public Andy Matuschak note into a local archive.

Usage:
  python scripts/collect.py             # fetch missing data, then build outputs (resumes)
  python scripts/collect.py --fetch-only
  python scripts/collect.py --rebuild   # rebuild derived files from already-fetched data
  python scripts/collect.py --fresh     # ignore existing fetch log/data and re-fetch everything

The collector uses only the public website:
  * https://notes.andymatuschak.org/notes/manifest.json  (title/alias -> slug map)
  * https://notes.andymatuschak.org/<slug>               (HTML page with
    notetower-initial-data JSON containing noteCache[slug].data)

It is deliberately polite: one global rate limiter, 4 workers, ~8 req/s max,
clear User-Agent, 3 retries max, every HTTP failure logged.
"""
from __future__ import annotations

import argparse
import concurrent.futures as fut
import json
import os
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
    BASE, MAX_WORKERS, RATE_INTERVAL, SAFE_SLUG_RE, SOURCE_URL, RateLimiter,
    http_get, iso_now, parse_note_page, parse_wikilinks, resolve_wikilink_target,
    safe_filename_component, sha256_bytes, sha256_text, extract_initial_data_json,
    title_probe_url,
)

DATA_DIR = ROOT / "data"
SOURCE_DIR = DATA_DIR / "_source"
LOG_PATH = DATA_DIR / "_fetch_log.jsonl"
DISCOVERED_PATH = DATA_DIR / "_discovered.json"
PROBE_PATH = DATA_DIR / "_target_probe.json"

_log_lock = threading.Lock()
_print_lock = threading.Lock()


def load_log(path: Path = LOG_PATH) -> dict:
    records = {}
    if not path.exists():
        return records
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue
            if rec.get("slug"):
                records[rec["slug"]] = rec
    return records


def append_log(record: dict, path: Path = LOG_PATH) -> None:
    line = json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n"
    with _log_lock:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as f:
            f.write(line)


def write_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2, sort_keys=False)
        f.write("\n")
    tmp.replace(path)


def write_json_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("wb") as f:
        f.write(data)
    tmp.replace(path)


def note_url(slug: str) -> str:
    return f"{BASE}/{urllib.parse.quote(slug, safe='')}"


def fetch_and_store(slug: str, limiter: RateLimiter, log: dict) -> dict:
    """Fetch /<slug>, persist raw note data if live, and append a log record."""
    url = note_url(slug)
    resp = http_get(url, limiter)
    record = {
        "slug": slug,
        "url": url,
        "status": resp.status,
        "attempts": resp.attempts,
        "fetched_at": resp.fetched_at,
        "content_type": resp.content_type,
        "bytes": len(resp.body),
        "error": resp.error,
        "note_cache_key": None,
        "title": None,
        "content_sha256": None,
        "content_bytes": None,
    }
    if resp.status == 200:
        try:
            key, data, _initial = parse_note_page(resp.body, expected_slug=slug)
            if not isinstance(data.get("slug"), str) or not SAFE_SLUG_RE.match(data["slug"]):
                raise ValueError(f"unsafe or invalid slug in note data: {data.get('slug')!r}")
            if data["slug"] != slug:
                raise ValueError(f"note data slug {data['slug']!r} != requested slug {slug!r}")
            content = data["contentMarkdown"]
            if not isinstance(content, str) or not isinstance(data.get("title"), str):
                raise ValueError("title/contentMarkdown are not strings")
            out_path = DATA_DIR / f"{slug}.json"
            write_json(out_path, data)
            record.update({
                "note_cache_key": key,
                "title": data["title"],
                "content_sha256": sha256_text(content),
                "content_bytes": len(content.encode("utf-8")),
            })
        except Exception as exc:  # parse/validation failure must be explicit
            record["status"] = "parse_error"
            record["error"] = f"{type(exc).__name__}: {exc}"
    append_log(record)
    if record["status"] != 200:
        with _print_lock:
            print(f"  non-200: {slug} -> {record['status']} {record.get('error') or ''}", flush=True)
    return record


def fetch_many(slugs: list[str], limiter: RateLimiter, log: dict, label: str) -> list[dict]:
    records = []
    total = len(slugs)
    if not total:
        return records
    done = 0
    started = time.time()
    with fut.ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
        futures = {pool.submit(fetch_and_store, slug, limiter, log): slug for slug in slugs}
        for f in fut.as_completed(futures):
            slug = futures[f]
            try:
                rec = f.result()
            except Exception as exc:
                rec = {"slug": slug, "status": "fetch_exception", "error": f"{type(exc).__name__}: {exc}",
                       "fetched_at": iso_now()}
                append_log(rec)
            log[slug] = rec
            records.append(rec)
            done += 1
            if done % 100 == 0 or done == total:
                elapsed = time.time() - started
                rate = done / elapsed if elapsed else 0
                with _print_lock:
                    print(f"[{label}] {done}/{total} done ({rate:.1f} req/s) elapsed={elapsed:.0f}s", flush=True)
    return records


def fetch_manifest_and_homepage(limiter: RateLimiter) -> tuple[dict, dict, dict]:
    SOURCE_DIR.mkdir(parents=True, exist_ok=True)
    # 1) Global title/alias -> slug manifest.
    manifest_url = f"{BASE}/notes/manifest.json"
    resp = http_get(manifest_url, limiter)
    if resp.status != 200:
        raise SystemExit(f"Could not fetch {manifest_url}: status={resp.status} error={resp.error}")
    write_json_bytes(SOURCE_DIR / "manifest.json", resp.body)
    manifest = json.loads(resp.body.decode("utf-8"))
    if not isinstance(manifest, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in manifest.items()):
        raise SystemExit("Unexpected /notes/manifest.json shape (expected object of string -> string)")
    manifest_meta = {
        "url": manifest_url,
        "status": resp.status,
        "fetched_at": resp.fetched_at,
        "bytes": len(resp.body),
        "sha256": sha256_bytes(resp.body),
        "entries": len(manifest),
        "unique_slugs": len(set(manifest.values())),
    }

    # 2) Homepage initial data (entry point).
    home_url = SOURCE_URL
    home = http_get(home_url, limiter)
    home_meta = {"url": home_url, "status": home.status, "fetched_at": home.fetched_at,
                 "bytes": len(home.body), "error": home.error}
    if home.status == 200:
        write_json_bytes(SOURCE_DIR / "homepage.html", home.body)
        try:
            init_json = extract_initial_data_json(home.text())
            (SOURCE_DIR / "homepage_initial_data.json").write_text(init_json, encoding="utf-8", newline="\n")
            init = json.loads(init_json)
            cache = init.get("noteCache") or {}
            home_meta["note_cache_keys"] = list(cache.keys())
            home_meta["route_state"] = init.get("routeState")
            home_meta["initial_data_sha256"] = sha256_text(init_json)
        except Exception as exc:
            home_meta["error"] = f"parse: {type(exc).__name__}: {exc}"

    write_json(SOURCE_DIR / "source_meta.json", {"manifest": manifest_meta, "homepage": home_meta,
                                                 "captured_at": iso_now()})
    return manifest, manifest_meta, home_meta


def normalize_link_target(target: str, alias_map: dict, special_aliases: dict) -> str | None:
    """Map a wikilink target to a canonical slug when it is a known alias."""
    if target in special_aliases:
        return special_aliases[target]
    if target in alias_map:
        return alias_map[target]
    # Frontend Ec() canonicalization for title-like paths.
    decoded = urllib.parse.unquote(target)
    title_like = decoded.replace("_", " ")
    if title_like in alias_map:
        return alias_map[title_like]
    return None


def discover_targets(live_slugs: list[str], alias_map: dict, special_aliases: dict, log: dict):
    """Collect every internal link target and report any not yet fetched."""
    live_set = set(live_slugs)
    unfetched = {}
    for slug in sorted(live_slugs):
        path = DATA_DIR / f"{slug}.json"
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            print(f"  WARN cannot reload {path}: {exc}", flush=True)
            continue
        content = data.get("contentMarkdown", "")
        raw_targets = [w["raw_target"] for w in parse_wikilinks(content)]
        for raw in raw_targets:
            if not raw:
                continue
            resolved, _method = resolve_wikilink_target(raw, live_set, alias_map, special_aliases)
            candidate = resolved if resolved is not None else raw
            if candidate in log:
                continue
            if resolved is None and SAFE_SLUG_RE.match(candidate):
                unfetched.setdefault(candidate, set()).add(slug)
    return unfetched


def unresolved_wikilink_targets(live_slugs: list[str], alias_map: dict, special_aliases: dict) -> list[str]:
    """Distinct raw wikilink targets (after manifest/alias resolution) that are not live notes."""
    live_set = set(live_slugs)
    unresolved = set()
    for slug in sorted(live_slugs):
        data = json.loads((DATA_DIR / f"{slug}.json").read_text(encoding="utf-8"))
        for w in parse_wikilinks(data.get("contentMarkdown", "")):
            raw = w["raw_target"]
            if not raw:
                continue
            resolved, _ = resolve_wikilink_target(raw, live_set, alias_map, special_aliases)
            if resolved is None:
                unresolved.add(raw)
    return sorted(unresolved)


def probe_unresolved_targets(live_slugs: list[str], alias_map: dict, special_aliases: dict,
                              log: dict, limiter: RateLimiter) -> dict:
    """HTTP-check every unresolved wikilink target (title-style URL) so nothing is dropped silently."""
    existing = {}
    if PROBE_PATH.exists():
        try:
            existing = json.loads(PROBE_PATH.read_text(encoding="utf-8"))
        except Exception:
            existing = {}
    unresolved = unresolved_wikilink_targets(live_slugs, alias_map, special_aliases)
    print(f"[probe] {len(unresolved)} distinct unresolved wikilink targets to verify", flush=True)
    new_live = []
    for i, raw in enumerate(unresolved, 1):
        if raw in existing and existing[raw].get("status") is not None:
            continue
        if raw in log:
            rec = log[raw]
            existing[raw] = {"raw_target": raw, "probe_url": rec.get("url"), "status": rec.get("status"),
                             "attempts": rec.get("attempts"), "fetched_at": rec.get("fetched_at"),
                             "error": rec.get("error"), "via": "slug_fetch_log", "note_slug": None}
            continue
        url = title_probe_url(raw)
        resp = http_get(url, limiter)
        rec = {"raw_target": raw, "probe_url": url, "status": resp.status, "attempts": resp.attempts,
               "fetched_at": resp.fetched_at, "error": resp.error, "via": "title_probe", "note_slug": None}
        if resp.status == 200:
            try:
                key, data, _ = parse_note_page(resp.body)
                rec["note_cache_key"] = key
                rec["note_slug"] = data.get("slug")
                rec["title"] = data.get("title")
                note_slug = data.get("slug")
                if note_slug and SAFE_SLUG_RE.match(note_slug) and note_slug not in log:
                    write_json(DATA_DIR / f"{note_slug}.json", data)
                    content = data["contentMarkdown"]
                    new_log = {
                        "slug": note_slug, "url": url, "status": 200, "attempts": resp.attempts,
                        "fetched_at": resp.fetched_at, "content_type": resp.content_type,
                        "bytes": len(resp.body), "error": None, "note_cache_key": key,
                        "title": data["title"], "content_sha256": sha256_text(content),
                        "content_bytes": len(content.encode("utf-8")), "discovered_via": f"probe:{raw}",
                    }
                    append_log(new_log)
                    log[note_slug] = new_log
                    new_live.append(note_slug)
            except Exception as exc:
                rec["error"] = f"parse: {type(exc).__name__}: {exc}"
        existing[raw] = rec
        if i % 50 == 0 or i == len(unresolved):
            print(f"[probe] {i}/{len(unresolved)} checked", flush=True)
            write_json(PROBE_PATH, {k: existing[k] for k in sorted(existing)})
    write_json(PROBE_PATH, {k: existing[k] for k in sorted(existing)})
    return {"entries": existing, "new_live": new_live}


def load_discovered() -> dict:
    if DISCOVERED_PATH.exists():
        try:
            return json.loads(DISCOVERED_PATH.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fetch-only", action="store_true", help="only fetch raw data; do not build outputs")
    ap.add_argument("--rebuild", action="store_true", help="do not fetch; rebuild outputs from data/")
    ap.add_argument("--fresh", action="store_true", help="delete prior fetch log/note data before starting")
    args = ap.parse_args()

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if args.fresh:
        for path in DATA_DIR.glob("*.json"):
            path.unlink()
        if LOG_PATH.exists():
            LOG_PATH.unlink()
        if DISCOVERED_PATH.exists():
            DISCOVERED_PATH.unlink()

    limiter = RateLimiter(RATE_INTERVAL)
    log = load_log()

    # Always reload source metadata from existing files when rebuilding.
    if args.rebuild and (SOURCE_DIR / "manifest.json").exists():
        manifest = json.loads((SOURCE_DIR / "manifest.json").read_text(encoding="utf-8"))
        manifest_meta = json.loads((SOURCE_DIR / "source_meta.json").read_text(encoding="utf-8")).get("manifest", {})
        print(f"[rebuild] loaded source manifest: {len(manifest)} aliases, {len(set(manifest.values()))} slugs", flush=True)
    else:
        print("[manifest] fetching /notes/manifest.json and homepage ...", flush=True)
        manifest, manifest_meta, home_meta = fetch_manifest_and_homepage(limiter)
        print(f"[manifest] {len(manifest)} title/alias entries -> {len(set(manifest.values()))} unique slugs", flush=True)
        if home_meta.get("error"):
            print(f"[homepage] WARN: {home_meta['error']}", flush=True)

    alias_map = manifest
    unique_slugs = sorted(set(manifest.values()))
    all_safe = all(SAFE_SLUG_RE.match(s) for s in unique_slugs)
    if not all_safe:
        bad = [s for s in unique_slugs if not SAFE_SLUG_RE.match(s)]
        print(f"WARN unsafe manifest slugs: {bad[:10]}", flush=True)

    special_aliases = {}
    about_slug = alias_map.get("About these notes")
    if about_slug:
        special_aliases["About_these_notes"] = about_slug

    if args.rebuild:
        live_slugs = sorted(s for s, r in log.items() if r.get("status") == 200 and (DATA_DIR / f"{s}.json").exists())
        print(f"[rebuild] {len(log)} logged targets, {len(live_slugs)} live notes; skipping network", flush=True)
    else:
        # Phase 1: fetch every unique slug in the manifest (live notes + recorded 404 targets).
        pending = [s for s in unique_slugs if s not in log]
        print(f"[fetch] manifest targets: {len(unique_slugs)}, already logged: {len(unique_slugs) - len(pending)}, to fetch: {len(pending)}", flush=True)
        if pending:
            fetch_many(pending, limiter, log, "manifest")

        # Phase 2: link-graph closure. Fetch any live target referenced from notes but absent from manifest.
        discovered = load_discovered()
        while True:
            live_slugs = sorted(s for s, r in log.items() if r.get("status") == 200 and (DATA_DIR / f"{s}.json").exists())
            unfetched = discover_targets(live_slugs, alias_map, special_aliases, log)
            if not unfetched:
                break
            extras = sorted(unfetched)
            print(f"[closure] {len(extras)} link targets not in manifest/log; fetching: {extras[:10]}", flush=True)
            for s in extras:
                discovered.setdefault(s, {"via": sorted(unfetched[s]), "in_manifest": False})
                discovered[s]["via"] = sorted(set(discovered[s]["via"]) | unfetched[s])
            fetch_many(extras, limiter, log, "closure")
            write_json(DISCOVERED_PATH, discovered)
            # Safety: if a target was fetched as 404 it is now in log, so loop terminates.

        # Phase 3: probe unresolved title-style wikilinks (HTTP status recorded for each).
        probe_info = probe_unresolved_targets(live_slugs, alias_map, special_aliases, log, limiter)
        if probe_info["new_live"]:
            print(f"[probe] discovered extra live notes: {probe_info['new_live']}", flush=True)

        # Record which discovered targets ended up live.
        for slug, info in discovered.items():
            rec = log.get(slug, {})
            info["status"] = rec.get("status")
            info["title"] = rec.get("title")
            info["in_manifest"] = slug in set(unique_slugs)
        write_json(DISCOVERED_PATH, discovered)
        live_slugs = sorted(s for s, r in log.items() if r.get("status") == 200 and (DATA_DIR / f"{s}.json").exists())

        # Persist a readable fetch log map + summary.
        write_json(DATA_DIR / "_fetch_log.json", {k: log[k] for k in sorted(log)})
        status_counts = Counter(str(r.get("status")) for r in log.values())
        probe_entries = probe_info["entries"]
        probe_counts = Counter(str(r.get("status")) for r in probe_entries.values())
        summary = {
            "generated_at": iso_now(),
            "source": SOURCE_URL,
            "manifest_aliases": len(manifest),
            "manifest_unique_slugs": len(unique_slugs),
            "fetch_log_entries": len(log),
            "status_counts": dict(sorted(status_counts.items())),
            "live_notes": len(live_slugs),
            "discovered_not_in_manifest": [s for s in discovered if s not in set(unique_slugs)],
            "unresolved_wikilink_targets": len(probe_entries),
            "unresolved_target_status_counts": dict(sorted(probe_counts.items())),
        }
        write_json(DATA_DIR / "_fetch_summary.json", summary)
        print("[summary] " + json.dumps(summary, ensure_ascii=False), flush=True)

    if args.fetch_only:
        return 0

    # Build derived archive files.
    import build_archive  # imported lazily so --fetch-only works without it
    build_archive.build(ROOT, limiter)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
