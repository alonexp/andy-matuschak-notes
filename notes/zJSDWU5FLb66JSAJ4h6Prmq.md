---
title: "Codex Bear Theme Fixture"
slug: "zJSDWU5FLb66JSAJ4h6Prmq"
source_url: "https://notes.andymatuschak.org/zJSDWU5FLb66JSAJ4h6Prmq"
fetched_at: "2026-12-16T10:53:20Z"
---

# Codex Bear Theme Fixture

This paragraph tests the base rhythm, text color, and inline styles: **bold text**, *italic text*, ***bold italic text***, ==highlighted text==, ~~struck text~~, `inline code`, [a link](https://bear.app), and the tags #codex/bear-theme #visual-test.

## Heading Two

Body copy after a second-level heading should sit at Bear's normal text size and line height. A second sentence makes the paragraph wrap so spacing and measure are easier to compare.

### Heading Three

#### Heading Four

##### Heading Five

###### Heading Six

---

> A block quote should have muted marker styling, Bear-like indentation, and body text that keeps the same rhythm as normal prose.
>
> A second quoted paragraph checks vertical spacing inside nested blocks.

*   First unordered item with inline **strong** text

*   Second unordered item with a nested list:
    *   Nested unordered item
    *   Another nested unordered item with `code`

*   Third unordered item

*   First ordered item

*   Second ordered item
    1.  Nested ordered item
    2.  Another nested ordered item

*   Third ordered item

*   [ ] Unfinished task

*   [x] Finished task

*   [ ] Task with a [link](https://obsidian.md) and #tag

> [!NOTE]
> A note callout checks Bear's calm blue block treatment.

> [!TIP]
> Tip callout body with a short second line.

> [!WARNING]
> Warning callout with enough content to wrap onto another line for spacing.

| Type   |  Bear token | Expected treatment |
| ------ | ----------: | ------------------ |
| Text   |     primary | Normal foreground  |
| Marker |    tertiary | Subtle punctuation |
| Accent | red or blue | Links and bullets  |

```swift
struct ThemeProbe {
    let title = "Bear Graphite"
    func render(_ enabled: Bool) -> String {
        return enabled ? title : "Off"
    }
}
```

Inline HTML-style content should not break spacing: <kbd>Command</kbd> + <kbd>K</kbd>.

Here is a footnote reference.[^one]

[^one]&#x3A; Footnote body text for measuring secondary block spacing.


