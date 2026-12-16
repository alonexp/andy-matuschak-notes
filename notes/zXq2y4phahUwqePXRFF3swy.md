---
title: "It’s hard to make durable links"
slug: "zXq2y4phahUwqePXRFF3swy"
source_url: "https://notes.andymatuschak.org/zXq2y4phahUwqePXRFF3swy"
fetched_at: "2026-12-16T11:00:16Z"
---

# It’s hard to make durable links

One of the key challenges with developing a memex-like system is to create a system of making associations which will remain durable over time.

URLs which reference files on disk will rapidly rot. You want a URI, not a URL. The difference is that a URL includes detailed information about a resource’s location, which we don’t really want to specify.

A URN (Uniform Resource Name) is more appropriate for durable associations. That might look something like `urn:isbn:978-3-16-148410-0`.  Then you just need a resolver which can take that URN and turn it into something accessible.

## Drawbacks of using opaque identifiers as URNs

One simple way to achieve this is to use UUIDs or timestamps as URNs, but that has a few drawbacks.

ISBNs are a useful way of referring to books because they’re universal: you and I can both refer to the same book by the same name. It’s harder to achieve that effect with an archived web page or a note on disk.

It would be nice, too, if the URN were human-readable. What book does that ISBN refer to? No idea! If we’re writing in Markdown or something, we can supply a title for the link, but that will rapidly get tedious, and it amounts to repeating ourselves. 

---

## References

[You Only Find What You Have Identified • Zettelkasten Method](https://zettelkasten.de/posts/add-identity/)

> It is time-based, and a timestamp like “2014-02-26 9:39am” is concatenated and turns into “201402260939”, for example.
>
> Whenever I **reference** a note, I use the target’s ID and prefix my reference-glyph of choice, the section sign (§). This way, I end up with §201402260939. 




