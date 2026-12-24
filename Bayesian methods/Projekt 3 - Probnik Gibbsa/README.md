![R Markdown](../../.github/badges/r-markdown.svg) ![Bayesian Statistics](../../.github/badges/bayesian-statistics.svg) ![Regression](../../.github/badges/regression.svg) ![MCMC](../../.github/badges/mcmc.svg) ![Gibbs Sampler](../../.github/badges/gibbs-sampler.svg)

# Project 3: Bayesian regression with the Gibbs sampler

A continuation of Project 2 with independent Normal and inverse Gamma priors, for which the posterior has no closed form. Two models are estimated with a Gibbs sampler written from scratch: one with homoskedastic errors and one with heteroskedastic errors (Student's t errors with ν = 5 through observation-specific weights λᵢ). Both are compared with least squares and with the conjugate model from Project 2.

**Authors:** Katarzyna Wróbel, Wojciech Kantor, Mateusz Włoczek, Wiktor Wójcik
**Course:** Bayesian Methods (Metody bayesowskie), AGH University of Krakow, Faculty of Management, May 2026

📄 **Report (Polish):** [Regresja-bayesowska-probnik-Gibbsa.pdf](Regresja-bayesowska-probnik-Gibbsa.pdf)

## My contribution

- Wrote most of the code, including the Gibbs sampler implemented from scratch
- Described the statistical theory used in the project
- Prepared the final report in R Markdown

## Data

The same county-level data from the [Local Data Bank of Statistics Poland](https://bdl.stat.gov.pl/) (GUS BDL) as in Project 2, in `data/dane_projekt.xlsx`. The prior comes from the 2023 regression, the model is estimated on 2024 data, and the last 50 counties form the test set.

## Methods

- Independent priors β ~ N(β₀, Σ₀) and σ² ~ IG(α₀/2, δ₀/2) from the 2023 regression
- Gibbs sampler with 10 000 iterations and a burn-in of 2 000, trace plots and comparison of statistics before and after burn-in
- Heteroskedastic model with λᵢ ~ G(ν/2, ν/2) and an additional conditional step for each λᵢ
- Posterior means, 95% HPDI and posterior probabilities of the sign of each parameter, compared with least squares
- Simulated predictive distributions for the test counties, including the error term
- Comparison of the homoskedastic, heteroskedastic and conjugate (Project 2) models

## Key findings

- Both chains converge quickly, and burn-in hardly changes the posterior means and standard deviations.
- Residential buildings, wages and deregistered entities are significant in both models and in least squares. The posterior probability of a negative wage effect is about 0.99 (homoskedastic) and 0.98 (heteroskedastic). Hospital beds are not significant (P(β > 0) ≈ 0.80).
- All three Bayesian models give very similar estimates. The wage coefficient (−0.30 to −0.34) and the intercept (5.4–5.7) are much closer to zero than in least squares (−0.93 and 11.2).
- In the heteroskedastic model σ² is lower (0.176 vs 0.192), because the weights λᵢ absorb part of the variance. Its predictive intervals are wider and cover more of the test counties.

## Repository structure

```
Projekt 3 - Probnik Gibbsa/
├── Regresja-bayesowska-probnik-Gibbsa.Rmd   # report (R Markdown → PDF)
├── Regresja-bayesowska-probnik-Gibbsa.pdf   # rendered report
├── data/dane_projekt.xlsx                   # GUS BDL county data, 2023 and 2024
├── wciecia.lua                              # Pandoc filter: paragraph indentation
└── img/logo_agh.png                         # title-page logo
```

## Rendering the report

The report needs R with the packages `rmarkdown`, `knitr`, `tinytex`, `kableExtra`, `readxl`, `lmtest`, `car`, `metRology`, `ggplot2`, `tidyr`, `broom`, `dplyr`, `coda`, `patchwork`, `MASS`, `HDInterval` and `showtext`. It also needs XeLaTeX with the [Eisvogel](https://github.com/Wandmalfarbe/pandoc-latex-template) Pandoc template and the Times New Roman font.

```r
rmarkdown::render("Regresja-bayesowska-probnik-Gibbsa.Rmd")
```

## Data source

Statistics Poland, Local Data Bank (BDL). Own calculations.
