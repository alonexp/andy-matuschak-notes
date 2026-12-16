---
title: "Lu et al. - 2018 - StreamWiki"
slug: "zRNazYE8jwPBdfsfMvZ6U7L"
source_url: "https://notes.andymatuschak.org/zRNazYE8jwPBdfsfMvZ6U7L"
fetched_at: "2026-12-16T10:56:55Z"
---

# Lu et al. - 2018 - StreamWiki

```yaml
referenceArchiveUUID: "b7f55e4f-1141-4c45-a0dc-18f2c2bc55e8"
fullTitle: "StreamWiki: Enabling Viewers of Knowledge Sharing Live Streams to Collaboratively Generate Archival Documentation for Effective In-Stream and Post Hoc Learning"
authors: ["Zhicong Lu","Seongkook Heo","Daniel J. Wigdor"]
```

The authors design a CSCW system for crowd summarization, tagging, and collaborative filtering in instructional livestreams.

Some interesting affordances:

*   the streamer or the moderator can ask the crowd to summarize a topic that was just discussed
    *   social voting highlights the best summaries
    *   other readers can suggest improvements to summaries, vote on suggested improvements
*   social voting on comments controls whether they’re archived and how they appear in the archive
    *   conversations can continue in the archive via replies
*   highly-upvoted comments will be pinned to the top of the comments area or even scroll across the video (Danmaku)

    Danmaku are archived on summary cards intersecting that timestamp
*   timeline-based histogram of comments
*   TF/IDF-significant tags extracted from comments / summaries and mapped visually on timeline; hover interactions link tags to comments and moments on timeline

![](BearImages/C55EE535-9E62-496A-8B29-43755CDA9D23/F61EE949-FF67-4A3F-B09C-FFB466032483.png)
![](BearImages/C55EE535-9E62-496A-8B29-43755CDA9D23/9E8E6126-0A2D-4435-86F9-A869EFFD85B4.png)

In practice, the researchers struggled with cold start, had trouble getting viewers to participate as they’d hoped.

Q. Term for comments / annotation text scrolling across videos, particularly on Asian video platforms?
A. Danmaku [☉](orbit://task/Od7MMEl7Ty26Ru80FvyJew)




