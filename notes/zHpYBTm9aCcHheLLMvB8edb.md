---
title: "ProseMirror"
slug: "zHpYBTm9aCcHheLLMvB8edb"
source_url: "https://notes.andymatuschak.org/zHpYBTm9aCcHheLLMvB8edb"
fetched_at: "2026-12-16T10:52:56Z"
---

# ProseMirror

<https://prosemirror.net/docs/guide/>

*   It has a very interesting “partially controlled” model: for selection changes, cursor manipulations, and single-character inputs, it generally lets the browser act, then generates a corresponding transaction by observing the DOM change. But for other operations (e.g. the return key), it does the normal React thing: swallow the event, generate a transaction, let the owner update the state and re-render.
    *   This lets it leave many complexities to the browser, e.g. “Similarly, the DOM selection is only updated when it is actually out of sync with the selection in the state, to avoid disrupting the various pieces of ‘hidden’ state that browsers keep along with the selection (such as that feature where when you arrow down or up past a short line, your horizontal position goes back to where it was when you enter the next long line).”
*   I’m really struck by how complex a good structured editor is.
    *   For instance, ProseMirror needs to supply a plugin for “[gapcursor”](https://prosemirror.net/docs/ref/#gapcursor) which allows a user to position their cursor *after* something like a table if it's positioned at the end of a document.
    *   Many examples like this…￼

## Questions

*   How to model placeholder text?
*   What exactly is the difference between widget decorations and “node views”?
    *   Tentative: Node views allow you to fully control how specific node types are rendered, while widget decorations give plugins a way to add DOM adjunct elements to existing node renderings.

## Resources

*   A fascinating and very nice inline math editor/renderer: [twilight-bush-1ot37 - CodeSandbox](https://codesandbox.io/s/twilight-bush-1ot37?file=/src/index.ts)
    *   associated discussion: [Replicating Typora’s Inline/Display Math Editing - #5 by benrbray - discuss.ProseMirror](https://discuss.prosemirror.net/t/replicating-typoras-inline-display-math-editing/2906/5)
*   A Notion-like block selection plugin: [prosemirror-examples/BlockSelectionPlugin.tsx at b961b7545c527655eb67717a181860beefd4dcf8 · ccorcos/prosemirror-examples · GitHub]\(<https://github.com/ccorcos/prosemirror-examples/blob/b961b7545c527655eb67717a181860beefd4dcf8/src/components/BlockSelectionPlugin.tsx>




