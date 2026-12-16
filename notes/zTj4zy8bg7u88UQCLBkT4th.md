---
title: "Bayesian inference"
slug: "zTj4zy8bg7u88UQCLBkT4th"
source_url: "https://notes.andymatuschak.org/zTj4zy8bg7u88UQCLBkT4th"
fetched_at: "2026-12-16T10:58:17Z"
---

# Bayesian inference

Bayesian inference is a framework for improving the estimate of a hypothesis based on observations, via [[zCn7vCE9jqGs63asqbtQAUV:::Bayes’ theorem]].

It’s often used to make predictions, by estimating the probabilities of several models using available observations, then choosing the model with the highest posterior probability.

Q. When performing Bayesian inference with Bayes’ theorem, what term represents the *posterior probability*?
A. $P(H | E)$, the left side of the theorem [☉](orbit://task/F0r1lWGRVZOI-WsAQgReLg)

Q. When performing Bayesian inference with Bayes’ theorem, what term represents the *prior probability*?
A. $P(H)$ [☉](orbit://task/0FPZSmdNU1-aVgMVvpF0LA)

Q. When performing Bayesian inference with Bayes’ theorem, what term represents the *likelihood*?
A. $P(E | H)$ [☉](orbit://task/8PKpSa7zXj2QoF9vo9OEzA)

Q. When performing Bayesian inference with Bayes’ theorem, what term represents the *marginal likelihood*?
A. $P(E)$ [☉](orbit://task/RwkwfAVIV0iYJ0H6Sexdgw)

Q. When performing Bayesian inference with Bayes’ theorem, what term represents the *evidence*?
A. $P(E)$ [☉](orbit://task/IfqIT5ukX1a_aEJN5xhA9Q)

Q. Why is $P(E)$ called the marginal likelihood in Bayesian inference?
A. It’s the likelihood ($P(E | H)$) with the hypotheses *marginalized* out. [☉](orbit://task/bX0egWecU8SJE0GFHcgehA)

Q. When $P(E)$ is not directly measurable in Bayesian inference, how can you express it in terms of the other terms?
A. $P(E | H)P(H) + P(E | \\not H)P(\\not H)$ [☉](orbit://task/f-lGWRb0QC6cXk1yDoji8A)

Q. What does $L(\\theta | X)$ mean in Bayesian inference?
A. The likelihood: $p(X | \\theta)$ [☉](orbit://task/_c6zdsuyR1ys-vuI5vszFw)

In Bayesian inference, the {marginal likelihood} is often also called the {evidence}. [☉](orbit://task/QWtQSjOsUharkOC_lkQjDQ)

In Bayesian inference, the {posterior} is equal to the {likelihood times the prior, divided by the evidence}. [☉](orbit://task/2wMeO_G5UoCK-17aeDQCPw)

Q. Why is the posterior sometimes expressed proportionately in Bayesian inference?
A. You may not know the distribution of the evidence, but if you’re just trying to choose the likeliest model, you can ignore it since it’ll be the same constant for all models. [☉](orbit://task/6_bYIfleU_OHpzhiwkn8wA)

Q. What is meant by the unnormalized posterior distribution in Bayesian inference?
A. The likelihood times the prior, i.e. without being divided by the evidence, which is constant across competing models. [☉](orbit://task/evQryE2cWuKDzglYdaoOhQ)

Q. How is Bayesian inference used to make predictions?
A. Infer the posterior probabilities of the models and choose the highest. [☉](orbit://task/_0h_hsE2V4GdQpPqnhEUiw)




