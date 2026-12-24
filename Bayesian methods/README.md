![R Markdown](../.github/badges/r-markdown.svg)
![Bayesian Statistics](../.github/badges/bayesian-statistics.svg)
![Bayesian Inference](../.github/badges/bayesian-inference.svg)
![Regression](../.github/badges/regression.svg)
![MCMC](../.github/badges/mcmc.svg)
![Gibbs Sampler](../.github/badges/gibbs-sampler.svg)

# Bayesian methods

Projects completed for the **Bayesian methods** (*Metody bayesowskie*) course at the AGH University of Krakow, Faculty of Management (Computer Science and Econometrics, Master's studies, 2nd semester, April–June 2026). The projects go from a simple Bayesian estimation of a proportion, through linear regression with a conjugate prior and with the Gibbs sampler, to a change-point model estimated with MCMC.

The reports are written in Polish.

## Projects

| # | Project | Methods | Report |
|---|---|---|---|
| 1 | [Bayesian estimation of a proportion](./Projekt%201%20-%20Estymacja%20proporcji/) | Discrete prior with sequential updating, conjugate Beta prior, posterior mean, HPDI, comparison with maximum likelihood | [PDF](./Projekt%201%20-%20Estymacja%20proporcji/Estymacja-proporcji.pdf) |
| 2 | [Bayesian regression with a conjugate prior](./Projekt%202%20-%20Regresja%20z%20rozkladem%20sprzezonym/) | Normal–inverse-Gamma prior from earlier data, analytical posterior, predictive distributions, Savage–Dickey ratio, Bayes factor | [PDF](./Projekt%202%20-%20Regresja%20z%20rozkladem%20sprzezonym/Regresja-bayesowska-rozklad-sprzezony.pdf) |
| 3 | [Bayesian regression with the Gibbs sampler](./Projekt%203%20-%20Probnik%20Gibbsa/) | Independent priors, Gibbs sampler written from scratch, heteroskedastic errors, simulated predictive distributions | [PDF](./Projekt%203%20-%20Probnik%20Gibbsa/Regresja-bayesowska-probnik-Gibbsa.pdf) |
| 4 | [Change in the variance of Brent crude oil returns](./Projekt%204%20-%20Zmiana%20wariancji%20cen%20ropy/) | Student's t model for the scale (`brms`, NUTS), change-point model with an estimated date (`mcp`, JAGS) | [PDF](./Projekt%204%20-%20Zmiana%20wariancji%20cen%20ropy/Zmiana-wariancji-cen-ropy.pdf) |

Each project folder has its own `README.md` with a detailed description, key findings, data sources and instructions for rendering the report.

### Project 1: Bayesian estimation of a proportion

Two short surveys among students are analysed with Bayes' theorem. With a discrete prior, the posterior probability of *p* = 0.75 for support for a referendum reaches about 0.95, and the Bayesian estimator changes much more smoothly than the maximum likelihood estimator. With a strong Beta prior, a single negative answer in the Easter survey hardly moves the posterior mean (0.951).

### Project 2: Bayesian regression with a conjugate prior

Registered unemployment in Polish counties is regressed on four county characteristics. A regression on 2023 data provides the prior for the 2024 model. Residential buildings, wages and deregistered businesses are significant, while hospital beds are not. Bayes factors and the likelihood ratio test disagree on whether wages and hospital beds can be dropped together.

### Project 3: Bayesian regression with the Gibbs sampler

The same regression is estimated with independent priors, for which the posterior has no closed form, using a Gibbs sampler. A second model allows the error variance to differ between counties. Both chains converge quickly, and the conclusions about significance agree with Project 2 and with least squares. The heteroskedastic model has a lower base variance and wider predictive intervals.

### Project 4: Change in the variance of Brent crude oil returns

With the change point fixed at the Russian invasion of Ukraine, the variance of daily returns rises by about 41%. When the date is estimated, the model finds the largest change in February 2023, when the market calmed down, and the multimodal posterior suggests that volatility fell in several stages.

## Data

- **Project 1:** two anonymous one-question surveys prepared by the authors (33 and 21 answers), in `data/`
- **Projects 2–3:** county-level data for 2023 and 2024 from the [Local Data Bank (BDL)](https://bdl.stat.gov.pl/) of Statistics Poland (GUS), in `data/dane_projekt.xlsx`
- **Project 4:** daily Brent crude oil prices (`BZ=F`) from Yahoo Finance, downloaded with `quantmod` when the report is rendered and not stored in the repository

## Structure

```
Bayesian methods/
├── Projekt 1 - Estymacja proporcji/
│   ├── data/
│   ├── img/logo_agh.png
│   ├── Estymacja-proporcji.Rmd
│   ├── Estymacja-proporcji.pdf
│   ├── wciecia.lua
│   └── README.md
├── Projekt 2 - Regresja z rozkladem sprzezonym/
│   ├── data/dane_projekt.xlsx
│   ├── img/logo_agh.png
│   ├── Regresja-bayesowska-rozklad-sprzezony.Rmd
│   ├── Regresja-bayesowska-rozklad-sprzezony.pdf
│   ├── wciecia.lua
│   └── README.md
├── Projekt 3 - Probnik Gibbsa/
│   ├── data/dane_projekt.xlsx
│   ├── img/logo_agh.png
│   ├── Regresja-bayesowska-probnik-Gibbsa.Rmd
│   ├── Regresja-bayesowska-probnik-Gibbsa.pdf
│   ├── wciecia.lua
│   └── README.md
└── Projekt 4 - Zmiana wariancji cen ropy/
    ├── img/logo_agh.png
    ├── Zmiana-wariancji-cen-ropy.Rmd
    ├── Zmiana-wariancji-cen-ropy.pdf
    ├── wciecia.lua
    └── README.md
```

## Tools

The projects are written in **R Markdown** and rendered to PDF with XeLaTeX and the [Eisvogel](https://github.com/Wandmalfarbe/pandoc-latex-template) template, with the Times New Roman font. The `wciecia.lua` Pandoc filter adds first-line indentation to paragraphs. The main packages are `ggplot2`, `kableExtra`, `HDInterval`, `coda`, `metRology`, `brms`, `mcp` and `rjags`. Project 4 also needs [JAGS](https://mcmc-jags.sourceforge.io/) and a C++ toolchain for Stan.

To render a report, open its folder and run:

```r
rmarkdown::render("<name>.Rmd")
```

## Authors

Katarzyna Wróbel, Wojciech Kantor, Mateusz Włoczek, Wiktor Wójcik
