---
title: "Chip attrition will have little impact on covert ASI project threat"
slug: "zH6mjH7CjQrpHQ1BNQsa7vw"
source_url: "https://notes.andymatuschak.org/zH6mjH7CjQrpHQ1BNQsa7vw"
fetched_at: "2026-12-16T10:52:33Z"
---

# Chip attrition will have little impact on covert ASI project threat

One big branch in mitigating [[zJTdFxHeAbY5qUNcdtAohrJ:::AI risk]] involves international controls on compute production and deployment. But there are a lot of GPUs in the world today, a group could still try to covertly train ASI using a scrounged-together cluster. Maybe it’ll take a long time to train anything with that, but *eventually*, the covert project would be able to train an AI with capabilities which would dominate the regulated AIs.

I was hopeful that one ray of light there might be chip burn-out: you can’t run these things forever. Maybe that could produce a safe regime for covert projects. Unfortunately(?), modern chips are very durable:

*   [NCSA Blue Waters ran 4,228 GPUs for eight years, replacing only 123](https://onlinelibrary.wiley.com/doi/full/10.1002/cpe.7978)
*   [NCSA Delta ran 448 A100s for 895 days, replacing only 4](https://saurabhjha.one/pubs/SC2025/paper.pdf)
*   [Google is still running 7/8-year old TPUs at 100% utilization](https://www.datacenterdynamics.com/en/news/google-says-tpu-demand-is-outstripping-supply-claims-8yr-old-hardware-iterations-have-100-utilization/?utm_source=chatgpt.com) (though we don’t know how many failed)
    These suggest… something like 0.4% replacement per GPU/year for the first 3-8 years?

So, to avoid failure due to a covert ASI project, while holding regulated AI capabilities constant, we’d need something like `chip leakage rate * algorithmic improvement rate < burnout rate`, which seems extremely unlikely.

Probably the burnout rate increases significantly with age? Surely it’s much higher after 30 years? I couldn’t find good data. But maybe this means that if you *only* had to worry about pre-deal GPUs, with near-zero post-deal leakage, and very little algorithmic improvement (unlikely), chip burnout could make some regimes of covert project untenable?




