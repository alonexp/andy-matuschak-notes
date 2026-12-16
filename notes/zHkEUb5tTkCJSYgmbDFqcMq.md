---
title: "SRS retry mechanism"
slug: "zHkEUb5tTkCJSYgmbDFqcMq"
source_url: "https://notes.andymatuschak.org/zHkEUb5tTkCJSYgmbDFqcMq"
fetched_at: "2026-12-16T10:52:52Z"
---

# SRS retry mechanism

“Retry” mechanisms of various kinds are commonly found in a [[z2D1qPwddPktBjpNuwYFVva:::Spaced repetition memory system]]. Usually the way these work is that if you fail to answer a question, it will be presented again a few minutes later, or at the end of the session. In other words, the item is temporarily assigned a short interval, and after it’s successfully remembered, it gets a new “post-lapse” interval, typically longer.

## In the mnemonic medium

As of late 2019, [[zNVVrcxnkjk7pCabiBvaic1:::Quantum Country]] implements the following behavior; [[zDRdgSZguFsSj49gtbf1dJg:::Orbit]] has always implemented this behavior. If you forget the answer to a question while reading an essay, the question will re-appear in the next review area in the essay (unless it’s the last review area, in which case it’ll reappear once you’ve answered all the questions in the current review area). If you forget the answer to a question while in a review session, it’ll reappear at the end of the review session.

Findings so far: [[Retry intervention produces substantial increases in early accuracy on Quantum Country]].

This feature was roughly inspired by Anki’s “learning” queue. If I forget the answer to a prompt, then end my session early (i.e. before reviewing that prompt again), I feel that my memory of it is much less reliable. There is probably empirical data in the retrieval practice literature about this. I’ve not gone looking for it, and I haven’t yet stumbled upon it in my background reading.

Interestingly, the [[z4KScVkQCD2XmVwvSDUbZtn:::Spacing effect]] suggests that such rapid retry is unlikely to work as well as e.g. simply re-presenting the prompt in the next review session. But my instinct (and increasingly, our evidence) suggests that the retry intervention really does help. I haven’t yet read any literature on the spacing effect which separates out performance based on initial response success (though again, I imagine that such studies do exist).

More notes on this mechanism in the [[zKPv6qkSErdRGqyryvgS2wS:::Mnemonic medium]]:

*   [[zErv2pkPFBG8aVQMgBoJvMd:::Retry outcomes may give extra retrievability signal]]

A related analysis in my [[zDRdgSZguFsSj49gtbf1dJg:::Orbit]] data: [[zVdX3T4ZCsgeHa3nsd5sKZD:::Forgotten spaced repetition prompts should probably be reviewed the next day]] (even with a retry repetition, the subsequent repetition wants to be soon). A similar analysis in Quantum Country: [[Quantum Country users who forget in-essay exhibit sharp forgetting curves]]




