---
title: "Introduction to data: 3 - Sampling strategies and Experimental design"
slug: "zUo47KWUPdmzpojQQvmZHho"
source_url: "https://notes.andymatuschak.org/zUo47KWUPdmzpojQQvmZHho"
fetched_at: "2026-12-16T10:58:45Z"
---

# Introduction to data: 3 - Sampling strategies and Experimental design

URL:: <https://openintro.shinyapps.io/ims-01-data-03/>



## Highlights

> We’ll also droplevels() for good measure, so that the level District of Columbia is removed completely from the data frame.
>  [↗](https://hyp.is/_s2ZsmUqEeypDs_WEgr5Xw/openintro.shinyapps.io/ims-01-data-03/)

Don't really understand what this means / does. I guess the column maintains some internal record of the levels which a given categorical variable may hold? What would the consequences of skipping this be? Not clear.

Q. Give an expression which takes a simple random sample of 100 rows from `dataframe`.
A. `dataframe %>% slice_sample(n = 100)` [↗](https://hyp.is/aRIPEGUrEeyZaGNZNuCJFg/openintro.shinyapps.io/ims-01-data-03/) [☉](orbit://task/27q7DxqUR9SnTmRkDK_BtQ)

Q. Give an expression which constructs a stratified sample of 5 rows for each value of `Column` in `dataframe`.
A. `dataframe %>% group_by(Column) %>% slice_sample(n = 5)` [↗](https://hyp.is/u61bsmUrEeynSm_d-FQcPA/openintro.shinyapps.io/ims-01-data-03/) [☉](orbit://task/riDH9LVfS0exbV1mRy2vaA)


