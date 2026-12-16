---
title: "Test 2"
slug: "zVEqoA8nABbPUDSMnHE8Eqq"
source_url: "https://notes.andymatuschak.org/zVEqoA8nABbPUDSMnHE8Eqq"
fetched_at: "2026-12-16T10:58:57Z"
---

# Test 2

# Test 2

[↗](urn:*%20-:Key%20insight%20here%20was%3A%20rather%20than%20trying%20to%20augment%20RC%20directly%2C%20solve%20the%20problems%20which%20arise%20in%20practice%20alongside%20comprehension%20gaps.:-:Test%201.md:289:426:no-portal:t)  e fdf [↗](urn:*%20-:In%20brief%3A%20give%20readers%20a%20magic%20highlighter%20that%20marks%20material%20for%20later%20practice%20%2F%20review:-%3B%20support%20%5B%5BReading%20compr:Test%201.md:78:168:no-portal:t) foo bar ba

Yeah. I think this works pretty well. Here's an inline quote: [↗](urn:*%20-:In%20brief%3A%20give%20readers%20a%20magic%20highlighter%20that%20marks%20material%20for%20later%20practice%20%2F%20review:-%3B%20support%20%5B%5BReading%20compr:Test%201.md:78:168:no-portal:t). Notice that it doesn't muck up the typographic rhythm too much. And here's another: [↗](urn:*%20-:Key%20insight%20here%20was%3A%20rather%20than%20trying%20to%20augment%20RC%20directly%2C%20solve%20the%20problems%20which%20arise%20in%20practice%20alongside%20comprehension%20gaps.:-:Test%201.md:289:426:no-portal:t)

[[Test 1#^bc181c]]

[[Test 1]]

## foo

f

### foo

f

#### foo

Perhaps when one appears on its own on a line, it should be rendered as a block style—the inline style looks inelegant here:

[↗](urn:*%20-:Key%20insight%20here%20was%3A%20rather%20than%20trying%20to%20augment%20RC%20directly%2C%20solve%20the%20problems%20which%20arise%20in%20practice%20alongside%20comprehension%20gaps.:-:Test%201.md:289:426:no-portal:t)

Or maybe it would make more sense to apply that special block-level styling when a reference is on its own inside a Markdown blockquote block:

> [↗](urn:*%20-:Key%20insight%20here%20was%3A%20rather%20than%20trying%20to%20augment%20RC%20directly%2C%20solve%20the%20problems%20which%20arise%20in%20practice%20alongside%20comprehension%20gaps.:-:Test%201.md:289:426:no-portal:t)

*   [ ] 

Some thoughts:

*   Of course, now that the reference *feels* like a portal, I expect it to *behave* like a portal—that is, updating appropriately when I edit the content in the other file.
*   I like that you can't edit the content in the portal. There should probably be a command to *convert* the portal's contents into plain text for editing. (Can we add items to the contextual menu of a widget? Maybe [this](https://docs.obsidian.md/Reference/TypeScript+API/View/onPaneMenu)?)
*   Issues:
    *   Right now, if you click a portal's contents, your cursor disappears. This is annoying—you have to click somewhere else in the document to get it back and use the keyboard again. I'd suggest matching behavior of images: if you click a portal, the reference node is selected (and so you can press backspace to delete it, or arrow from there). Or maybe the whole portal-plus-reference-node construct is selected.
    *   Using the default theme with no custom CSS and all other plugins disabled, backlinks and portals are displaying lower than they actually should. In this screenshot, note that the middle backlink in the left pane is associated with the line highlighted in white. ![Pasted image 20240104073622.png](Pasted%20image%2020240104073622.png)
    *   Separately, the top backlink in that pane appeared before I added any references to my vault. Nothing happens when I hover or click it—it appears to be a ghost.
    *   Technical issue: the data flow for this toggle is cyclical, which caused a bug in my experiments. `toDOM` sets the `display` based on the `toggle` flag, but it also creates a mutation observer which changes the `toggle` flag when the `display` state changes. But changing the `toggle` flag causes `toDOM` to execute again, w
*   Smaller, less important issues: ^6e066e

[[Test 11#^1aa6ee]]

[[#^6e066e]]

`<a href="#foo">`


