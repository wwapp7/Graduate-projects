![R Markdown](../../.github/badges/r-markdown.svg) ![Bayesian Statistics](../../.github/badges/bayesian-statistics.svg) ![Bayesian Inference](../../.github/badges/bayesian-inference.svg) ![Conjugate Priors](../../.github/badges/conjugate-priors.svg) ![Credible Intervals](../../.github/badges/credible-intervals.svg)

# Project 1: Bayesian estimation of a proportion

Two Bayesian analyses of a proportion based on short surveys among students. Part A uses a discrete prior and updates it with Bayes' theorem after each answer. Part B uses a conjugate Beta prior for the Bernoulli distribution. In both parts the evolution of the posterior is compared with the maximum likelihood estimator.

**Authors:** Katarzyna Wróbel, Wojciech Kantor, Mateusz Włoczek, Wiktor Wójcik
**Course:** Bayesian Methods (Metody bayesowskie), AGH University of Krakow, Faculty of Management, April 2026

📄 **Report (Polish):** [Estymacja-proporcji.pdf](Estymacja-proporcji.pdf)

## My contribution

- Corrected errors in the code and updated the related parts of the text, e.g. replaced symmetric credible intervals with proper HPDI, because the posterior distribution is not symmetric
- Prepared the final report in R Markdown

## Data

Both datasets come from anonymous one-question surveys prepared by the authors:

- `data/Dane_referendum.xlsx` – 33 answers to the question whether the respondent supports a referendum on recalling the Mayor of Krakow (1 – yes, 0 – no);
- `data/dane_wielkanoc.xlsx` – 21 answers to the question whether the respondent goes home for Easter;
- `data/parametry.xlsx` – the spreadsheet used to find the parameters of the Beta prior.

## Methods

- **Part A:** a discrete prior on five values of *p* (0.1, 0.25, 0.5, 0.75, 0.9), sequential updating with Bayes' theorem, the Bayesian estimator (posterior mean) and the maximum likelihood estimator over the five values
- **Part B:** a Beta(62.04, 3.26) prior chosen so that the expected value is about 0.95 and *p* lies in (0.91, 0.99) with probability 0.9, conjugate updating, posterior mean and standard deviation, 90% HPDI and comparison with the sample proportion

## Key findings

- **Part A:** 26 of 33 respondents support the referendum. After all answers the posterior probability of *p* = 0.75 is about 0.95. The Bayesian estimator (0.756) changes smoothly, while the maximum likelihood estimator jumps between 0.9, 0.75 and 0.5 in the first ten answers.
- **Part B:** 20 of 21 respondents go home for Easter. The posterior Beta(82.04, 4.26) stays close to the strong prior, with mean 0.951 and 90% HPDI (0.916, 0.987). The single negative answer lowers the sample proportion from 1 to about 0.91, but changes the Bayesian estimator only slightly.

## Repository structure

```
Projekt 1 - Estymacja proporcji/
├── Estymacja-proporcji.Rmd     # report (R Markdown → PDF)
├── Estymacja-proporcji.pdf     # rendered report
├── data/                       # survey answers and prior parameters
├── wciecia.lua                 # Pandoc filter: paragraph indentation
└── img/logo_agh.png            # title-page logo
```

## Rendering the report

The report needs R with the packages `rmarkdown`, `knitr`, `tinytex`, `readxl`, `ggplot2`, `tidyr`, `dplyr`, `patchwork`, `HDInterval` and `showtext`. It also needs XeLaTeX with the [Eisvogel](https://github.com/Wandmalfarbe/pandoc-latex-template) Pandoc template and the Times New Roman font.

```r
rmarkdown::render("Estymacja-proporcji.Rmd")
```
