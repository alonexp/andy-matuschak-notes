---
title: "Exploratory data analysis: 1 - Exploring categorical data"
slug: "zJH9Vxfoqu32NmY66aQkp3K"
source_url: "https://notes.andymatuschak.org/zJH9Vxfoqu32NmY66aQkp3K"
fetched_at: "2026-12-16T10:53:10Z"
---

# Exploratory data analysis: 1 - Exploring categorical data

URL:: <https://openintro.shinyapps.io/ims-02-explore-01/>



## Highlights

Q. Write an R expression which shows the possible values of the `genus` in the `trees` dataset.
A. `distinct(trees, genus)` [↗](https://hyp.is/Aon_sGgxEeyco1Mf48iOWA/openintro.shinyapps.io/ims-02-explore-01/) [☉](orbit://task/xVNEzLK9SOWdi6XL2EjASw)

Q. Say I have a `school` data frame with columns `grade` and `sex`; each row represents a student. Write an R expression which creates a contingency table with `sex` in columns.
A. `school %>% count(grade, sex) %>% pivot_wider(names_from = sex, values_from = n)` [☉](orbit://task/2FL2hjPkQ1CKlKHyMu8LXg)

Q. What is the name of the column which `count()` creates?
A. `n` [☉](orbit://task/Gknkm6F-RcaiJzC7n2ARMg)

Q. What does `pivot_wider(d, names_frame = X, values_from = Y)` do?
A. Creates a data frame where the levels of `X` are moved into columns filled with corresponding values drawn from `Y`. [↗](https://hyp.is/5sNg4mg0Eeyw3H8LAP-q6Q/openintro.shinyapps.io/ims-02-explore-01/) [☉](orbit://task/TBhsXd1NRYKnF70IScwd1w)

{geom_bar}(): {adds a bar chart layer to a ggplot}
[↗](https://hyp.is/kIQP8Gg1EeyqoKMlsfEU8g/openintro.shinyapps.io/ims-02-explore-01/) [☉](orbit://task/1KU6RnHSQEOyq1BstLpOeQ)

Q. Write an R expression which creates a stacked bar chart counting `students` with `grade_level` as the primary variable and `sex` as the secondary.
A. `ggplot(students, aes(x = grade_level, fill = sex)) + geom_bar()` [↗](https://hyp.is/1-3ySGg1EeyWO1uB_coTEA/openintro.shinyapps.io/ims-02-explore-01/) [☉](orbit://task/P-yaBIzTRcaArPYF7l2DuA)

Q. How to create a dodged (i.e. side-by-side) bar chart with ggplot?
A. `geom_bar(position = "dodge")` [↗](https://hyp.is/8oXuOGg8Eeyw6ntnTF0bdA/openintro.shinyapps.io/ims-02-explore-01/) [☉](orbit://task/Vjz2Tvg-TF2xUbvKKO-IPg)

Q. How to change the labels of a `ggplot()`?
A. `+ labs(x = "X Title", y = "Y Title", ...)` [↗](https://hyp.is/MXp6-mg9Eeysl9uGZL3s9w/openintro.shinyapps.io/ims-02-explore-01/) [☉](orbit://task/2SNTPH_8So-9eMOZfMnCqg)

Q. How to specify which variables should be included in `pivot_wider`'s result?
A. `pivot_wider(id_cols = c(a, b, c), ...)` [↗](https://hyp.is/riqRDGg9EeyqrOvs4a3lIA/openintro.shinyapps.io/ims-02-explore-01/) [☉](orbit://task/Q9mdOqwcRyuYXBMgooVT9Q)

Q. How to create a standardized (aka "filled') bar chart with ggplot?
A. `geom_bar(position = "fill")` [↗](https://hyp.is/3yZf1Gg9Eey_FbtRE1evKA/openintro.shinyapps.io/ims-02-explore-01/) [☉](orbit://task/ww9K1YX-RGmjCICUouZPXQ)

Q. How to facet a ggplot by variable `x`?
A. `facet_wrap(~x)` [↗](https://hyp.is/wPbdrGg_EeyYIbPM0fdVYQ/openintro.shinyapps.io/ims-02-explore-01/) [☉](orbit://task/w-MaHK_PSJ6pdz6Vs0Y1LQ)

{c}(): {concatenates its arguments into a vector} [↗](https://hyp.is/MnEZmGhAEey0eC_ipD6dfg/openintro.shinyapps.io/ims-02-explore-01/) [☉](orbit://task/M3V6HfIlSIeZgMpSlp6OaA)

Q. Write an R expression which creates a factor vector from a character vector `v` of Likert responses.
A. e.g. `factor(v, levels = c("Strongly disagree", "Disagree", ... "Strongly agree"))` [☉](orbit://task/v7YWwcFYS36I5E_hUGnJeg)

Q. If we'd like to specify the order that a categorical vector appears in a ggplot, what must we do?
A. Convert that variable to a factor with a specified order of levels (i.e. using `factor()`) [↗](https://hyp.is/nPtHmGhAEeyqIe_mcSgGKw/openintro.shinyapps.io/ims-02-explore-01/) [☉](orbit://task/PcoC2jEpS5S7dTSXMhmKbA)

Q. How to change the color of the bars in a bar plot in ggplot?
A. `geom_bar(fill = "#rrggbb")` (can also use literal color names like "red") [↗](https://hyp.is/buCDrmhBEey82PM5vsTsrw/openintro.shinyapps.io/ims-02-explore-01/) [☉](orbit://task/RdE2tUamTJqynY_vhHY0fA)


