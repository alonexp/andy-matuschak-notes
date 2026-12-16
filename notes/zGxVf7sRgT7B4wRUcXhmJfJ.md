---
title: "Retroactive public goods funding"
slug: "zGxVf7sRgT7B4wRUcXhmJfJ"
source_url: "https://notes.andymatuschak.org/zGxVf7sRgT7B4wRUcXhmJfJ"
fetched_at: "2026-12-16T10:52:29Z"
---

# Retroactive public goods funding

Programs like [[z4K9PDXjy4z5Sa9KkJdKY4f:::Quadratic funding of public goods]] attempt to distribute funds for [[zHwa2Zz9K8Bmq57xnCdZ2Gn:::Public good]] projects according to people’s estimates of how valuable the project will be. But people are often much more sure in hindsight how valuable a project was. So Optimism (an [[zCTeFQfhW4JMiPvpLAvK7wz:::Ethereum]]-centric company) and [[zDiSJ3LS2ESqC9L9o3a2XbD:::Vitalik Buterin]] propose that retroactive public goods funding, in which a “Results Oracle” commits to rewarding projects recognized to have delivered value.

Exactly how it disburses funding is left unspecified. One simple approach would be to allow experts to choose the most important projects, then to implement the results oracle as a fixed allocation table.

But a more interesting approach would have the oracle issue rewards by creating a “project token” which could be initially distributed to awardees, and then setting up a smart contract which would purchase those tokens at some price floor. But because that price floor might vary over time—e.g. if the project turns out to be recognized as more valuable—the token would create a prediction market. If you anticipate that the price floor will go up soon, you might be willing to buy one of the project tokens for a higher value than its owner can get from the oracle.

Of course, this model can be combined with a [[z4K9PDXjy4z5Sa9KkJdKY4f:::Quadratic funding of public goods]] model by e.g. initially issuing the project tokens using a [[z3jCUDrVBqehbaiy9nEd6Gv:::Quadratic voting]] scheme from experts.

There is some prior art: [Lewis Carroll Invented Retroactive Public Goods Funding In 1894](https://astralcodexten.substack.com/p/lewis-carroll-invented-retroactive?token=eyJ1c2VyX2lkIjo5NjczNTUsInBvc3RfaWQiOjQ1NzQ0MjM4LCJpYXQiOjE2NDEyNjM1ODgsImlzcyI6InB1Yi04OTEyMCIsInN1YiI6InBvc3QtcmVhY3Rpb24ifQ.Nr8drjVGqPNraMeacnCXyqmm0pkndCJGbXuEy_FoWV8)

---

Q. What’s the name of the model that Ethereum Optimism and [[Vitalik Buterin]] proposed for creating an “exit” for public goods projects?
A. Retroactive public goods funding via a well-resourced oracle. [☉](orbit://task/lm9jwStJQpyrmpdVV5BDZQ)

Q. What’s the key high-level advantage of retroactive public goods funding over, say, quadratic funding a la Gitcoin?
A. It’s easier to agree on what was useful than on what will be useful. [☉](orbit://task/lUdsF1PgRzC84ybtk06yCw)

Q. Retroactive public goods funding is analogous to what existing for-profit funding model?
A. A startup being rewarded with an exit. [☉](orbit://task/dhQxHn4gS3CLMZomFzYoMQ)

Q. In retroactive public goods funding, what do we call the entity which actually funds the projects?
A. A “results oracle.” [☉](orbit://task/X6hY1zvHSlCpkcHYv7XlVw)

Q. How does a “project token” acquire value in retroactive public goods?
A. The “results oracle” offers to buy it at some rate. [☉](orbit://task/t3wAGxQiTLSK1Kez0IX-SA)

Q. How are the “project tokens” initially disbursed in retroactive public goods projects?
A. To people who initially contributed to creating the public good. [☉](orbit://task/SguUU6BMRDib0KOVa162VQ)

Q. How do retroactive public good “project tokens” create a surprising secondary market?
A. They make a prediction market: if you think the results oracle’s price floor might go up, you’ll be willing to pay more to buy a token. [☉](orbit://task/77uDzD2uQLOxMdNsXKMXGA)

## References

[Retroactive Public Goods Funding. Note: The Optimism team has long been… | by Ethereum Optimism | Ethereum Optimism Blog | Jul, 2021 | Medium](https://medium.com/ethereum-optimism/retroactive-public-goods-funding-33c9b7d00f0c)

[RetroPGF Experiment #1: $1 Million Dollars for Public Goods | by Ethereum Optimism | Ethereum Optimism Blog | Oct, 2021 | Medium](https://medium.com/ethereum-optimism/retropgf-experiment-1-1-million-dollars-for-public-goods-f7e455cbdca)




