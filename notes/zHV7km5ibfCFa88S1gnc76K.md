---
title: "Bayesian hierarchical modeling"
slug: "zHV7km5ibfCFa88S1gnc76K"
source_url: "https://notes.andymatuschak.org/zHV7km5ibfCFa88S1gnc76K"
fetched_at: "2026-12-16T10:52:43Z"
---

# Bayesian hierarchical modeling

A Bayesian hierarchical model uses [[zTj4zy8bg7u88UQCLBkT4th:::Bayesian inference]] to estimate the parameters of a statistical model which are themselves drawn from some prior distribution. The prior distribution may itself have parameters (hyperparameters) drawn from their own prior distributions (a hyperprior).

Say you want to predict students’ SAT scores (S) based on their grade level (L) and GPA (G). Maybe you model this by imagining that their GPA is drawn from a distribution parameterized by their SAT score. And their SAT score is drawn from a distribution parameterized by their grade level (which itself has some prior distribution). The posterior distribution of SAT scores, P(S | G, L), is proportional to P(G | S) \* P(S | L). You can estimate the SAT score by finding the value of S which maximizes this probability.

Q. Verbally describe the simplest Bayesian hierarchical model.
A. Some data is drawn from a distribution which is parameterized by values drawn from prior distributions which themselves have hyperparameters distributed according to hyper priors. [☉](orbit://task/gy1-t4K1VqWewUcVOdP_xg)

Q. What is the role of a hyperprior in Bayesian hierarchical modeling?
A. Specifies the distribution of the hyperparameters, which parameterize the prior distribution of the parameter space. [☉](orbit://task/7g-v1IcDXu67IKjIiLgcDA)

Q. If you have a Bayesian hierarchical model with data $y$, parameters $\\theta$, and hyperparameters $\\phi$, what’s the unnormalized posterior distribution?
A. $P(\\phi, \\theta | y) \\propto P(y | \\theta) P(\\theta | \\phi) P(\\phi)$ [☉](orbit://task/G02kh7TcRNu3JKaQBRo-ew)




