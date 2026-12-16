---
title: "Ye et al. - 2022 - Stochastic Shortest Path Algorithm for Optimizing Spaced Repetition Scheduling"
slug: "zGrLCQ873eCpFvTsZoMRCbE"
source_url: "https://notes.andymatuschak.org/zGrLCQ873eCpFvTsZoMRCbE"
fetched_at: "2026-12-16T10:52:25Z"
---

# Ye et al. - 2022 - Stochastic Shortest Path Algorithm for Optimizing Spaced Repetition Scheduling

```yaml
referenceArchiveUUID: "0a171fa2-8516-4dd5-ac3b-df0315ff0973"
fullTitle: "A Stochastic Shortest Path Algorithm for Optimizing Spaced Repetition Scheduling"
authors: ["Junyao Ye","Jingyong Su","Yilong Cao"]
```

On [[zYK41LaWjuWkRmv3ZGnNmoF:::Optimizing spaced repetition system schedules]]. From Jarrett Ye, a patron.

For me, the interesting central idea in this paper is that they use *half-life* as a key representation of the state of a [[z2D1qPwddPktBjpNuwYFVva:::Spaced repetition memory system]] prompt. The trouble, of course, is that you can’t directly measure a prompt’s half-life. You get one binary observation, and you don’t get to repeat it, since the practice event changes the future half-life. The sequence of half-lives for an item are correlated, of course, but—still, tricky.

Their approach is to stratify the items into “difficulty groups” based on their initial recall rate taken across the population of users. Then they can fit half-life parameters for subsequent events using pooled groups of users. One can imagine, [[zFkZXm2t1D4FAGGrBUUHNz4:::Item response theory]]-style, adding an extra per-user “ability”/“familiarity” parameter as well.

Then the authors introduce a Markov time-series model for describing transitions of half-life and difficulty given a response. This is implemented as an Anki plugin here: [GitHub - open-spaced-repetition/fsrs4anki: A modern Anki custom scheduling based on free spaced repetition scheduler algorithm](https://github.com/open-spaced-repetition/fsrs4anki)




