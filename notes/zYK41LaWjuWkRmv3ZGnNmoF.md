---
title: "Optimizing spaced repetition system schedules"
slug: "zYK41LaWjuWkRmv3ZGnNmoF"
source_url: "https://notes.andymatuschak.org/zYK41LaWjuWkRmv3ZGnNmoF"
fetched_at: "2026-12-16T11:00:32Z"
---

# Optimizing spaced repetition system schedules

Many papers published along these lines. Collecting some favorites:

*   [[zGXgn3UjMpmMiTtFBxAa8GQ:::Mozer & Lindsey - 2016 - Predicting and Improving Memory Retention]]
*   [[zGrLCQ873eCpFvTsZoMRCbE:::Ye et al. - 2022 - Stochastic Shortest Path Algorithm for Optimizing Spaced Repetition Scheduling]]
    *   A [nice exposition of FSRS](https://borretti.me/article/implementing-fsrs-in-100-lines) from Fernando Borretti
*   [Ebisu](https://fasiha.github.io/ebisu/) (a solution inspired by Bayesian statistics)
*   [Comparison](https://github.com/open-spaced-repetition/srs-benchmark?tab=readme-ov-file#srs-benchmark) of contemporary implementations by [[z9sdjPVeU1Xit38PK7o1Cj3:::Jarrett Ye]] and collaborators
*   Shu, M., Balepur, N., Feng, S., & Boyd-Graber, J. (2024). KARL: Knowledge-Aware Retrieval and Representations aid Retention and Learning in Students (arXiv:2402.12291). arXiv. <http://arxiv.org/abs/2402.12291>
    *   this model cleverly uses BERT-based similarity metrics to parameterize new items

Some of my own notes on the subject:

*   [[zPJXUmNVuoMtkn4E1CZzRrZ:::Conceptual information may have much slower optimal spaced repetition schedules]]
*   [[zVdX3T4ZCsgeHa3nsd5sKZD:::Forgotten spaced repetition prompts should probably be reviewed the next day]]
*   [[zWCjuY1mFfjVkj5D58Mpte8:::Forgotten spaced repetition prompts should probably have smaller future spacing intervals]]
*   more: [[Quantum Country data analyses]]

## Queue

*   Tabibian, B., Upadhyay, U., De, A., Zarezade, A., Schölkopf, B., & Gomez-Rodriguez, M. (2019). Enhancing human learning via spaced repetition optimization. Proceedings of the National Academy of Sciences, 116(10), 3988–3993. <https://doi.org/10.1073/pnas.1815156116>
    *   derives an “optimal” scheduling algorithm using control theory
*   Settles, B., & Meeder, B. (2016). A Trainable Spaced Repetition Model for Language Learning. Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), 1848–1858. <https://doi.org/10.18653/v1/P16-1174>
    *   “high-life regression” tested at scale on Duolingo




