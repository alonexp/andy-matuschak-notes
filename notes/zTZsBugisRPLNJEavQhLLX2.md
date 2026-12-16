---
title: "Exploratory data analysis: 3 - Numerical Summaries"
slug: "zTZsBugisRPLNJEavQhLLX2"
source_url: "https://notes.andymatuschak.org/zTZsBugisRPLNJEavQhLLX2"
fetched_at: "2026-12-16T10:58:12Z"
---

# Exploratory data analysis: 3 - Numerical Summaries

URL:: <https://openintro.shinyapps.io/ims-02-explore-03/>



## Highlights

Q. How to find the mean of a vector in R?
A. `mean(v)` [↗](https://hyp.is/NAeiLGhKEey2-CfPcvRRuw/openintro.shinyapps.io/ims-02-explore-03/) [☉](orbit://task/qjUMKodSROyiqfGBE0zhuA)

Q. How to find the median of a vector in R?
A. `median(v)` [↗](https://hyp.is/Sk1Y2GhKEeyjv7cbAX9ESg/openintro.shinyapps.io/ims-02-explore-03/) [☉](orbit://task/_LrPykakTFCLKuzudLsjqQ)

{summarize}(): {creates a new data frame with the specified summary columns and one row for each grouping combination) [☉](orbit://task/gYkPAEUPQtuehZNy4kMu4g)

Q. Write an R expression which finds the mean `age` for each `sex` in the `students` data frame.
A. `students %>% group_by(sex) %>% summarize(mean(age))` [↗](https://hyp.is/m1ec_mhNEeyYFxdX4LY6MA/openintro.shinyapps.io/ims-02-explore-03/) [☉](orbit://task/lDKpWQ_BTQ-sgFrE8VtD2A)

Q. How to find the sample variance in R?
A. `var(v)` [↗](https://hyp.is/KZcb4GhMEeygNpso39_0OA/openintro.shinyapps.io/ims-02-explore-03/) [☉](orbit://task/QAedPyxRTGW9CVoJkNS0UQ)

Q. How to find the sample standard deviation in R?
A. `sd(v)` [↗](https://hyp.is/ThNUrGhMEeys39t_vef3Xg/openintro.shinyapps.io/ims-02-explore-03/) [☉](orbit://task/d4lNgU2MTxeBRFiFkePjFg)

Q. How to find the value of a specific quantile in R?
A. e.g. `quantile(v, 0.25)` [↗](https://hyp.is/xLskgGhNEeycz4vRZ453gw/openintro.shinyapps.io/ims-02-explore-03/) [☉](orbit://task/A9FJz7BzR7eeniylBOPDEA)

Q. How to find the IQR in R?
A. `IQR(v)` [↗](https://hyp.is/zsuVSmhNEey7CBMBqZvZ-A/openintro.shinyapps.io/ims-02-explore-03/) [☉](orbit://task/e_kBbsK0QMWfxWcHyphfSQ)

Q. Use `summarize` to express the count of students by `age` in a `students` data set.
A. `students %>% group_by(age) %>% summarize(n())` [↗](https://hyp.is/QEq_UmhOEeyVDve_zWfTjA/openintro.shinyapps.io/ims-02-explore-03/) [☉](orbit://task/yO7NGYFITQGUuPUp2sO73g)

Q. Write an R expression to order the `students` data frame by student `age`, descending.
A. arrange(students, desc(age)) [↗](https://hyp.is/Asn1PmhPEeyYUU-fl6f3ug/openintro.shinyapps.io/ims-02-explore-03/) [☉](orbit://task/4gS7iYz8Tca8RCA-LigFqQ)

Q. What's the logical `NOT` operator in R?
A. `!x` [↗](https://hyp.is/G9NwPGhPEey2yr_lExT7zQ/openintro.shinyapps.io/ims-02-explore-03/) [☉](orbit://task/43MhPCzWRY2OmuT518oazQ)


