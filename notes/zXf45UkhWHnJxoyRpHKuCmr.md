---
title: "Introduction to data: 1 - Language of data"
slug: "zXf45UkhWHnJxoyRpHKuCmr"
source_url: "https://notes.andymatuschak.org/zXf45UkhWHnJxoyRpHKuCmr"
fetched_at: "2026-12-16T11:00:11Z"
---

# Introduction to data: 1 - Language of data

URL:: <https://openintro.shinyapps.io/ims-01-data-01/>



## Highlights

Q. How to access documentation for an identifier in R?
A. `?identifier` [↗](https://hyp.is/t01JHGTtEeyuvw-nV5TEmQ/openintro.shinyapps.io/ims-01-data-01/) [☉](orbit://task/dX5FFw05QuyyENIh8aZh1Q)

{glimpse}(): {displays a preview of a data frame} [↗](https://hyp.is/uB-GUmTtEey5wvuuLiCvuA/openintro.shinyapps.io/ims-01-data-01/) [☉](orbit://task/DvrlD-e3QR6SJrvtf3VdDw)

> then the variable is simply called categorical [↗](https://hyp.is/x319XGTtEeynVvvL2VVFZg/openintro.shinyapps.io/ims-01-data-01/)

Conflict with the IMS text itself, which labels these as "nominal."

> Sometimes undesirable, sometimes essential [↗](https://hyp.is/6rfXwmTtEeyZMytA9Jwmig/openintro.shinyapps.io/ims-01-data-01/)

Not sure what this is trying to express.

Q. `x %>% f(y)` is equivalent to…?
A. `f(x, y)` [↗](https://hyp.is/Lk2VbGTuEeyOsuMJtT7PxA/openintro.shinyapps.io/ims-01-data-01/) [☉](orbit://task/CMiAggafQpCtgBDshQ50RA)

Q. Syntax for R's pipe operator?
A. `%>%` [↗](https://hyp.is/iErD8GTuEeyckh-Ep4oaXA/openintro.shinyapps.io/ims-01-data-01/) [☉](orbit://task/4vCKrUgLT6e1nauqo-F2zw)

Q. Logical equality operator syntax in R?
A. `==` [↗](https://hyp.is/6uXfhmTuEeyUjj9IqhLtaw/openintro.shinyapps.io/ims-01-data-01/) [☉](orbit://task/jHIwylwCToO_c4Am3dLuQQ)

Q. Syntax for variable assignment in R?
A. `var_name <- value_expr` [↗](https://hyp.is/IzKOZmTvEeyyW9e-UZfztA/openintro.shinyapps.io/ims-01-data-01/) [☉](orbit://task/zyra7y6AQBKV5X6lxZBhqQ)

> Categorical data are often stored as factors in R [↗](https://hyp.is/PDTX3mTvEeynWXOnX4VdWQ/openintro.shinyapps.io/ims-01-data-01/)

I still don't know what this actually means.

{discretizing}: {conversion of a numerical variable to a categorical variable based on some criteria} [↗](https://hyp.is/bULbvmTvEeyCv8d6SAaKWA/openintro.shinyapps.io/ims-01-data-01/) [☉](orbit://task/d2UglMlQQ-2nLJD7Yy9__g)

{wrapping a statement in parentheses} causes R to {both execute the statement and print its result} [↗](https://hyp.is/sPOxsmTvEeyzRMsqNmWcFA/openintro.shinyapps.io/ims-01-data-01/) [☉](orbit://task/q_whVeehT9a_BLC9DJyDgg)

Q. Syntax for projection in R?
A. `data_frame$column` [↗](https://hyp.is/Hhlp7mTwEey7izd7--zmLA/openintro.shinyapps.io/ims-01-data-01/) [☉](orbit://task/9H3YqxSCQwO2mBwHmN4-9g)

Q. Give an R expression which maps a numeric vector to "+" if it's non-negative and "-" if it's negative.
A. `if_else(vector >= 0. "+", "-")` [↗](https://hyp.is/ztSkKmT0EeyZN5f-Xt9QfQ/openintro.shinyapps.io/ims-01-data-01/) [☉](orbit://task/aQP0ujDqT_Wol-Y3SS1uBQ)

Q. Give an R expression which evaluates to a logical copy of a data frame with an extra column ("hello") added full of the value "world".
A. `data %>% mutate(hello = "world")` [↗](https://hyp.is/Mhn3dGT1EeytFYs14dt2gw/openintro.shinyapps.io/ims-01-data-01/) [☉](orbit://task/5fEyVKANQpGFmUZbuD_B3Q)

Q. If you want to mutate a data frame *in place* with `mutate()`, what counterintuitive step must you remember to perform, and why?
A. Assign the mutated value over the original, i.e. `data <- mutate(data, ...)`. `mutate()` doesn't actually mutate its argument; it return a mutated copy! [↗](https://hyp.is/ewRAPmT1EeynxSu64n2X7w/openintro.shinyapps.io/ims-01-data-01/) [☉](orbit://task/tBauy4cKS0qOxkZGyVZxNg)

Q. R syntax for calling a function with named arguments?
A. `fn(arg1 = value1, arg2 = value2)` [↗](https://hyp.is/c76bIGT2EeyS3Q-e4vCFzg/openintro.shinyapps.io/ims-01-data-01/) [☉](orbit://task/FY3zXARvRBqyV5_HyEyvMA)

Q. What are the arguments to `ggplot`?
A. The first argument (`data`), is the data to plot; the second (`mapping`) is an aesthetic mapping (constructed with `aes()`) which defines the relationship between the data and the plot. [↗](https://hyp.is/kn4okGT3Eeyukuf3BGNgTg/openintro.shinyapps.io/ims-01-data-01/) [☉](orbit://task/WQXSvVOGStmiVAoP3AHGKw)

Q. What unusual syntax sugar is used to add components to a `ggplot`?
A. `+` [↗](https://hyp.is/u-W7HGT3EeyW66-BZFm2TA/openintro.shinyapps.io/ims-01-data-01/) [☉](orbit://task/CiChOGn2S3Wz8FfTkNfB8g)

Q. Give an example of a expression which uses `ggplot2` to make a scatterplot of data in `d`, mapping `a` and `b` to the X and Y axes.
A. `ggplot(d, aes(a, b)) + geom_point()` [↗](https://hyp.is/99_o_mT3EeyCxcPNoeLUgg/openintro.shinyapps.io/ims-01-data-01/) [☉](orbit://task/XIsPbNiSR6aLIS0djeOiyg)

{geom_point}(): {adds a scatterplot layer to a ggplot} [↗](https://hyp.is/KEE3-mT4EeyovXsWOrHZ1g/openintro.shinyapps.io/ims-01-data-01/) [☉](orbit://task/X1mG8MuxSPS9oujOsA3d0A)

Q. How to express how `ggplot` derives the colors of the samples in a plot?
A. `aes(color = column)` [↗](https://hyp.is/gJewjGT4EeynHydE4F84Tg/openintro.shinyapps.io/ims-01-data-01/) [☉](orbit://task/U79-j_D6QpS3RYQHbmJoyw)

> Note that when you first make the plot, you will see a color gradient in place of where you expected to see a legend like before [↗](https://hyp.is/qyRbcGT4Eey-1DsJ-1EBPA/openintro.shinyapps.io/ims-01-data-01/)

Actually, no, I see a 0/1 legend! Hm. Using `glimpse()`, I see that the `spam` column is indeed a `fct` type.


