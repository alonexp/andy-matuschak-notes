# Verification Report

- Generated: `2026-12-16T11:51:25Z`
- Source: <https://notes.andymatuschak.org/>
- Archive snapshot: notes fetched `2026-12-16T10:44:44Z` through `2026-12-16T11:00:56Z`
- **Verdict: PASS**
- Assertion failures: **0**
- Notes in archive: **2003**

## 1. Local byte-level integrity

| Check | Result |
|---|---:|
| `notes/<slug>.md` files expected / found | 2003 / 2003 |
| `data/<slug>.json` files expected / found | 2003 / 2003 |
| `notes/<slug>.md` files checked byte-exact (front matter + raw `contentMarkdown`) | 2003 / 2003 |
| `data/<slug>.json` note objects checked | 2003 / 2003 |
| Manifest / data content SHA-256 mismatches | 0 |
| `notes/<slug>.md` byte mismatches | 0 |
| Data JSON structural issues | 0 |
| `stats.json` local recomputation mismatches | 0 |

Each readable note file is exactly `front_matter(title, slug, source_url, fetched_at)` followed by the original UTF-8 `contentMarkdown` bytes. No normalisation is applied.

## 2. Full source re-fetch comparison

Every archived live note was fetched again from `https://notes.andymatuschak.org/<slug>`; `title` and `contentMarkdown` were extracted from the fresh page's `notetower-initial-data` and compared by SHA-256.

| Check | Count |
|---|---:|
| Notes attempted | 2003 / 2003 |
| HTTP 200 with parsed note data | 2003 |
| Missing / unreadable on re-fetch | 0 |
| Title mismatches | 0 |
| Title SHA-256 mismatches | 0 |
| `contentMarkdown` SHA-256 mismatches | 0 |
| `contentMarkdown` byte-length mismatches | 0 |
| Fresh content vs stored paragraph/stat mismatches | 0 |

**Result: 0 missing, 0 inconsistent, 0 truncated.**

## 3. Coverage proof (no silent omissions)

Discovery entry points and accounting:

- `https://notes.andymatuschak.org/notes/manifest.json`: **5,862** title/alias entries -> **3,918** unique slug values.
- Live public notes archived (HTTP 200 with note data): **2,003**.
- Manifest slug values that return HTTP 404 (unavailable/unpublished): **1,915**; every one recorded in `links.json` under `manifest_unavailable_targets` with its aliases.
- Homepage embedded `noteCache` entry for *About these notes* maps to canonical slug `zWfAoTKF7wKKivTbh7kQLPK` (archived, and reachable at its canonical URL).
- Link graph closure: all `[[target:::title]]` wikilinks and absolute site links in all notes were parsed and resolved.
- Wikilink occurrences: **5,879**; resolved to live notes: **5,290**; unresolved: **589** occurrences across **317** distinct targets.
- Absolute internal Markdown/autolink occurrences to `notes.andymatuschak.org`: **77**; resolved: **77**; unresolved: **0**.
- All **317** distinct unresolved wikilink targets were queried by their title-style URL and returned HTTP **404**; each is listed in `links.json` with status, occurrences and source slugs (never silently dropped).
- `sitemap.xml` and `robots.txt` on the source both return HTTP 404; the site has no separate search index endpoint in its front-end bundle — `/notes/manifest.json` is the site's own title/alias index.
- Source `/notes/manifest.json` re-check: status 200, entries 5862, unique slugs 3918, unchanged since capture: True.

Manifest accounting:

| Category | Count |
|---|---:|
| Manifest title/alias entries | 5,862 |
| Unique slug values in manifest | 3,918 |
| Live notes archived | 2,003 |
| Manifest targets returning HTTP 404 | 1,915 |
| Extra unresolved wikilink targets probed (not in manifest), all 404 | 317 |

## 4. Paragraph / block statistics and truncation checks

Definitions: `paragraphs` = non-empty blocks separated by one or more blank lines in `contentMarkdown`; `nonempty_lines` = lines containing at least one non-whitespace character. Per-note values are in `stats.json` (`per_note`).

| Metric | Total | Min | Median | Mean | Max |
|---|---:|---:|---:|---:|---:|
| Paragraph blocks | 17,415 | 1 | 6 | 8.69 | 179 |
| Non-empty lines | 26,452 | 1 | 8 | 13.21 | 243 |
| Characters | 4,350,788 | 10 | 1,092 | 2,172.14 | 48,435 |
| UTF-8 bytes | 4,411,938 | 10 | 1,109 | 2,202.67 | 49,263 |
| Headings | 3,503 | 1 | 1 | 1.75 | 32 |
| List items | 5,979 | 0 | 0 | 2.99 | 135 |
| Blockquote lines | 1,384 | 0 | 0 | 0.69 | 41 |
| Code fence lines | 332 | 0 | 0 | 0.17 | 2 |
| Wikilink occurrences | 5,879 | 0 | 2 | 2.94 | 71 |

- Notes ending with a newline: **2,003 / 2,003**; notes without final newline: **0**.
- Trailing newline count distribution: `{'3': 81, '5': 1919, '7': 3}`.
- Notes containing U+FFFD replacement character: **0**; containing NUL: **0**.
- Notes with zero paragraph blocks: **0**.
- Full source hash + byte-length match on every note confirms there is no truncation relative to source; fresh paragraph/stat recomputation matched stored stats for every note.

## 5. Link resolution statistics

| Category | Count |
|---|---:|
| Internal link occurrences (wikilinks + absolute site links) | 5,956 |
| — `[[target:::title]]` wikilink occurrences | 5,879 |
| — absolute `notes.andymatuschak.org` Markdown/autolink occurrences | 77 |
| Resolved internal occurrences | 5,367 |
| Unresolved internal occurrences | 589 |
| Distinct unresolved wikilink targets (all HTTP 404) | 317 |
| Manifest unavailable slug targets (all HTTP 404) | 1,915 |
| External Markdown/autolink occurrences (http/https/mailto) | 2,796 |
| External unique URLs | 2,392 |
| Other-scheme / relative-unresolved link occurrences (orbit:, message:, urn:, file:, broken relative) | 2,339 |
| Notes with zero inbound resolved internal links | 614 |
| Notes with zero outbound resolved internal links | 675 |
| Notes reachable from *About these notes* via directed resolved links | 1,114 / 2,003 |
| Notes not reachable from *About these notes* via directed links (still in manifest and archived) | 889 |

All resolved targets exist in `notes/<slug>.md`; all unresolved targets are explicitly listed in `links.json` (`unresolved_targets`, `manifest_unavailable_targets`, `other_or_relative_links`, `relative_unresolved_links`, `empty_url_links`).

## 6. Rendered-text sample comparison

Deterministic sample of **18** notes (includes About, shortest/longest, most paragraphs, most internal links, most assets, HTML-image note and random seed 20261216). Rendered note text was extracted from `<div class="MarkdownContainer">` in the fresh HTML page and compared with plain-text conversion of the stored Markdown body (token multiset coverage, character ratio, tail match). Pass requires container found, token coverage >= 0.98, tail match, ratio in [0.95, 1.05].

| Slug | Title | MD chars | Rendered chars | Ratio | Token coverage | Tail match | Pass |
|---|---|---:|---:|---:|---:|---|---|
| `zWfAoTKF7wKKivTbh7kQLPK` | About these notes | 1,514 | 1,155 | 1.000 | 1.0000 | True | PASS |
| `z6o812Byd7FbDk3t6bPTa5d` | PDF | 10 | 3 | 1.000 | 1.0000 | True | PASS |
| `z7EuuFrSgYUU9hykNZJJPUP` | CHI | 10 | 3 | 1.000 | 1.0000 | True | PASS |
| `z5C2p9LqYPSjhK5eoZ6Z28i` | Vision Pro | 48,435 | 45,221 | 1.000 | 1.0000 | True | PASS |
| `zPQ2ZZdMCQqRFF1E7nBKAM9` | Reflections on 2020 as an independent researcher | 40,672 | 38,816 | 1.000 | 1.0000 | True | PASS |
| `zAQj4GEE7PWDDcSreCGHTP9` | In the Cells of the Eggplant - Chapman | 36,654 | 32,937 | 1.000 | 1.0000 | True | PASS |
| `z4aHDptpw3omTUsaMq1wRpj` | Log: improve background domain knowledge | 23,055 | 20,793 | 1.000 | 1.0000 | True | PASS |
| `zKPv6qkSErdRGqyryvgS2wS` | Mnemonic medium | 8,245 | 5,492 | 1.000 | 1.0000 | True | PASS |
| `zCAUiGe5aHakEY2F6YMdamU` | Self-Therapy - Earley | 12,125 | 8,218 | 1.000 | 1.0000 | True | PASS |
| `zHuC7w2YnQrzoF44XwUKCoV` | Chapter 13 Inference with mathematical models \| Introduction to Moder | 23,366 | 13,759 | 1.003 | 0.9970 | True | PASS |
| `z4QXCRm7gfK3Rw7Zma5ETBd` | The capacity to be alone | 1,713 | 1,622 | 1.000 | 1.0000 | True | PASS |
| `zG2RNJeLaP4i6rk3PF6aRzN` | Deck of cards as non-fiction medium | 359 | 295 | 1.000 | 1.0000 | True | PASS |
| `z8VaTq89LUfrqdxFG2BrF8F` | Cherries | 15 | 8 | 1.000 | 1.0000 | True | PASS |
| `zRjguCrsEK2Yh31J1vjXKMu` | Calm technology | 2,218 | 1,222 | 1.000 | 1.0000 | True | PASS |
| `zKMdUvghDYaHbMFa8xfLLuG` | Artichoke | 16 | 9 | 1.000 | 1.0000 | True | PASS |
| `zJVYdtDqVvFbBDaF1fbW5ZT` | Anderson et al. - 1985 - Intelligent Tutoring Systems | 4,168 | 3,744 | 0.999 | 1.0000 | True | PASS |
| `zMjVwTZCK3vJmfxqexQVYYQ` | Cantor | 424 | 288 | 1.000 | 1.0000 | True | PASS |
| `zT8UTKmMGm5n99i3brquHUm` | All-you-can-read subscription services | 690 | 294 | 1.000 | 1.0000 | True | PASS |

Sample result: **18 / 18 passed**; failed: **0**.

## 7. Assets

- Unique referenced asset URLs: **466**
- Mirrored successfully under `assets/`: **464** files, **484,151,503** bytes (461.7 MiB), all size+SHA-256 verified against `assets/manifest.json`.
- Source-broken asset references (HTTP 404) recorded in `assets/manifest.json` and `links.json`: **2**
  - `https://notes.andymatuschak.org/13-foundations-mathematical_files/figure-html/twoSampleNormalsStacked-1.png` (status 404)
  - `https://notes.andymatuschak.org/Pasted%20image%2020240104073622.png` (status 404)
- Note references to assets match the asset manifest; no referenced asset was silently omitted.

## 8. Unresolved targets re-probe

- Distinct unresolved wikilink targets re-requested from source: **317**; HTTP status counts: `{'404': 317}`; now live: **0**.
- Sampled manifest-unavailable slug targets re-requested: **20**; status counts: `{'404': 20}`; now live: **0**.

## 9. Anomalies and notes (explicit, not hidden)

- No unexpected anomalies beyond the source-level broken references listed below.

Known source-side issues / recorded non-note targets:
- **1,915 manifest slug targets return HTTP 404** (manifest includes single legacy block-id keys without live pages). They are not notes; all are recorded in `links.json` `manifest_unavailable_targets` with aliases and status.
- **317 distinct unresolved wikilink targets** appear in note bodies (bare `[[Person Name]]`, `[[YYYY-MM-DD]]`, etc.); all probed HTTP 404 and listed in `links.json` with sources.
- **2 source-broken asset references** (`Pasted%20image%2020240104073622.png`, `./13-foundations-mathematical_files/figure-html/twoSampleNormalsStacked-1.png`) return HTTP 404 and are recorded.
- **2 empty-destination Markdown links** (`[...](<>)`) exist in source content; recorded in `links.json` `empty_url_links`.
- **2,339 other-scheme/relative link occurrences** (mostly `orbit://task/...`, `message:`, `urn:`, one `file:`) are not note links; recorded in `links.json` `other_or_relative_links`.
- **889 notes are not reachable from *About these notes* via directed resolved links**; they are still part of the full `/notes/manifest.json` corpus and were archived and re-fetched successfully. This reflects the site's link graph, not missing notes.

## 10. Failures

- None. All assertions passed.

## Reproduce

```bash
python scripts/collect.py      # collect (resumes) and build
python scripts/verify.py       # re-fetch all notes, verify, write VERIFICATION.md
```
