---
title: "LevelDB"
slug: "zHWV5q7sGXWgXGQasmR8P8M"
source_url: "https://notes.andymatuschak.org/zHWV5q7sGXWgXGQasmR8P8M"
fetched_at: "2026-12-16T10:52:45Z"
---

# LevelDB

LevelDB is a high-performance key-value storage library. Because its primitives are so fast and its library is so simple, it’s easy to compose into more complex programs. Because the interface is quite tight, LevelDB’s API is often used as an abstract interface to a variety of backend stores (e.g. see `abstract-leveldown`).

There are no queries as in a traditional relational database, but data is stored sorted by key, and sequential reads/writes are very fast: hundreds of thousands of operations per second in common scenarios.

So if you wanted to sort objects by `timestamp`, you’d create a parallel “index” level, whose keys are `timestamp~originalKey`  and whose values are `originalKey`. You’d write to this every time you wrote to the original table, and you can query it by doing a sequential read of keys in a particular range.

You can create a “live” streaming interface to a particular query by adding a database hook which will notice all relevant changes on write. This assumes, of course, that writes are only coming from your process.

## Implementations

*   The original implementation, `LevelDB`, by {Jeff Dean and Sanjay Ghemawat}, is platform-independent and written in C. [☉](orbit://task/uwAmdE86UGaMlQm37fdC_g)
*   Javascript bindings:
    *   On the web, LevelDB is the backend (and the conceptual model) for {`IndexedDB`}, which is implemented by all modern browsers. [☉](orbit://task/KQNSAPGWUCuMO0uPTld-mw)
    *   `leveldown` wraps the C interface for Node.js clients
    *   `level-js` wraps IndexedDB with the same interface as `leveldown` (available as an abstract interface as `abstract-leveldown`)
    *   There is no compatible React Native implementation, but `indexeddbshim` can be used to create shim `IndexedDB`  APIs backed by `expo-sqlite`. SQLite has substantially different performance characteristics than LevelDB, so beware!

---

Q. What kinds of “queries” does a LevelDB support?
A. You can read a particular key’s value, or iterate keys/values in a range of keys. [☉](orbit://task/Z606Pw6IU-SAgUKVqRNKBQ)

Q. How would one query by value in LevelDB?
A. You must make an index table whose keys are arranged such that the query can be expressed as a range. [☉](orbit://task/CjvyAlJ9SbKLOIiqvkjGXg)

---




