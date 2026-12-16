---
title: "Mozer & Lindsey - 2016 - Predicting and Improving Memory Retention"
slug: "zGXgn3UjMpmMiTtFBxAa8GQ"
source_url: "https://notes.andymatuschak.org/zGXgn3UjMpmMiTtFBxAa8GQ"
fetched_at: "2026-12-16T10:52:15Z"
---

# Mozer & Lindsey - 2016 - Predicting and Improving Memory Retention

```yaml
referenceArchiveUUID: "595e62f1-5355-47f0-b93b-c7de8153e217"
fullTitle: "Predicting and Improving Memory Retention: Psychological Theory Matters in the Big Data Era"
authors: ["Michael C. Mozer","Robert V. Lindsey"]
```

This book chapter is a condensed summary of the major project from Lindsey’s thesis (2014) and an elaboration on the related 2014 paper from Lindsey et al.

It builds on the prior multi-scale context model (Mozer et al, 2009) in two main ways: first, by introducing item-difficulty and student-ability parameters which better capture non-uniform content and student populations; and second, by adding parameters which are used to summarize a student’s study history.

The key innovation here is that the authors constrain general-purpose machine learning models with terms corresponding to psychological models of memory and learning. The insight is that if you’re trying to learn a tensor describing how students behave on item i at time t, the time points aren’t independent: they’re meaningfully related in a way described by the mechanics of memory.

In the first major section, the authors describe how traditional item-response theory can be combined with the established power-law [[z26AXzY1oNUMSENevADMhGV:::Forgetting curve]] function to create a predictive model for forgetting after a single study session using relatively few parameters (one per student, one per item, and a time scaling parameter).

The second major section extends that work by incorporating a term for the study history.

They use this model to construct a scheduler which prioritizes items by how close they are to a forgetting threshold. They find that models which omit study history or the latent parameters don’t do as well.

Q. How does collaborative filtering apply to the problem of predicting student knowledge?
A. Imagine a tensor of students x problems x time; you’re trying to predict the missing cells. [☉](orbit://task/Ku_3zrrNUeSNRU_sQJWTFA)

Q. Key difference in approach, relative to purely data-driven knowledge state models?
A. Incorporates constraints based on psychological models of memory [☉](orbit://task/Fx8TL0xvWuSg-eW9ICLIaQ)

Q. Broadly, what two approaches do they use to incorporate varying skill levels and difficulty into the forgetting curve?
A. Modified decay rate; modified initial memory strength constant [☉](orbit://task/77zpiZxNWO2-v12EBHqv4g)

Q. What are the two parameters of the 1PL model of IRT?
A. $d*i$, the difficulty of the item; and $a*s$, the ability of the student. [☉](orbit://task/B2ZGBOItTACg4BkVkH_BtA)

Q. What is the predicted response of the 1PL model of IRT?
A. $Logistic[a - d]$, i.e. $\\frac{1}{1 + exp(d - a)}$ [☉](orbit://task/EI-oXKRnQTOluqkGGWpVUQ)

Q. What does the DASH model stand for?
A. Difficulty, ability, study history [☉](orbit://task/GmyopZzGXkSUrASygebemw)

Q. Schematically, what’s DASH’s predicted response?
A. $Logistic[a - d + h]$, where $h$ captures the study history. [☉](orbit://task/Bw5ltREkX7Ot3iKrmUDWPw)

## References

Lindsey, R. (2014). *Probabilistic Models of Student Learning and Forgetting*. University of Colorado.

Lindsey, R. V., Shroyer, J. D., Pashler, H., & Mozer, M. C. (2014). Improving Students’ Long-Term Knowledge Retention Through Personalized Review. Psychological Science, 25(3), 639–647. <https://doi.org/10.1177/0956797613504302>

[[zUmDmZLaCb8DsJp8dGrNVM8:::Mozer et al. - 2009 - Predicting the Optimal Spacing of Study]]




