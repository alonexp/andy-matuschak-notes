---
title: "Han et al. - 2022 - Passages"
slug: "zDcnpuhxLis3CnMLrJWf25V"
source_url: "https://notes.andymatuschak.org/zDcnpuhxLis3CnMLrJWf25V"
fetched_at: "2026-12-16T10:50:50Z"
---

# Han et al. - 2022 - Passages

```yaml
referenceArchiveUUID: "9f3f75aa-3d74-49b2-b1a6-a188f500b8a3"
fullTitle: "Passages: Interacting with Text Across Documents"
authors: ["Han L. Han","Junhang Yu","Raphael Bournet","Alexandre Ciorascu","Wendy E. Mackay","Michel Beaudouin-Lafon"]
```

This paper describes a sensemaking support system informed by interviews with patent examiners and scientists doing literature reviews. They introduce a “passage” primitive (roughly equivalent to a W3 Annotation object) and show how it can be used in an ecosystem of several applications (viewer, manuscript editor, searcher, table editor, etc).

As in [[Latticework]], the viewer supports the creation of passages via direct manipulation (akin to annotation), and the editor supports the placement of passages via drag-and-drop (akin to Latticework’s copy/paste). Unlike Latticework, the clipped passages’ primary “home” is a flat list sidebar representation. They can’t be reordered, and text can’t be interleaved, though notes can be attached to individual passages. 

The interface representations don’t seem very successful to me: the sidebar fits only 2-3 passages on screen at a time; the passages carry little information about their source context; navigation (from source to passage or passage to source) seems disruptive and unconsidered. More deeply, because the main “home” of the passages is the flat sidebar list, sensemaking work done in one richer context (e.g. the canvas) is not easily transported to other places (e.g. the manuscript editor).

The related work section contains a useful bibliography of prior work on active reading and sensemaking.

![](BearImages/662CEFE9-4AD8-47C6-A82E-833EF50DB648/image.png)




