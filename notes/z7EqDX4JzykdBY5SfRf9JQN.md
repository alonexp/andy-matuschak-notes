---
title: "2024-01-07 notes on synthesis with tool"
slug: "z7EqDX4JzykdBY5SfRf9JQN"
source_url: "https://notes.andymatuschak.org/z7EqDX4JzykdBY5SfRf9JQN"
fetched_at: "2026-12-16T10:47:13Z"
---

# 2024-01-07 notes on synthesis with tool

[[Matt Siu]]

*   The backlink icons are very often appearing in the wrong vertical position.
    *   Sometimes they spontaneously disappear, then reappear in a different (also wrong) position.
*   Toggling portals sometimes creates syntax errors—extra parentheses inserted, etc. In one situation, it actually created data loss, deleting content between the line I had selected and a later line which had another reference. Unfortunately, the reproduction conditions don't seem consistent. When I copy and paste the same text into a new note, I don't get the same failure. The data flow here needs to be more robust.
*   The hover effects have hardcoded color values, so they don't work when a theme is in "light mode"; they should use semantic colors. Ditto the backlink portals and the view navigation semimode styling.
    *   But really, they need a style pass in general.
*   The hover navigation semimode also seems to have some state management issues—sometimes I'd end up with an extra tab open, po
*   Broadly, I find myself doing *so much mousing*—"put *this* *there*". Between that and the hover semimode, I find myself constantly a bit disoriented. This is partially Obsidian's fault: the cursor is too narrow at 1px (macOS default is 3px), and when the editor is split, it's too hard to tell which pane has focus. The latter can be fixed with a custom theme, but [the former cannot](https://forum.obsidian.md/t/caret-cursor-thickness/48969)—bluh.
*   Really finding myself wanting an "add comment" workflow.
*   We've been talking about the option for portal / no portal as a variant of the copy command. But I'm sort of finding myself wanting to indicate what should happen on *paste*. That is, sometimes I find myself writing a bit of context in the "destination document" and then pasting, and then immediately toggling to hide. I sort of want to maybe hold down option while pasting and have it hidden by default? Not terribly important.
*   We're leaning on the power of general text editors for arranging, juxtaposing, etc. But I have to say, Obsidian's not all that great at moving stuff around! The Outliner plugin helps, and I think it's fine to think of this as a separate problem, but it's surprising.


