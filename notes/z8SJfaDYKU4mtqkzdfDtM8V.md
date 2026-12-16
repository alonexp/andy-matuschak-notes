---
title: "Cloud software architectures encourage user data siloing"
slug: "z8SJfaDYKU4mtqkzdfDtM8V"
source_url: "https://notes.andymatuschak.org/z8SJfaDYKU4mtqkzdfDtM8V"
fetched_at: "2026-12-16T10:47:53Z"
---

# Cloud software architectures encourage user data siloing

Traditional desktop software reads and writes from the file system. Until recently, one tool usually been able to access files created by another. The shared file system encourages a natural medium of exchange and cooperation across software packages.

By contrast, user data in cloud software applications can’t be stored in a traditional file system, since the cloud software has no reasonable way to access and manipulate that information in a distributed fashion. So instead, each application has its own database, and the user’s data ends up stored there.

This inverts the traditional relationship between software and user data. Traditionally, people use many pieces of software to operate on their data—it’s a many-to-many relationship. But in a cloud software model, users’ data is conceptualized as being “within” an app. Apps can develop APIs to communicate, but these are unique per-app, so interoperation is an N^2 burden.

![](BearImages/3C38738B-1F53-4854-8224-D5F38C4FCF7A/page1image27668256.png) 

This is the main problem [[zUQKBZwUMVLRY6T5Q1h4oGo:::Tim Berners-Lee]] is trying to solve with [[zWESrVASnr33aH3V86WHora:::Solid (self-hosted web storage architecture)]]. The [[z16saR7ZJv6f7nbMc2uM4Xk:::Distributed web]] also attempts to solve this problem.




