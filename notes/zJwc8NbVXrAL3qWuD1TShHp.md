---
title: "OEmbed"
slug: "zJwc8NbVXrAL3qWuD1TShHp"
source_url: "https://notes.andymatuschak.org/zJwc8NbVXrAL3qWuD1TShHp"
fetched_at: "2026-12-16T10:53:27Z"
---

# OEmbed

This simple protocol offers a standardized way to get the embedded representation of a URL, possibly subject to constraints (like size or format). See [spec here](https://oembed.com).

Its primary endpoint responds with HTML suitable for embedding a given URL in client web pages. Most vendors (e.g. Medium, Notion) don’t really want to deal with unrestricted remote HTML embedded into their canvases, so they use OAuth through [[zNVJq9m6pmjwit5XzAzHWJ7:::Embed.ly]], which ensures that the HTML consists solely of an iframe and additionally sandboxes / vets providers.

The spec also includes a discovery standard: by embedding a suitable `link` tag into the head of a URL, providers can specify the URL of the OEmbed endpoint for that page. For instance:

    <link rel=“alternate” type=“application/json+oembed”
      href=“http://flickr.com/services/oembed?url=http%3A%2F%2Fflickr.com%2Fphotos%2Fbees%2F2362225867%2F&format=json”
      title=“Bacon Lollys oEmbed Profile” />

It seems to me that the spec could have largely obviated the need for [[zNVJq9m6pmjwit5XzAzHWJ7:::Embed.ly]] by adding a way for responses to specify an iframe URL directly, rather than unbounded HTML.

Leah was one of the authors—neat!




