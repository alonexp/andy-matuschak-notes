---
title: "Klokmose et al. - 2015 - Webstrates"
slug: "zR6q9f6Cf5rb5pTkKmx9WWE"
source_url: "https://notes.andymatuschak.org/zR6q9f6Cf5rb5pTkKmx9WWE"
fetched_at: "2026-12-16T10:56:45Z"
---

# Klokmose et al. - 2015 - Webstrates

```yaml
referenceArchiveUUID: "c9fb756e-d5d3-4ead-9aa4-f88baac8146a"
fullTitle: "Webstrates: Shareable Dynamic Media"
authors: ["Clemens N. Klokmose","James R. Eagan","Siemen Baader","Wendy Mackay","Michel Beaudouin-Lafon"]
```

This paper introduces [[z6dYBNwwiFPkvUXRzhWGyQm:::Webstrates]], a platform for malleable, sharable, distributable media. Via [[z9kzYUuqT3dmhyD5JTqxpyt:::Joel Chan]]. First author [[zHjCNQ5JvPCd1Htwo38ChLf:::Clemens Klokmose]].

The central idea: let the Web do the work. Webstrates are synced DOM trees published at a known URL. By composition (i.e. iframes), you can combine these to create multiple personalized views on the same data, accessible on any device, by multiple people at once. Individual webstrates may represent a data model, or an interface element, or both.

This is a truly outstanding paper—a really rare example of the kind of [[Human-computer interaction]] work I want to see more of. It’s a sweeping concept, executed with pragmatism and parsimony, grounded with real implementations in several compelling serious-use case studies.

Q. Three main attributes of Webstrates introduced in the paper?
A. malleable, sharable, distributable [☉](orbit://task/FjI9V5GxQG614ALA7_pyqQ)

Q. What’s meant by “distributable” in this paper?
A. Accessible across form factors and platforms. [☉](orbit://task/0JCHPLO2QMSUhQ6CmE8qpA)

Q. How do webstrates compose?
A. [[Transclusion]], via iframes [☉](orbit://task/aMTQWrXCRhOI8OpRrUc1iA)

Q. Main differences from Smalltalk?
A. e.g. Sharable and distributed; DOM as model / view layer. [☉](orbit://task/3xQUplj7RVuDHw5Hr1J-7Q)

Q. Main differences from Hypercard?
A. e.g. Sharable and distributed; authoring environment more malleable; web tech more powerful. [☉](orbit://task/bZLlpwUYS7qg6rshru93vQ)

Q. Main differences from Lively?
A. e.g. embraces the web as programming model; emphasizes real-time collaboration [☉](orbit://task/Dk6dM6WCQwunlbP6Dcbs-A)

Q. Main difference from Meteor / React+Firebase / etc?
A. The page itself is shared, not the model. [☉](orbit://task/Z4Xig6a8RjSNoxesEvMVOA)

Q. How are DOM subtrees synced without conflict?
A. [[Operational transformations]] on DOM serialized to JSON. [☉](orbit://task/SKSRnCBJTA-XkBTpd-x26g)

Q. What is “instrumental interaction”?
A. A philosophy of separating tools from the objects they edit, to be reused in various contexts. [☉](orbit://task/-Ny6zlzRRH6pivbrm9potA)

Q. How is “instrumental interaction” achieved in an image editor?
A. The image content is transcluded inside an editor which modifies it. [☉](orbit://task/XDb-SJrUS3eEWYPr0WXldg)

Q. How are personalized editors achieved?
A. Content is transcluded into a user’s preferred editor, which may further modify its presentation through style sheets. [☉](orbit://task/yldGNu4PS928482ACsHKCg)

Q. If a tool is instantiated in several editors, how is per-host state achieved?
A. “Instantiation elements” contain instance-specific elements as siblings of the transcluded tool; the tool accesses those elements for state storage. [☉](orbit://task/N5nSxFgFS3SBkbGd_4bn_g)

Q. How to share a Webstrates instrument with someone else?
A. Just copy/paste its DOM subtree! [☉](orbit://task/35JGSfTqTAqHuOc3Lg3dEg)

Q. Give an example of malleability achieved via Webstrates.
A. e.g. Alice adds a citation tool to her paper editor. [☉](orbit://task/M6OlTcx7QHK_RDxuGCmGNA)

Q. Main implementation challenge for the “instantiation element” pattern?
A. Modern browsers prohibit cross-origin iframe traversal—necessary for a tool to access its siblings. [☉](orbit://task/4V4i8lsdReGyLeu2jLA2tQ)

Q. How is malleability of presented content achieved?
A. Custom style sheets. [☉](orbit://task/nRvr2vqkTiGF-NwaWvyyPg)

Q. What problem does the syncing model cause for idiosyncratic malleability?
A. The DOM is synced, so personalization can’t involve modifying DOM elements. [☉](orbit://task/sR_WlJz2Ri2-aIzzDvvePg)

*   “The citation instrument replaces the selected text with the proper citation, formatted according to the editor’s style, e.g. “(Goodman, 1993)” in Alice’s editor and “[11]” in Bob’s.”
    *   … but that’s data! It’s synced! How can the editors offer personalized presentation?

Two excellent case studies:

> Using instrumental interaction, Alice has created a citation tool for her editor to add references. She performs remote user interface extension at run-time, opening Bob’s editor and adding the citation tool to his toolbar. This is a malleable interface: Alice modifies Bob’s editor to hide his toolbar and make it appear when he hovers over it. Bob performs live tranclusion of figures, sketching a rough figure on a tablet which updates in real time in the paper editor on his laptop as Alice corrects it with her vector-graphics editor.

> Case study 2 illustrates Alice and Bob preparing and giving a talk. Alice creates a slideshow in an editor that contains many of the same tools as her paper editor, including her citation tool. During their collaborative slideshow design, Alice shares the slideshow with Bob, and navigates through it remotely as they discuss it via video chat. Bob adds notes and she updates the slides immediately. At the conference, Alice gives a distributed slideshow presentation. Audience members can see the slides on their personal devices and pose questions. The session chair selects three questions that are displayed on Alice’s final slide.




