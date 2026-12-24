![R Markdown](../../.github/badges/r-markdown.svg) ![brms](../../.github/badges/brms.svg) ![Bayesian Statistics](../../.github/badges/bayesian-statistics.svg) ![Time Series](../../.github/badges/time-series.svg) ![Change-Point Detection](../../.github/badges/change-point-detection.svg) ![MCMC](../../.github/badges/mcmc.svg)

# Project 4: Change in the variance of Brent crude oil returns

A Bayesian change-point analysis of daily log returns of Brent crude oil in 2021–2024. The first model fixes the change point at the Russian invasion of Ukraine (24 February 2022) and models the scale of Student's t errors before and after it. The second model estimates the date of the change from the data.

**Authors:** Katarzyna Wróbel, Wojciech Kantor, Mateusz Włoczek, Wiktor Wójcik
**Course:** Bayesian Methods (Metody bayesowskie), AGH University of Krakow, Faculty of Management, June 2026

📄 **Report (Polish):** [Zmiana-wariancji-cen-ropy.pdf](Zmiana-wariancji-cen-ropy.pdf)

## My contribution

- Corrected errors after submission, before the project was published on GitHub
- Prepared the final report in R Markdown

## Data

Daily closing prices of Brent crude oil futures (`BZ=F`) from [Yahoo Finance](https://finance.yahoo.com/quote/BZ%3DF/), downloaded with `quantmod` when the report is rendered. The data are not stored in the repository.

## Methods

- Log returns and descriptive statistics (skewness, kurtosis)
- **Fixed change point** (`brms`, NUTS): Student's t errors with log(σₜ) = α + β·dₜ, where dₜ marks the period after 24 February 2022; 4 chains × 3 000 iterations
- **Estimated change point** (`mcp`, JAGS): a change in σ of normal errors at an unknown date τ; 3 chains × 20 000 iterations
- Posterior distributions of the variance in both periods and of the change point

## Key findings

- After the invasion the scale parameter increased (β ≈ 0.17, 95% credible interval [0.05, 0.30]), which means about 41% higher variance of returns. The estimated degrees of freedom (ν ≈ 5) confirm fat tails.
- The estimated change point falls on 8 February 2023, about 11 months after the invasion, with a 95% credible interval from September 2022 to July 2023. The model detects the calming of the market, with lower variance after the change.
- The posterior of the change point is multimodal, which suggests that volatility decreased in several stages. All chains converge (R̂ ≤ 1.005).

## Repository structure

```
Projekt 4 - Zmiana wariancji cen ropy/
├── Zmiana-wariancji-cen-ropy.Rmd   # report (R Markdown → PDF)
├── Zmiana-wariancji-cen-ropy.pdf   # rendered report
├── wciecia.lua                     # Pandoc filter: paragraph indentation
└── img/logo_agh.png                # title-page logo
```

## Rendering the report

The report needs R with the packages `rmarkdown`, `knitr`, `tinytex`, `kableExtra`, `zoo`, `quantmod`, `ggplot2`, `scales`, `brms`, `moments`, `tidyr`, `mcp`, `rjags`, `dplyr` and `showtext`, as well as [JAGS](https://mcmc-jags.sourceforge.io/) and a C++ toolchain for Stan. It also needs XeLaTeX with the [Eisvogel](https://github.com/Wandmalfarbe/pandoc-latex-template) Pandoc template and the Times New Roman font. Rendering needs internet access to download the prices.

```r
rmarkdown::render("Zmiana-wariancji-cen-ropy.Rmd")
```
