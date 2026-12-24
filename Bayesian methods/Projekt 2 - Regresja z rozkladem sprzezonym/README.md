![R Markdown](../../.github/badges/r-markdown.svg) ![Bayesian Statistics](../../.github/badges/bayesian-statistics.svg) ![Regression](../../.github/badges/regression.svg) ![Conjugate Priors](../../.github/badges/conjugate-priors.svg) ![Bayes Factor](../../.github/badges/bayes-factor.svg)

# Project 2: Bayesian linear regression with a conjugate prior

Bayesian inference in a multiple regression of registered unemployment in Polish counties. A regression on 2023 data provides a Normal–inverse-Gamma prior, which is updated with 2024 data. The project compares Bayesian and least squares estimates, builds predictive distributions for a test set and tests the significance of variables with Bayes factors.

**Authors:** Katarzyna Wróbel, Wojciech Kantor, Mateusz Włoczek, Wiktor Wójcik
**Course:** Bayesian Methods (Metody bayesowskie), AGH University of Krakow, Faculty of Management, April 2026

📄 **Report (Polish):** [Regresja-bayesowska-rozklad-sprzezony.pdf](Regresja-bayesowska-rozklad-sprzezony.pdf)

## My contribution

- Wrote most of the code
- Described the statistical theory used in the project
- Prepared the final report in R Markdown

## Data

County-level data for 2023 and 2024 from the [Local Data Bank of Statistics Poland](https://bdl.stat.gov.pl/) (GUS BDL), in `data/dane_projekt.xlsx`:

- *y* – registered unemployed;
- *X1* – residential buildings;
- *X2* – average gross monthly wage;
- *X3* – entities removed from the REGON register;
- *X4* – hospital beds.

Counties with missing values are removed, as is one county with a zero wage in 2023 (a missing value coded as 0). The model is log(*y*) on log(*X1*), log(*X2*), log(*X3*) and *X4*. The last 50 counties of 2024 form the test set.

## Methods

- Prior from the 2023 least squares regression: β₀, Σ₀, α₀ = n − k and δ₀ = residual sum of squares
- Analytical posterior: multivariate Student's t for β and inverse Gamma for σ²
- Marginal posterior and prior distributions, posterior means and 95% HPDI compared with least squares confidence intervals
- Predictive Student's t distributions for the 50 test counties, compared with least squares prediction intervals
- Significance of single variables with the Savage–Dickey density ratio and the Jeffreys scale
- Joint significance of *X2* and *X4* with an analytical marginal likelihood (Bayes factor) and the likelihood ratio test

## Key findings

- Residential buildings, wages and deregistered entities are significant in both approaches, with wages having a negative effect. Hospital beds are not significant.
- The Bayesian estimate for wages (−0.34) is much closer to zero than both the prior mean (−0.72) and the least squares estimate (−0.93). The intercept and the wage coefficient are almost perfectly correlated, so the posterior mean of the whole vector can lie outside the range of the two inputs for these parameters.
- The Savage–Dickey ratio gives decisive evidence for *X1* and *X3* (log10 BF 6.18 and 12.61), but slightly favours the model without *X2* despite its HPDI excluding zero.
- The Bayes factor favours the reduced model without *X2* and *X4* (log10 BF −0.77), while the likelihood ratio test favours the full model (p = 0.003).

## Repository structure

```
Projekt 2 - Regresja z rozkladem sprzezonym/
├── Regresja-bayesowska-rozklad-sprzezony.Rmd   # report (R Markdown → PDF)
├── Regresja-bayesowska-rozklad-sprzezony.pdf   # rendered report
├── data/dane_projekt.xlsx                      # GUS BDL county data, 2023 and 2024
├── wciecia.lua                                 # Pandoc filter: paragraph indentation
└── img/logo_agh.png                            # title-page logo
```

## Rendering the report

The report needs R with the packages `rmarkdown`, `knitr`, `tinytex`, `kableExtra`, `readxl`, `lmtest`, `car`, `metRology`, `ggplot2`, `tidyr`, `broom`, `dplyr`, `coda`, `patchwork`, `HDInterval` and `showtext`. It also needs XeLaTeX with the [Eisvogel](https://github.com/Wandmalfarbe/pandoc-latex-template) Pandoc template and the Times New Roman font.

```r
rmarkdown::render("Regresja-bayesowska-rozklad-sprzezony.Rmd")
```

## Data source

Statistics Poland, Local Data Bank (BDL). Own calculations.
