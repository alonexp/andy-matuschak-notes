---
title: "Argdown"
slug: "zDFYqgNK4VArEm2sXBPitGR"
source_url: "https://notes.andymatuschak.org/zDFYqgNK4VArEm2sXBPitGR"
fetched_at: "2026-12-16T10:50:33Z"
---

# Argdown

Markdown syntax which can produce [[zBLuc3gMaM6VqcxRkqrjoUw:::Argument maps]].

e.g. for input ([snippet](https://github.com/christianvoigt/argdown/blob/master/examples/state-censorship.argdown)):

    /*
    Arguments of the debate
    */

    <Argument from Freedom of Speech>: Censorship is wrong in 
    principle. In a free and civilized society, everyone must 
    be free to express herself. #con {source: "C1a"}

    (1) [Absolute Freedom of Speech]
    (2) Censorship violates freedom of speech.
    (3) Whatever violates an absolute right, is itself wrong in 
    principle.
    --
    Specification, Modus ponens {uses: [1,2,3]}
    --
    (4) Censorship is wrong in principle.
        -> [Censorship]


    <No-Harm trumps Freedom-of-Speech>: Freedom of speech 
    ceases to be a right when it causes harm to others. 
    Therefore freedom of speech is never an absolute right but 
    an aspiration. #pro {source: "P1a"}

    (1) Sometimes, free speech causes serious harms to others.
    (2) Whatever causes serious harms to others is not 
    permissible.
    (3) If freedom of speech is sometimes not permissible, then 
    freedom of speech is not an absolute right.
    ----
    (4) Freedom of speech is not an absolute right.
        -> [Absolute Freedom of Speech]

… renders …

![](BearImages/6335B2C7-A386-4A45-B500-D6246FA2D732/FBF6C9D5-E2FE-4800-BB64-ED82F51FB7FB.png)

Part of what I find interesting about it is that it permits a non-linear format of writing through references.




