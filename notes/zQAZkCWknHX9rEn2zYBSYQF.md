---
title: "Multi-line plaintext SRS prompt format"
slug: "zQAZkCWknHX9rEn2zYBSYQF"
source_url: "https://notes.andymatuschak.org/zQAZkCWknHX9rEn2zYBSYQF"
fetched_at: "2026-12-16T10:56:20Z"
---

# Multi-line plaintext SRS prompt format

Right now, in my implementation of [[Integrating my note system into a spaced repetition system]], each question/answer must be a single line. I’d like to identify a workable syntax for multiline Q/As in Markdown.

Some desiderata:

1.  should be easy to type by hand
2.  should be easy to “upgrade” a “shorthand” one-line Q/A into a multiline prompt
3.  should support both cloze and Q/A
4.  shouldn’t look too ugly in Bear
    *   this can maybe flex, I suppose, if I imagine that viewing/editing will happen in Obsidian, where a plugin can prettify weird syntax

## Using directives

There is a Markdown standard of sorts for [generic directives](https://talk.commonmark.org/t/generic-directives-plugins-syntax/444). It’s not *actually* part of any standard, but various systems implement it, including Remark. It would look like:

    :::sr
    (arbitrary internal structure here)
    :::

Now, it’s not clear what arbitrary internal structure is desirable. One straightforward approach would be something like:

    :::sr
    This is the question.

    This is still the question.
    ---
    And now this is the answer.

i.e. a horizontal rule would separate the Q and A.

1.  easy to type by hand: sorta
2.  easy to “upgrade” a “shorthand”: not at all
3.  supports both cloze and QA: yeah
4.  not too ugly in Bear: eh. tolerable, I guess, but not good.

## Q./A. solo lines

I think I’m more partial to something like:

    Q.
    This is a multi-block question.

    1. A thing
    2. Another thing.
    A. And now this is the answer.

i.e. the Q. is terminated by the A.

Also, the A. can be multi-block, terminated by the next Q, heading, or section break.

    Q. What is the thing?
    A.
    Three parts:
    1. A first
    2. A second.
    3. A third.

    ---

    This is some other text, not part of the answer.

## Bullet-based solution?

Hm, but it’s tough to make list items with multiple paragraphs in Bear. Not ideal.

*   A question.

    Another paragraph as part of the question.
*   An answer.




