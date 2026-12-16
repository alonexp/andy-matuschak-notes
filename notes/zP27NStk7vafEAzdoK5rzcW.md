---
title: "2025-02-XX Patron letter - TODO title update on Ozzie project"
slug: "zP27NStk7vafEAzdoK5rzcW"
source_url: "https://notes.andymatuschak.org/zP27NStk7vafEAzdoK5rzcW"
fetched_at: "2026-12-16T10:55:42Z"
---

# 2025-02-XX Patron letter - TODO title update on Ozzie project

### [[2025-02-25]] braindumping

Here’s a lede that’s at least sort of interesting: why is it so hard for people to learn to write good prompts? It’s a question that the reader can relate to, and which I myself don’t really feel I understand.

It connects nicely to this framing of “imbuing our taste” into the model.

I guess maybe it’s an argument from analogy? Humans don’t know how to externalize this knowledge. We also don’t have an adequately large data set of this kind of data type for the model to infer what’s good / bad. (Though worth noting that we haven’t really tried to e.g. scrape ankiweb.net).

A human can maybe sort of learn from rote example (e.g. it’s good to put dates in parentheses at the end of prompts), but mostly learns by developing a model of what will happen when they review a prompt. They evaluate a prompt by simulating the review session, perceiving what will happen, and reacting.

The LLM really can’t model the experience of review. Even with a description of what it should be doing, it can’t do that. In fact, even with a description of specific traits a prompt should have, and of specific failure modes it should avoid, it can’t reliably avoid all those failure modes.

What bugs me about this approach is that it commits the anthropic fallacy. The reasons why it’s hard for the model to learn don’t necessarily have anything to do with the reasons why it’s hard for us to learn. Maybe some kind of analogical connection is possible… but that’s it, really. So I think this is more a lede than anything.

You want the model to produce good prompts. You can’t just tell it how to produce good prompts: we don’t know how to put it into words. Humans have to go through the feedback loop of reviews, seeing how their prompts hold up, seeing prompts fail, and building a sense of what’s good and what’s bad.

Models don’t necessarily need to learn the way that humans do. But, apparently, fine-tuning the model on a few hundred prompts—with chain-of-thought—isn’t enough! Learning from data alone isn’t doing the trick here. Maybe it would with thousands? I don’t really know the limitations of our fine-tuning work. Hm. 

Anyway: so, somehow, the model has to learn our taste. Policy optimization. A reward model.

### A different tack: what’s actually interesting here?

What if I try Anne Lamott’s approach? Find a 3x3” picture frame that I’d actually enjoy writing about? Then maybe the whole thing is about that? I don’t need to turn this into a huge writing project. It’s OK to write something short this month.

What surprised me? What interested me? What am I excited about?

*   RAG didn’t help. And, in fact, including negative examples *harmed* results.
    *   This one’s pretty good!
*   A fine-tuned gpt4o-mini did better than I expected as a classifier, though not nearly as well as a specially-trained classifier.
*   Targeting and construction are two different tasks.
*   This really doesn’t seem to be a matter of *reasoning* ability.
*   How high up the hierarchy of model strategies is required:
    *   prompt engineering
    *   n-shot
    *   RAG
    *   chain of thought
    *   fine tuning
    *   nope: need PPO, maybe!

### What’s the point of writing this?

At the moment, first and foremost: it’s so that I have something to publish this month. Not great.

Better answers:

*   Understanding Ozzie’s project better, so that I can give him better advice
*   Understanding it better so that I don’t feel like a creative fraud—a typical PI who’s taking credit for a student’s work without really understanding or engaging.
*   So that there’s an artifact representing the work on the project so far, to show to people who may be able to advise us.
    *   Maybe I should even share it publicly.

I think I’m partially struggling with the purpose because my frame of the content right now is “Well, here’s all the stuff we tried that didn’t quite work. Give us points for trying!” And that sounds pretty boring. Maybe modestly interesting for a reader. Certainly boring for me. It’s a report.

Can I find some kernel of something to make this an interesting creative project, rather than a boring duty? 

*   Maybe in the course of describing the various problems I’ll come up with some ideas for Ozzie to try.

### Outline

*   Quick synopsis of Ozzie project
    *   Summarizing some work in progress
*   Generating prompts from highlights
    *   The direct route doesn’t work very well.
    *   But: it’s ambiguous. It works sometimes. Often not.
    *   Maybe… we can get there through prompt engineering? few-shot prompting? RAG-directed few-shot prompting? with chain of thought? fine tuning? It’s hard to tell when one is making progress.
    *   The standard answer here is that you need some good way to evaluate progress.
*   Moving towards evaluability
    *   Train a classifier for “good prompts”
    *   This would (hopefully) have the benefit of helping question construction for other tasks—e.g. variations
    *   Two highly separable components: targeting and construction
        *   This echoes an earlier observation about using LLMs to write prompts.
        *   Construction is mostly universal, targeting is going to be partially statistical, partially personal
    *   MLP, cross-attention, simply asking an LLM “good or bad?”
    *   Chain of thought: reasoning about *why* a question is good or bad
*   Gathering labeled prompts and highlights
    *   This should be useful for all kinds of projects
    *   Generation
    *   n-shot
    *   RAG
        *   null result when using only positive examples, slightly negative result when using examples with both labels!
    *   fine-tuning a classifier
    *   not as good as the custom classifier
    *   including with chain of thought
*   Moving towards policy optimization—like RLHF
    *   Need tens of thousands of comparisons: A &lt; B etc
    *   Made a labeling site
    *   Designed an improved version of it
*   Focused probes:
    *   looking for and correcting issues, e.g. ambiguity
    *   extracting and applying specific moves, e.g. anchoring in context
    *   probing what “kind” of flashcard seems relevant

High-level themes:

*   imbuing our own taste
*   supervising and correcting outputs

Where are we going with this? What’s the high-level story?

*   We tried training a classifier.
*   It didn’t work well, so we tried direct generation with lots of data.
*   That didn’t work well, so now we’re digging into supervisors and more focused probes.
*   The idea of all that stuff is to move towards bootstrapping a much larger data set, which we can then use to train a reward model.

Sounds like we’re pretty stuck. I guess we are? 

Problems:

*   evaluate whether a prompt is good
*   generate a good prompt from a highlight
*   determine whether a user is likely to prefer A or B
*   determine if a prompt has a specific issue
*   determine what a highlight intends to focus on

Should I be writing this chronologically? Or more thematically / categorically? I don’t really have a through-line yet.




