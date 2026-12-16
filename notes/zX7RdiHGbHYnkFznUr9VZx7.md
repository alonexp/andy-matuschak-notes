---
title: "Missed answers in Execute Program’s reviews don’t penalize the student unless they “give up”"
slug: "zX7RdiHGbHYnkFznUr9VZx7"
source_url: "https://notes.andymatuschak.org/zX7RdiHGbHYnkFznUr9VZx7"
fetched_at: "2026-12-16T10:59:54Z"
---

# Missed answers in Execute Program’s reviews don’t penalize the student unless they “give up”

[[zSsjk5UvNPGrYp8B6DEFCMS:::Execute Program]]’s [[z2D1qPwddPktBjpNuwYFVva:::Spaced repetition memory system]] prompts are machine-graded, so if readers make semantically-unimportant typos in their responses, the system marks the prompt wrong. These false negatives can be quite annoying, particularly since [[zHLWyC5LVXZLWE9RmoC1gua:::Execute Program’s lessons don’t unlock until you’ve successfully reviewed their prerequisites]]. In the SQL course, the false negative rate is high enough that in early 2020, the system was changed so that incorrect responses no longer “count” as failing, so long as the student eventually produces a correct answer. Readers can try as many times as they want, and the next review’s interval will still increase according to the SRS curve. Subsequent lessons unlock irrespective of user performance.

If a user can’t produce an answer, even after several tries, they can finally “give up” to see the correct answer. If they give up in this way, then the question’s interval decreases as usually occurs for forgotten answers in SRS.

See [[zQp7to6CDgQzSFqM7k3yPn7:::Self-graded spaced repetition memory systems avoid false negatives]] and [[zScaVuH9r2pwo24iD3f39bU:::Self-grading vs. machine-grading in spaced repetition memory systems]].

---

## References

*   Conversation with Gary Bernhardt, 2020-03-24
*   Email with Gary Bernhardt, 2020-04-07. [Re: Progress mechanics for spaced memory systems](message:%3Ca5fe1db4-8302-4ee6-8fa7-a008346d2007@www.fastmail.com%3E)




