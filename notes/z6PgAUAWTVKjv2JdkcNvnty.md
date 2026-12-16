---
title: "Git"
slug: "z6PgAUAWTVKjv2JdkcNvnty"
source_url: "https://notes.andymatuschak.org/z6PgAUAWTVKjv2JdkcNvnty"
fetched_at: "2026-12-16T10:46:52Z"
---

# Git

Git’s design inspired [[zDRdgSZguFsSj49gtbf1dJg:::Orbit]]’s data structures. Some notes on how Git thinks about data.

When you initialize a bare repo, the `.git` directory contains a few key paths for the core data types:

*   HEAD (a plaintext file defining what HEAD is pointed at)
*   objects (see below)
*   refs (i.e. named pointers to commit objects)

## Objects

All the core data records in Git are stored as “objects” in `.git/objects`. Objects are serialized in files on disk, one per object in the simplest case. So:

    $ echo ‘test content’ | git hash-object -w —stdin
    d670460b4b4aece5915caf5c68d12f560a9fe3e4
    $ find .git/objects -type f
    .git/objects/d6/70460b4b4aece5915caf5c68d12f560a9fe3e4

Types of objects:

*   blob (e.g. file contents)
*   tree (plaintext; one per line: `perms object-type hash filename`)
*   commit (plaintext; specifies root tree hash, parent commits, author and timestamp info, comment)
*   tags (like a commit, but can point to any object hash, doesn’t have a parent)

They’re not stored in plain-text; they’re zlib’d representations of `header + content` where `header = "type byteSize\0"`. The hash value is computed over the combined header-plus-content data.

## Refs

Stored in `.git/refs`. On-disk, refs are plaintext files whose contents are the hash of either a commit object or a tag object and whose filenames specify the ref name.

Subtree:

*   `.git/refs/tags`
*   `.git/refs/heads`: HEADs of local branches
*   `.git/refs/remotes` (refs here are last pushed hashes)

Additional branch configuration (like its upstream) are specified in `.git/config`.

## References

[Git - Git References](https://git-scm.com/book/en/v2/Git-Internals-Git-References)




