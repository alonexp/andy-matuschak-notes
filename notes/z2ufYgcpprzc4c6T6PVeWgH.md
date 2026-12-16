---
title: "2020-08-20 Patreon update - “Skip”: exponential-backoff deferral mechanisms and fuzzy inboxes"
slug: "z2ufYgcpprzc4c6T6PVeWgH"
source_url: "https://notes.andymatuschak.org/z2ufYgcpprzc4c6T6PVeWgH"
fetched_at: "2026-12-16T10:45:19Z"
---

# 2020-08-20 Patreon update - “Skip”: exponential-backoff deferral mechanisms and fuzzy inboxes

If you search Google Scholar for research on spaced repetition systems, you’ll find a sea of papers focused on optimization. They’re tuning algorithms for less forgetting, more stabilization, better scheduling. To be clear, these are worthy aspirations. If we can improve response accuracy even just a couple percentage points, the exponential schedule magnifies our gain, substantially increasing the capacity of our system. But this extreme focus on efficiency misses the highest-order bit: almost no one actually uses these systems, so their practical efficiency rounds to something near zero. [As Gwern framed this problem](https://www.gwern.net/Spaced-repetition#if-youre-so-good-why-arent-you-rich): “If you’re so good, why aren’t you rich?”

Happily, memory systems are already extremely efficient. Having experimented with these systems for a few years, I’ve come to believe that the critical important thing to optimize is *emotional connection to the review session and its contents*, and conversely, to ruthlessly minimize elements which provoke a sigh. It’s a continuous process. These systems, left to their natural inclinations, naturally decay to produce dutiful sessions which feel disconnected from anything that matters to you.

Some techniques can help up front: don’t “stockpile” material for some future day; avoid writing prompts in response to a feeling of “should”; write about connections, consequences, implications—not just about facts; avoid tangential “orphan questions”; etc. But this isn’t enough. Review sessions need ongoing grooming to stay interesting. If you don’t add anything new for a while, your sessions will feel stale. If you often forget an answer, you must refactor the question or risk future eye-rolls.

For me, the most important type of maintenance concerns my shifting interests. I might stumble on a fascinating paper and write a few dozen prompts to help me internalize the details. Now fast forward six months. In the happy case, I’m thrilled when these questions recur because they reconnect me to the ideas of this fascinating paper, which now appear richer through the lens of my intervening experiences. Much of the time, I simply feel grateful to still remember the details. But sometimes, I no longer find the paper very interesting; the questions just feel like a chore.

If these review sessions are to be a long-term habit, it’s important not to spend time with prompts about things that don’t matter to you. Without culling, sessions stop feeling valuable and start feeling like a chore. Long before sessions feel like a chore, unimportant questions will dull your focus on their neighbors.

The problem is that culling is hard. It’s not functionally hard: the app has a simple delete button. It’s emotionally hard. Much of the value of computerized memory systems is that they save you from having to make endless tiny decisions about what to do and when. I see memory systems as an example of a more general class of “[programmable attention](https://notes.andymatuschak.org/z2gqazXUkf9qyFjMQg4W3dw6yegnAJszvDywN)” systems. Making a decision to delete a prompt is a relatively weighty decision. It might be nominally undoable (e.g. from a trash bin) but in practical terms, you know that you're unlikely to restore a deleted question. The irreversibility of the decision feels misaligned with the slight emotional aversion the prompt produced. So most people (myself included) will tend not to delete as much material as they should, which means their sessions will be less emotionally connected than they should be.

I believe this problem arises not just in memory systems but in email inboxes, reading lists, overflowing browser tabs, to-do lists, and so on. I’ve been exploring a mechanic for a fuzzier, less-destructive alternative to “delete” operations.

Imagine that this is what you see when you’re reviewing a prompt:
![](BearImages/0F7391D6-52A1-4962-B5FA-9359588AEE82/BF9CD681-319B-420D-97F0-46430B9F1771.png)

Note the button in the bottom-left: “Skip.” We could also call it “Not now,” “Later,” “Defer,” or simply: “Nah.” When we press it, we simply move on to the next prompt. The current prompt will reappear in, say, a few weeks. Maybe then we’ll be more interested; if we decide to answer at that point, the review schedule will continue as normal. But if we hit “Skip” again, we’ll defer the prompt for a few months. At which point if we skip it again, we’ll defer it for a year or more. So after a few consecutive “skip” operations, we’ve effectively “archived” this prompt, but we never had to make the destructive, non-contiguous decision to remove it. Instead, we just respond to our emotional reaction in each moment. If a prompt elicits “nah,” this mechanism gives that emotion a safe outlet. It’s “fuzzy delete.”

I believe this mechanism can be usefully applied to anything shaped like an inbox. I’ve experimented with it for reading and writing lists, and I’d like to expand that. [Here’s](https://notes.andymatuschak.org/z7yRMBXGc81KkUwLxefodzfnnfKXx63vXzP88) a springboard to more general working notes on the “fuzzy inbox” topic.

This kind of mechanism is important not just in review sessions but in the reading experience of the mnemonic medium. [Quantum Country](https://quantum.country) assumes a goal of completionism: readers are expected to answer every prompt in the essay. That’s certainly appropriate for some texts, but in more casual texts, readers may have a wider range of prior knowledge and interests. The completionism requirement also pushes authors around: it restrains them from writing prompts which many readers would likely find interesting, but which feel inappropriate to make mandatory.

But if we handled that by asking readers to pick and choose which questions they’d “bring into their Orbit,” we’d create much the same emotional friction as with deletion. It’s too weighty a decision, too early. Many people would feel hesitant to drop questions they don’t really care about. In many cases, since they’re still reading about the topic, they may not even know what’s important yet! So this same fuzzy mechanism seems useful in the context of the initial reading experience.
![](BearImages/0F7391D6-52A1-4962-B5FA-9359588AEE82/473A8033-F8D9-46BE-92F3-7E6940A738DE.png)

One challenge for this mechanism is that the feeling of aversion which accompanies material you don’t care about is somewhat similar to the feeling of aversion which accompanies challenging material. We don’t want to encourage people to skip questions for the latter reason: [desirable difficulties](https://notes.andymatuschak.org/z49u8mtc9wZoY7siV7nz4V3PG2oMkNBn7AgUk) are important to learning! I’m not sure how to address this conflict within the interface: at the moment, the point (like many others) will have to be communicated through culture and the halo of “canonical literature” around the tool. This challenge is more fundamental than it may seem. Memory systems achieve their remarkable efficiency by scheduling prompts for when they should feel hard to answer. This is probably a major barrier to adoption: review sessions focus on the material you have the most trouble remembering, which both makes them somewhat unpleasant and also makes it appear that the system’s not working!

Another, more parochial challenge, is that I’m not sure how to convey the state of a skipped question in the interface. If an article has 100 questions and you skip half of them, do we talk about your memory of the article in terms of the remaining half? Graphically, the rays of the starburst depict interval period. If I skip a prompt the first time I see it, does its ray jump to 1 month? This seems to convey a false sense of “progress”… but maybe it’s not false, since you don’t really intend to review that prompt. On the other hand, if we leave the ray at the minimum length, it’ll feel unpleasantly “left behind” as you review the rest of the article.

---

I think I was thirteen when I first read this quote [on WikiWikiWeb](https://wiki.c2.com/?NinetyTenRule):

> The first ninety percent of the task takes ninety percent of the time, and the last ten percent takes the other ninety percent.

Why do I ever share estimates of project timelines? You’d think I’d have learned by now.

Anyway.

I’m deep in the second ninety percent of Orbit’s initial release. It’s a grab bag. I have replaced one binary serialization protocol for a different binary serialization protocol. I have patched a platform text renderer whose hinting was broken. I have gone cross-eyed staring at endless iterations of approaches to styles for embedded prompts.

![](BearImages/0F7391D6-52A1-4962-B5FA-9359588AEE82/6A4C7292-03C5-4491-B3EB-22A415E532B5.png)

We’re in the home stretch. Zeno keeps stretching the home stretch. More soon.

I’m giving a talk about Quantum Country at a small private conference this week. The occasion has pushed me to return to analysis of Quantum Country readers. One interesting finding to report: in [How can we develop transformative tools for thought](https://numinous.productions/ttft), Michael and I [showed](https://numinous.productions/ttft/#early-impact) this pleasingly-exponential graph, which shows that readers reach around 54 days of demonstrated retention after six repetitions.
![](BearImages/0F7391D6-52A1-4962-B5FA-9359588AEE82/dem_retention.png)

In the second half of 2019, we made a number of improvements to the platform, which have cumulatively resulted in compressing this curve by more than two repetitions. That is, readers now achieve a noticeably higher degree of demonstrated retention after four repetitions than readers did last year after six. Putting aside for the moment my hesitations about focusing on efficiency, there really does appear to be quite a lot of low-hanging fruit here.




