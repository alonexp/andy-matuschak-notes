---
title: "Feature net"
slug: "zK79s9yPHGNKvdGMT97iJFe"
source_url: "https://notes.andymatuschak.org/zK79s9yPHGNKvdGMT97iJFe"
fetched_at: "2026-12-16T10:53:33Z"
---

# Feature net

Originally proposed by Selfridge (1959) (as the “pandemonium model”), feature nets are a theory of recognition and image constancy in [[zDpsPyKLRFGZowYaHoDpWnJ:::Human perception]].

Feature nets propose that recognition depends on a network of “detectors,” organized in layers of increasing granularity. The lowest layers would focus on simple features, like individual lines and angles; higher layers might combine those detectors to recognize letters.

Each detector has a {response threshold} which determines the {activation level} at which it will {send its signal to connected detectors in higher layers}. [☉](orbit://task/4Kfwa0sfRpiZAWAqaJpGNQ)

Two key factors for a detector’s starting activation level: {recency} and {frequency}. Starting activation level is important because detectors with a high level {are easier to activate}. [☉](orbit://task/sUAhOjlnQp66Xs8GF80Bbw)

Repetition priming ([[zDpsPyKLRFGZowYaHoDpWnJ:::Human perception]]) can be framed in terms of feature nets: {activation levels will be higher after a recent presentation, so a weaker signal will trigger subsequent activations}. [☉](orbit://task/l5Hu_n-BSkiG4fwXKtxncQ)

But feature nets don’t fully explain top-down processing effects we observe. In particular, they can’t explain priming effects which {depend on prior knowledge}. For instance, {people told that they’re about to briefly see a word of something they can eat, or from Star Wars, are more likely to recognize the word}. Activation levels aren’t sufficient to explain this phenomenon because {it occurs even if the reference isn’t seen recently or frequently}. [☉](orbit://task/3VqIZ-i7R32FCcIVb7xIzw)

Adding {bigram} detectors to our feature net makes them resistant to confusion or partial recognition: for instance, if we glimpse the word “CORN” for only 20ms, and so we only recognize the bottom curve of “O”, {the low starting activation levels of “CU” and “CQ” will lead to “CO” responding more reliably}. [☉](orbit://task/qHPX4Fy7S-S7XYxhfjPblg)

N-gram detectors in feature nets help explain the word superiority effect ([[zDpsPyKLRFGZowYaHoDpWnJ:::Human perception]]): {if you see only part of a letter, but are still able to recognize the full word due to well-primed higher-level detectors, you can infer the value of the missing letter from the fully-recognized word}. [☉](orbit://task/Yf9G3EZgRoSm84TEa4hVUA)

Feature nets suggest that we’ll be likely to make recognition errors when {glancing at words which are similar to, but slightly different from, well-primed words}, because {perception in that case will depend mostly on starting activation levels}. [☉](orbit://task/P6WngFadSOmZO67xMsjSsg)

Q. How do feature nets demonstrate [[Distributed representation]]?
A. You can’t tell that e.g. a particular spelling is common just by looking at one bigram’s activation level. You have to examine the detectors in relationship to each other to see how their relative weights encode certain expectations. [☉](orbit://task/pXeKq2sJSVKlcbBm_kN67Q)

![](BearImages/92A06BED-28CE-4529-B986-99D6AC23EDFD/Selfridges-1959-computational-Pandemonium-Model-as-depicted-by-Lindsay-and-Norman.png)
Incredible illustration from Lindsay and Norman (1972)

More elaborate feature nets (like those proposed by McClelland and Rumelhart, 1981) add inhibitory connections and intra-layer connections.

## References

[[z978NSCu3SfmCRvFrfzxcqH:::Cognition - Reisberg]]

Lindsay, P. H., & Norman, D. A. (1972). *Human information processing: An introduction to psychology.* Academic Press.

Selfridge, O. G. (1959). Pandemonium. *A paradigm for learning. The mechanics of thought processes*.




