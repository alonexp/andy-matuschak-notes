---
title: "Solid (self-hosted web storage architecture)"
slug: "zWESrVASnr33aH3V86WHora"
source_url: "https://notes.andymatuschak.org/zWESrVASnr33aH3V86WHora"
fetched_at: "2026-12-16T10:59:31Z"
---

# Solid (self-hosted web storage architecture)

See [Home · Solid](https://solidproject.org). The principal is [[zUQKBZwUMVLRY6T5Q1h4oGo:::Tim Berners-Lee]].

This project tries to solve the problem described in [[Cloud software encourages data to be siloed in the application]]. There are some key differences between this architecture and [[z16saR7ZJv6f7nbMc2uM4Xk:::Distributed web]] storage paradigms. Solid’s approach is more like *indirected* storage than *distributed* storage. Your “pod” is still stored on some single server, and you provide that well-known URL to relying parties for storage access.

## Questions

*   Is this all browser mediated? How do backend services access these pods when you’re not online? 




