---
title: "Converting EPUBs to PDFs"
slug: "zBCdnTtNt2cwd31mvtKfgcq"
source_url: "https://notes.andymatuschak.org/zBCdnTtNt2cwd31mvtKfgcq"
fetched_at: "2026-12-16T10:49:27Z"
---

# Converting EPUBs to PDFs

It’s a nightmare. Calibre produces poor and inconsistent results.

One approach that sort of works is to convert to DOCX and then to manually fix issues, then convert to PDF.

This produced vaguely acceptable results:

    pandoc -f epub -t latex -V fontsize=12pt -V geometry:margin=1in -V pagestyle=empty -V geometry:paperwidth=7.3in -V geometry:paperheight=9.3in -o ~/Desktop/Harrison.pdf —pdf-engine=lualatex /Users/andym/Work/Archive/Inbox/The\ Sunken\ Land\ Begins\ to\ Rise\ Again_nodrm.epub 

In the future I think I’ll avoid reading EPUBs if their PDFs aren’t available.




