---
title: "Pardos et al. - 2023 - OATutor"
slug: "z6baPVwxrEvANeZytRiLTXE"
source_url: "https://notes.andymatuschak.org/z6baPVwxrEvANeZytRiLTXE"
fetched_at: "2026-12-16T10:46:56Z"
---

# Pardos et al. - 2023 - OATutor

```yaml
referenceArchiveUUID: "95e2176a-a7da-4cdd-bdd0-3746d7a1eff2"
fullTitle: "OATutor: An Open-source Adaptive Tutoring System and Curated Content Library for Learning Sciences Research"
authors: ["Zachary A. Pardos","Matthew Tang","Ioannis Anastasopoulos","Shreya K. Sheel","Ethan Zhang"]
```

Documents the first open-source implementation of a general-purpose [[zBy91z6f7RW6wn8iagJyCqG:::Intelligent tutoring system]]. As part of the project, they created a framework for adapting several [[zC67NCLihjvFdmX773Q95DV:::OpenStax]] textbooks to the platform, and deployed it [here](https://cahlr.github.io/OATutor/#/).

It’s remarkable to me that in the nearly forty years of ITS history, there has been no open-source ITS. In fact, I stumbled on this paper today when I realized that I’ve been reading about ITS for years but have never actually *used* a real one myself. 

I find [[zRNMBFaUqDQCAnX9LKYzm85:::ACT-R]] incredibly tantalizing, intellectually. And I admire how [[zFNsXgqNKRmNCM1J9FBeGFP:::John Anderson]]’s [[zQVrSw6FWAKUCee81YaaZjY:::Cognitive Tutor]]s take cognitive architecture seriously in a way that more simplistic KA-style exercises don’t. I’m very interested in JRA’s anecdotes about the tutors being so beloved that the cause disciplinary problems. But I *hate* using this ITS, in much the way I’d imagined I might given my read of the prior papers.

I think it’s a good exercise to dig into why this is. There’s *something* about ITS that attracts me, even as most of it repels me. Maybe if I figure out what that is, I can generate some interesting ideas for my own work.

*   The multiple choice format reduces some problems to near-triviality. This does not really encourage much careful thought:
    *   ![](BearImages/2D518EB9-3B95-4968-8B4A-E2512E3564C9/image.png)
*   The questions are unmotivated and obnoxious. The worst kind of joyless worksheet math. Why am I doing this? I can guess, but I feel a vaguely noxious indifference from the author of this problem:
    *   ![](BearImages/2D518EB9-3B95-4968-8B4A-E2512E3564C9/image%202.png)
*   Though the system supports multi-step problems, all the questions I’ve tried, like the examples above, are single-step, which loses much of the meaningful diagnostic and intervention advantage of JRA’s ITS.
*   There’s no complex modeling of production rules or knowledge compilation happening here, like in a [[zQVrSw6FWAKUCee81YaaZjY:::Cognitive Tutor]]. Instead, problems are assigned a coarse skill like `classifying_a_real_number`. This is just the basic Khan Academy knowledge architecture. 
*   Cognitive Tutors have a library of exemplary errors and explanatory messages associated with each. This system just starts presenting hints in response to a wrong answer (where the hint is not specific to the selected wrong answer).
*   The interaction of inputting answers via multiple choice or a text box makes me feel like I’m at the DMV. Or Kumon, I suppose. I’m squeezing all the rich activity going on in my head into a 1-bit “right or wrong” answer. Ugh ugh ugh.
*   From the paper’s contribution descriptions, it seems that most of the material work here was done by undergrad researchers; I suppose that explains a lot of what I see here, but I wish Zachary had taken a stronger hand.
*   If you think of this as an OSS, serverless, DIY-friendly Khan Academy, rather than a [[zQVrSw6FWAKUCee81YaaZjY:::Cognitive Tutor]]-style ITS, it’s a very nice contribution!

Because this system is so much more simplistic than JRA’s designs, it’s hard for me to map my experience here onto that, unfortunately. Amazing how hard it is to actually try a [[zQVrSw6FWAKUCee81YaaZjY:::Cognitive Tutor]]-style ITS.




