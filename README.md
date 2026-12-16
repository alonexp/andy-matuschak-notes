# Andy Matuschak's Public Notes — Private Archive Mirror

This repository is a complete, unmodified archive of Andy Matuschak's public working notes at <https://notes.andymatuschak.org/>.

- **Source URL:** <https://notes.andymatuschak.org/>
- **Archive / capture date:** first request `2026-12-16T10:44:44Z`, last request `2026-12-16T11:00:56Z` (ISO 8601 UTC)
- **Notes archived:** **2003**
- **Raw content:** each note's `contentMarkdown` is preserved byte-for-byte as UTF-8; the readable `notes/<slug>.md` files prepend a small YAML front matter (`title`, `slug`, `source_url`, `fetched_at`) without altering the body.

## Why this repository is private

At capture time the site had **no explicit license or permission statement** for bulk redistribution. The archive is therefore kept in a private GitHub repository and is not published publicly. All notes remain the work of Andy Matuschak; the original links and attribution are preserved in every file.

## How the full corpus was discovered

The site has no reader-facing index. The archive used every available entry point and cross-checked them:

1. **Site manifest:** `https://notes.andymatuschak.org/notes/manifest.json` — 5,862 title/alias entries mapping to 3,918 unique slug values.
2. **Homepage embedded data:** the homepage embeds `notetower-initial-data` JSON with `noteCache` for *About these notes*; its canonical slug was cross-checked against the manifest.
3. **Note pages:** every live slug returns HTML with `notetower-initial-data` -> `noteCache[slug].data` containing `title`, `contentMarkdown`, `linkedNoteSlugs`, `backlinkedNotes`, `ctimeMillis`, `mtimeMillis`. This JSON is the authoritative source for `contentMarkdown`.
4. **Link-graph closure:** every `[[target:::title]]` wikilink and `linkedNoteSlugs` value in every note was resolved and checked. Any target not in the manifest was fetched; all extras returned HTTP 404.
5. **Unresolved targets probed:** all 317 distinct wikilink targets that do not resolve to a live note were requested by their title-style URL; all returned HTTP 404 and are listed in `links.json`.
6. **No sitemap / robots / search index:** `sitemap.xml` and `robots.txt` returned HTTP 404; the site's front-end uses the manifest itself for title lookup. The complete list of entries in `/notes/manifest.json` was fetched, not just the homepage or a single note.

### Accounting of the manifest

| Category | Count |
|---|---:|
| Manifest title/alias entries | 5,862 |
| Unique slug values in manifest | 3,918 |
| Live public notes archived (HTTP 200 with note data) | 2,003 |
| Manifest targets returning HTTP 404 (unavailable/unpublished) | 1,915 |
| Distinct unresolved wikilink targets probed, all HTTP 404 | 317 |
| — slug-style targets not in manifest, fetched during link closure (all 404) | 140 |
| — title-style targets probed separately (all 404) | 177 |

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
2. re-fetches the source of **all 2,003 live notes** and compares `title` and the SHA-256 of `contentMarkdown` byte-for-byte (must be 0 missing / 0 mismatched);
3. recomputes per-note paragraph / non-empty-line statistics from the stored content, checks anchors/truncation indicators and compares against `stats.json`;
4. validates the internal link graph, including every unresolved target;
5. compares a deterministic sample of rendered HTML note text against the Markdown content to confirm the stored body is the full note, not a preview;
6. writes the full report to `VERIFICATION.md` and exits non-zero if any assertion fails.

## Collection politeness

- Clear User-Agent: `andy-matuschak-notes-archive/1.0` (with repository reference).
- Low concurrency: 4 worker threads; global rate limiter (>= 120 ms between request starts).
- Bounded retries: at most 3 retries with exponential backoff; every non-200 status and error is recorded in `data/_fetch_log.json` (never silently skipped).
