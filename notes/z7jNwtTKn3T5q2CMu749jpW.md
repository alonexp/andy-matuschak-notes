---
title: "Bowman - 2023 - Eight Things to Know about Large Language Models"
slug: "z7jNwtTKn3T5q2CMu749jpW"
source_url: "https://notes.andymatuschak.org/z7jNwtTKn3T5q2CMu749jpW"
fetched_at: "2026-12-16T10:47:30Z"
---

# Bowman - 2023 - Eight Things to Know about Large Language Models

```yaml
referenceArchiveUUID: "984bc0cd-cb4b-4879-8c48-f9ce523e8e7e"
fullTitle: "Eight Things to Know about Large Language Models"
authors: ["Samuel R Bowman"]
```

A nice overview, from a technical perspective, of some empirical properties of [[zBe9vHWwqLoyaeA7eJfLnBA:::Large language models]] which might be relevant to discussions of [[zJTdFxHeAbY5qUNcdtAohrJ:::AI risk]].

The eight things to know:

1.  LLMs predictably get more capable with increasing investment, even without targeted innovation.
2.  Many important LLM behaviors emerge unpredictably as a byproduct of increasing investment.
3.  LLMs often appear to learn and use representations of the outside world.
4.  There are no reliable techniques for steering the behavior of LLMs.
5.  Experts are not yet able to interpret the inner workings of LLMs.
6.  Human performance on a task isn't an upper bound on LLM performance.
7.  LLMs need not express the values of their creators nor the values encoded in web text.
8.  Brief interactions with LLMs are often misleading.

The second is perhaps the most alarming:

Q. Example of an important GPT-3 behavior which became apparent only after its public deployment?
A. chain-of-thought reasoning [☉](orbit://task/iWCZ0b6NQjKw4Osif6-SFg)

Q. Two reasons given for why LLMs can outperform humans on many tasks, despite being trained to imitate human writing?
A. 1) they see more data than any human; 2) RLHF trains them to produce useful responses *without* requiring demonstrations from the human first [☉](orbit://task/BDmCDpxKQpKQKyy4ehorEg)

Q. Samuel Bowman’s argument that “LLM developers inevitably have limited awareness of what capabilities an LLM has when they’re deciding whether to deploy it?”
A. “There is no known evaluation or analysis procedure that can rule out surprises like chain-of-thought reasoning in GPT-3, where users discover a way to elicit some important new behavior that the developers had not been aware of.” [☉](orbit://task/P2LxGIibQDuTPZ2U0zz2Uw)

![](BearImages/3681985F-7081-456B-BF28-060B68B648DB/A54D948F-24E3-420D-B1E5-87CC5A5DA521.png)




