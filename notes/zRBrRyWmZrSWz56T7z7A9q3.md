---
title: "Bloom filter"
slug: "zRBrRyWmZrSWz56T7z7A9q3"
source_url: "https://notes.andymatuschak.org/zRBrRyWmZrSWz56T7z7A9q3"
fetched_at: "2026-12-16T10:56:48Z"
---

# Bloom filter

Q. Bloom filters always answer correctly when giving what response?
A. A negative response [☉](orbit://task/-6qkDvc0XeqIgqgCLF5xpQ)

Q. When a Bloom filter gives a **positive** response, what does that mean?
A. The element *might* be in the set. [☉](orbit://task/GUaGYvbZUTKsCOfcTtjdKw)

Q. When a Bloom filter gives a **negative** response, what does that mean?
A. The element is definitely not in the set. [☉](orbit://task/MMWy2bK7XCyVA4T1yHInug)

Q. What typical set operation is *not* supported on a Bloom filter?
A. Remove. [☉](orbit://task/kIhk8mKmXXSyl_eUBhVKug)

Q. Why might a Bloom filter be useful for a browser identifying malicious URLs?
A. Most URLs aren’t malicious, so you pay a cheap cost in the common case to determine that they’re definitely not in the set. [☉](orbit://task/kWK6tMTuUeGjHXpk6NMg3Q)

Q. What are the two key parameters of a Bloom filter?
A. m, the number of bits; and k, the number of hash functions. [☉](orbit://task/8xKNr_ijUz-TKhYpu0Ebog)

Q. How do you add an element to a Bloom filter?
A. Run it through all the hash functions; set all the resulting positions to 1. [☉](orbit://task/sZUkLBsYXPaR5_u0JbsthA)

Q. How do you test if an element might be in a Bloom filter?
A. Run it through all the hash functions; check if *all* resulting positions are 1. [☉](orbit://task/4Am8RNL9WqWiSBs5oLXdcw)

A Bloom filter needs about {10} bits per element to achieve a {1}% false positive probability. [☉](orbit://task/WFJ8HKXtVquaoEabZh5tKg)




