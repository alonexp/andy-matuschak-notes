---
title: "Building local-first apps"
slug: "zFJo4Xj8Lo4kjrustUjqh6S"
source_url: "https://notes.andymatuschak.org/zFJo4Xj8Lo4kjrustUjqh6S"
fetched_at: "2026-12-16T10:51:39Z"
---

# Building local-first apps

… is incredibly difficult!

*   [Local-first Software (Ink & Switch)](https://www.inkandswitch.com/local-first.html)

*   [[zL5L1tWgzqjwVSH6d2Y95nk:::CouchDB]]

*   [Dolt](https://github.com/dolthub/dolt), a SQL database with Git-style versioning

## Event sourcing approaches

*   [Building offline-first web and mobile apps using event-sourcing – Living structure – Blog by @flpvsk](https://flpvsk.com/blog/2019-07-20-offline-first-apps-event-sourcing/)
*   [Building a collaborative React app with Flushout | William Saar’s dev blog](https://saarw.github.io/dev/2020/03/02/building-a-collaborative-react-app-with-flushout.html)
*   [Blog post on Superhuman’s approach](https://blog.superhuman.com/architecting-a-web-app-to-just-work-offline-part-1/)
*   [Blog post on Quip’s approach](https://blog.superhuman.com/architecting-a-web-app-to-just-work-offline-part-1/)
*   [Detailed Design | Replicache Docs](https://doc.replicache.dev/design)

## “0data”

i.e. an approach which advocates for data stored entirely locally, and in servers under your control.

*   [Zero Data App](https://0data.app/glance/)
*   [rosano (Rosano) · GitHub](https://github.com/rosano)
*   [remoteStorage.js — remoteStorage.js 2.0.0-beta.0 documentation](https://remotestoragejs.readthedocs.io/en/latest/index.html)

## Just using the file system

*   speed of lstat
    *   [Git Speed · GitHub](https://gist.github.com/emanuelez/1758346)
    *   was able to stat 50k files on my computer in &lt;200ms!
    *   writing 50k small files took 6.3s
*   [GitHub - paulmillr/chokidar: Minimal and efficient cross-platform file watching library](https://github.com/paulmillr/chokidar)
*   [directory structure - Why does git store objects in directories with the first two characters of the hash? - Stack Overflow](https://stackoverflow.com/questions/18731887/why-does-git-store-objects-in-directories-with-the-first-two-characters-of-the-h)
*   Storage via GCS:
    *   $0.05 / 10k writes or lists
    *   $0.004 / 10k reads

## Storage

One challenge is that it’s very useful to have a SQL database, but browsers just provide a NoSQL store (IndexedDB).

*   [sql.js](https://sql.js.org) is Emscripten-ified SQLite, but can’t persist changes.
    *   to persist: [GitHub - jlongster/absurd-sql: sqlite3 in ur indexeddb (hopefully a better backend soon)](https://github.com/jlongster/absurd-sql)
*   [nanoSQL](https://nanosql.io) offers an isomorphic interface abstracting several DB layers
    *   last updated in ’17?  or ’19?




