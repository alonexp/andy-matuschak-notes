---
title: "Embed.ly"
slug: "zNVJq9m6pmjwit5XzAzHWJ7"
source_url: "https://notes.andymatuschak.org/zNVJq9m6pmjwit5XzAzHWJ7"
fetched_at: "2026-12-16T10:55:27Z"
---

# Embed.ly

This service abstracts some of the complexities and security issues which surround embedded content on the web. This service helps Wordpress, Medium, Notion, etc offer the ability to embed, say, Codepen scratchpads or Instagram posts, without having to worry about the details of each individual provider.

It’s a relatively thin wrapper around [[zJwc8NbVXrAL3qWuD1TShHp:::OEmbed]] which adds some security and consistency guarantees. In particular, it requires that the responses consist simply of an iframe. Providers are also manually vetted, so clients of Embed.ly are assured that pasted URLs will generally behave reasonably.

Providers can apply [here](https://embed.ly/providers/new). Their requirements:

*   The embed needs to be novel, in that it provides some functionality to the end user. i.e play a video, scroll through a Behance portfolio or view a slideshow.
*   Your URLs and pages must be crawlable server side.
*   The embed must be responsive and, at minimum, work between 280 and 800 pixels.
*   The embed must work over HTTPS.
*   If the embed is a video or audio embed, it must support  [Player.js](http://playerjs.io/)  and pass all  [tests](http://playerjs.io/test.html) .
*   Your site needs to support oEmbed as way for Embedly to reliable match a URL to a piece of content. Please test with our  [oEmbed validator](https://embed.ly/providers/validate/oembed)  before submitting, this will ensure you pass the basic requirement tests.
*   If your embed is an IFrame, you must accept a “referrer” parameter as part of the source. This allows Embedly to pass along the actual page your embed is on.
*   We do not accept script tag embeds. These embeds do not work via client side API requests and most of our customers will not accept them. Please use an iframe embed instead.
*   If your embed is not responsive by height or have a predictable height, you may optionally implement  [height control](http://docs.embed.ly/v1.0/docs/provider-height-resizing) . Note: this will only work on sites that use Embedly javascript integration.

They also have a validator [here](https://embed.ly/providers/validate/oembed).




