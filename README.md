# Graduate Projects

Projects completed during ongoing Master's studies in **Computer Science and Econometrics** (*Informatyka i Ekonometria*) at the **AGH University of Krakow**, Faculty of Management (2025–2027).

The repository collects 18 projects from 6 courses, covering machine learning, Bayesian statistics, data mining, market research, financial modelling and software development. It will be extended in the following semesters. Each project folder has its own README with details, results and instructions for running the code.



## ⭐ Featured Projects

Selected projects showcasing my skills in machine learning, Bayesian and multivariate statistics, financial modelling and software development.

---

![Machine Learning](./.github/badges/machine-learning.svg)
### Predicting Home Wins in La Liga

![R](./.github/badges/r.svg)
![Classification](./.github/badges/classification.svg)
![Cross-Validation](./.github/badges/cross-validation.svg)
![Random Forest](./.github/badges/random-forest.svg)
![SHAP](./.github/badges/shap.svg)

Four classifiers (decision tree, random forest, logistic regression and KNN) predicting whether the home team wins a Primera División match, built on rolling team statistics from the previous five matches. Models are tuned with leave-one-season-out cross-validation, tested on the 2024/2025 season and explained with partial dependence, ceteris paribus and SHAP.

[View project](./Machine%20learning/Projekt%20zaliczeniowy%20-%20Predykcja%20wygranej%20gospodarzy%20w%20La%20Liga/) · [Interactive HTML report](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%20zaliczeniowy%20-%20Predykcja%20wygranej%20gospodarzy%20w%20La%20Liga/Projekt-zaliczeniowy-Predykcja-wygranych-gospodarzy-w-La-Liga.html)

---

![Financial Statistics](./.github/badges/financial-statistics.svg)
### From CAPM to the Fama-French Five-Factor Model

![Python](./.github/badges/python.svg)
![pandas](./.github/badges/pandas.svg)
![statsmodels](./.github/badges/statsmodels.svg)
![Backtesting](./.github/badges/backtesting.svg)
![Fama-French Model](./.github/badges/fama-french-model.svg)

Backtest of monthly rebalanced S&P 500 portfolios selected with CAPM, Fama-French 3 and Fama-French 5 alphas over 2013–2025, using historical index membership and transaction costs. The portfolios are compared with SPY, and the models are compared with incremental F-tests, information criteria and residual diagnostics.

[View project](./Multivariate%20analysis/Projekt%20-%20CAPM%20i%20Fama-French/) · [Interactive HTML report](https://wwapp7.github.io/Graduate-projects/Multivariate%20analysis/Projekt%20-%20CAPM%20i%20Fama-French/CAPM-i-Fama-French.html)

---

![Bayesian Statistics](./.github/badges/bayesian-statistics.svg)
### Bayesian Regression with the Gibbs Sampler

![R](./.github/badges/r.svg)
![Gibbs Sampler](./.github/badges/gibbs-sampler.svg)
![MCMC](./.github/badges/mcmc.svg)
![Regression](./.github/badges/regression.svg)

Gibbs sampler written from scratch for a regression of unemployment in Polish counties with independent priors, in a homoskedastic and a heteroskedastic variant with Student's t errors. Posterior estimates, HPDI and simulated predictive distributions are compared with least squares and with a conjugate model.

[View project](./Bayesian%20methods/Projekt%203%20-%20Probnik%20Gibbsa/) · [PDF report](https://github.com/wwapp7/Graduate-projects/blob/main/Bayesian%20methods/Projekt%203%20-%20Probnik%20Gibbsa/Regresja-bayesowska-probnik-Gibbsa.pdf)

---

![Data Mining](./.github/badges/data-mining.svg)
### Customer Segmentation

![R](./.github/badges/r.svg)
![Cluster Analysis](./.github/badges/cluster-analysis.svg)
![Dimensionality Reduction](./.github/badges/dimensionality-reduction.svg)
![K-means](./.github/badges/k-means.svg)
![Gaussian Mixture Model](./.github/badges/gaussian-mixture-model.svg)

Segmentation of 600 households by their purchase behaviour, with a CLR transformation of compositional variables and PCA. Hierarchical clustering, k-means, Gaussian mixture models and DBSCAN are compared with silhouette, Calinski–Harabasz and ARI, and the segments are profiled with demographic and brand data.

[View project](./Data%20mining%20in%20business/Projekt%202%20-%20Segmentacja/) · [Interactive HTML report](https://wwapp7.github.io/Graduate-projects/Data%20mining%20in%20business/Projekt%202%20-%20Segmentacja/Segmentacja-gospodarstw-domowych.html)

---

![Market Research](./.github/badges/market-research.svg)
### Location of a New Cinema in Krakow

![R](./.github/badges/r.svg)
![Spatial Analysis](./.github/badges/spatial-analysis.svg)
![Huff Model](./.github/badges/huff-model.svg)
![Monte Carlo](./.github/badges/monte-carlo.svg)

Spatial analysis of the Krakow cinema market with an attractiveness index, real car travel times from OpenStreetMap routing and the Huff model. Eight candidate locations are ranked by expected customers, and the ranking is checked with a Monte Carlo sensitivity analysis.

[View project](./Statistical%20methods%20in%20market%20research/Projekt%201%20-%20Modele%20przestrzenne/) · [PDF report](https://github.com/wwapp7/Graduate-projects/blob/main/Statistical%20methods%20in%20market%20research/Projekt%201%20-%20Modele%20przestrzenne/Modele-przestrzenne.pdf)

---

![Software Development](./.github/badges/software-development.svg)
### Football Data Analysis App

![Python](./.github/badges/python.svg)
![Streamlit](./.github/badges/streamlit.svg)
![Object-Oriented Programming](./.github/badges/object-oriented-programming.svg)
![Unit Testing](./.github/badges/unit-testing.svg)

Object-oriented Streamlit dashboard for the top five European football leagues from 2005/06 to 2025/26, with league and team results, match statistics and simulations of betting strategies on Bet365 odds. Data are downloaded on demand, and the code is covered by unit tests run with GitHub Actions.

[View project](./Advanced%20Python%20programming/Projekt%20zaliczeniowy/) · [Live app](https://football-data-analysis-project.streamlit.app/)

---

## Contents

- [🤖 Machine Learning](#-machine-learning)
- [🎲 Bayesian Statistics](#-bayesian-statistics)
- [📊 Data Mining and Market Research](#-data-mining-and-market-research)
- [💹 Finance](#-finance)
- [💻 Software Development](#-software-development)

## 🤖 Machine Learning

| Project | Course | Description | Tech | Report |
|---|---|---|---|---|
| [k-nearest neighbors and the impact of dataset size](https://github.com/wwapp7/Graduate-projects/tree/main/Machine%20learning/Projekt%201%20-%20KNN%20i%20KKNN%20wraz%20z%20wp%C5%82ywem%20wielko%C5%9Bci%20zbioru%20danych) | Machine learning | KNN and weighted KKNN for stroke prediction, with the effect of the number of neighbours and of the dataset size on sensitivity and specificity | ![R](./.github/badges/r.svg) ![R Markdown](./.github/badges/r-markdown.svg) | [HTML](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%201%20-%20KNN%20i%20KKNN%20wraz%20z%20wp%C5%82ywem%20wielko%C5%9Bci%20zbioru%20danych/Projekt-1-KNN-i-KKNN-wraz-z-wplywem-wielkosci-zbioru-danych.html) |
| [Logistic regression and naive Bayes](https://github.com/wwapp7/Graduate-projects/tree/main/Machine%20learning/Projekt%202%20-%20Regresja%20logistyczna%20i%20naiwny%20klasyfikator%20Bayesa) | Machine learning | Two probabilistic classifiers compared with ROC curves and AUC, with the effect of outliers and of the classification threshold | ![R](./.github/badges/r.svg) ![R Markdown](./.github/badges/r-markdown.svg) | [HTML](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%202%20-%20Regresja%20logistyczna%20i%20naiwny%20klasyfikator%20Bayesa/Projekt-2-Regresja-logistyczna-i-naiwny-klasyfikator-Bayesa.html) |
| [Missing data imputation](https://github.com/wwapp7/Graduate-projects/tree/main/Machine%20learning/Projekt%203%20-%20Imputacja%20danych) | Machine learning | Mean, median, KNN and proportional imputation compared by their effect on the data and on KNN and logistic regression classifiers | ![R](./.github/badges/r.svg) ![R Markdown](./.github/badges/r-markdown.svg) | [HTML](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%203%20-%20Imputacja%20danych/Projekt-3-Imputacja-danych.html) |
| [Decision trees and bagging](https://github.com/wwapp7/Graduate-projects/tree/main/Machine%20learning/Projekt%204%20-%20Drzewa%20decyzyjne%20i%20bagging) | Machine learning | Decision trees with Gini and entropy splits and bagged ensembles, tuned and compared on an imbalanced medical dataset | ![R](./.github/badges/r.svg) ![R Markdown](./.github/badges/r-markdown.svg) | [HTML](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%204%20-%20Drzewa%20decyzyjne%20i%20bagging/Projekt-4-Drzewa-decyzyjne-i-bagging.html) |
| [Tree-based ensembles](https://github.com/wwapp7/Graduate-projects/tree/main/Machine%20learning/Projekt%205%20-%20Modele%20drzewiaste) | Machine learning | Random forest and gradient boosting (GBM) with hyperparameter tuning and variable importance, compared with a single tree and bagging | ![R](./.github/badges/r.svg) ![R Markdown](./.github/badges/r-markdown.svg) | [HTML](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%205%20-%20Modele%20drzewiaste/Projekt-5-Modele-drzewiaste.html) |
| [Support vector machines](https://github.com/wwapp7/Graduate-projects/tree/main/Machine%20learning/Projekt%206%20-%20Maszyny%20wektor%C3%B3w%20no%C5%9Bnych) | Machine learning | SVM with linear, polynomial and radial kernels, tuned and compared with KNN | ![R](./.github/badges/r.svg) ![R Markdown](./.github/badges/r-markdown.svg) | [HTML](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%206%20-%20Maszyny%20wektor%C3%B3w%20no%C5%9Bnych/Projekt-6-Maszyny-wektorow-nosnych.html) |
| [Class imbalance and sampling methods](https://github.com/wwapp7/Graduate-projects/tree/main/Machine%20learning/Projekt%207%20-%20Por%C3%B3wnanie%20metod%20resamplingu) | Machine learning | Effect of class imbalance on KNN, and undersampling and oversampling compared as remedies | ![R](./.github/badges/r.svg) ![R Markdown](./.github/badges/r-markdown.svg) | [HTML](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%207%20-%20Por%C3%B3wnanie%20metod%20resamplingu/Projekt-7-Porownanie-metod-resamplingu.html) |
| [Predicting home wins in La Liga](https://github.com/wwapp7/Graduate-projects/tree/main/Machine%20learning/Projekt%20zaliczeniowy%20-%20Predykcja%20wygranej%20gospodarzy%20w%20La%20Liga) | Machine learning | Decision tree, random forest, logistic regression and KNN with leave-one-season-out validation, explained with PDP, ceteris paribus and SHAP | ![R](./.github/badges/r.svg) ![R Markdown](./.github/badges/r-markdown.svg) ![DALEX](./.github/badges/dalex.svg) | [HTML](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%20zaliczeniowy%20-%20Predykcja%20wygranej%20gospodarzy%20w%20La%20Liga/Projekt-zaliczeniowy-Predykcja-wygranych-gospodarzy-w-La-Liga.html) |

## 🎲 Bayesian Statistics

| Project | Course | Description | Tech | Report |
|---|---|---|---|---|
| [Bayesian estimation of a proportion](https://github.com/wwapp7/Graduate-projects/tree/main/Bayesian%20methods/Projekt%201%20-%20Estymacja%20proporcji) | Bayesian methods | Sequential updating of a discrete prior and a conjugate Beta prior on two student surveys, compared with maximum likelihood | ![R](./.github/badges/r.svg) ![R Markdown](./.github/badges/r-markdown.svg) | [PDF](https://github.com/wwapp7/Graduate-projects/blob/main/Bayesian%20methods/Projekt%201%20-%20Estymacja%20proporcji/Estymacja-proporcji.pdf) |
| [Bayesian regression with a conjugate prior](https://github.com/wwapp7/Graduate-projects/tree/main/Bayesian%20methods/Projekt%202%20-%20Regresja%20z%20rozkladem%20sprzezonym) | Bayesian methods | Normal–inverse-Gamma regression of county unemployment with a prior from earlier data, predictive distributions, Savage–Dickey ratios and Bayes factors | ![R](./.github/badges/r.svg) ![R Markdown](./.github/badges/r-markdown.svg) | [PDF](https://github.com/wwapp7/Graduate-projects/blob/main/Bayesian%20methods/Projekt%202%20-%20Regresja%20z%20rozkladem%20sprzezonym/Regresja-bayesowska-rozklad-sprzezony.pdf) |
| [Bayesian regression with the Gibbs sampler](https://github.com/wwapp7/Graduate-projects/tree/main/Bayesian%20methods/Projekt%203%20-%20Probnik%20Gibbsa) | Bayesian methods | Gibbs sampler written from scratch for independent priors, with homoskedastic and heteroskedastic Student's t errors | ![R](./.github/badges/r.svg) ![R Markdown](./.github/badges/r-markdown.svg) | [PDF](https://github.com/wwapp7/Graduate-projects/blob/main/Bayesian%20methods/Projekt%203%20-%20Probnik%20Gibbsa/Regresja-bayesowska-probnik-Gibbsa.pdf) |
| [Change in the variance of Brent crude oil returns](https://github.com/wwapp7/Graduate-projects/tree/main/Bayesian%20methods/Projekt%204%20-%20Zmiana%20wariancji%20cen%20ropy) | Bayesian methods | Student's t model of the scale before and after the invasion of Ukraine, and a change-point model with an estimated date | ![R](./.github/badges/r.svg) ![R Markdown](./.github/badges/r-markdown.svg) ![brms](./.github/badges/brms.svg) | [PDF](https://github.com/wwapp7/Graduate-projects/blob/main/Bayesian%20methods/Projekt%204%20-%20Zmiana%20wariancji%20cen%20ropy/Zmiana-wariancji-cen-ropy.pdf) |

## 📊 Data Mining and Market Research

| Project | Course | Description | Tech | Report |
|---|---|---|---|---|
| [Forecasting monthly retail turnover](https://github.com/wwapp7/Graduate-projects/tree/main/Data%20mining%20in%20business/Projekt%201%20-%20Prognozowanie) | Data mining in business | STL decomposition, Box-Cox transformation and classical, exponential smoothing, ARIMA and neural network forecasts (Holt-Winters, ETS, Theta, NNETAR and others) compared on a hold-out period | ![R](./.github/badges/r.svg) ![R Markdown](./.github/badges/r-markdown.svg) ![fable](./.github/badges/fable.svg) | [HTML](https://wwapp7.github.io/Graduate-projects/Data%20mining%20in%20business/Projekt%201%20-%20Prognozowanie/Prognozowanie-szeregow-czasowych.html) |
| [Customer segmentation](https://github.com/wwapp7/Graduate-projects/tree/main/Data%20mining%20in%20business/Projekt%202%20-%20Segmentacja) | Data mining in business | CLR transformation and PCA of purchase behaviour, then hierarchical clustering, k-means, GMM and DBSCAN compared and profiled | ![R](./.github/badges/r.svg) ![R Markdown](./.github/badges/r-markdown.svg) | [HTML](https://wwapp7.github.io/Graduate-projects/Data%20mining%20in%20business/Projekt%202%20-%20Segmentacja/Segmentacja-gospodarstw-domowych.html) |
| [Location of a new cinema in Krakow](https://github.com/wwapp7/Graduate-projects/tree/main/Statistical%20methods%20in%20market%20research/Projekt%201%20-%20Modele%20przestrzenne) | Statistical methods in market research | Attractiveness index, OSRM car travel times and the Huff model for eight candidate locations, with Monte Carlo sensitivity analysis | ![R](./.github/badges/r.svg) ![R Markdown](./.github/badges/r-markdown.svg) ![sf](./.github/badges/sf.svg) | [PDF](https://github.com/wwapp7/Graduate-projects/blob/main/Statistical%20methods%20in%20market%20research/Projekt%201%20-%20Modele%20przestrzenne/Modele-przestrzenne.pdf) |
| [Conjoint analysis of video game preferences](https://github.com/wwapp7/Graduate-projects/tree/main/Statistical%20methods%20in%20market%20research/Projekt%202%20-%20Analiza%20conjoint) | Statistical methods in market research | Own survey with an orthogonal design, part-worth utilities, k-means segmentation of respondents and BTL, maximum utility and logit share simulation | ![R](./.github/badges/r.svg) ![R Markdown](./.github/badges/r-markdown.svg) | [PDF](https://github.com/wwapp7/Graduate-projects/blob/main/Statistical%20methods%20in%20market%20research/Projekt%202%20-%20Analiza%20conjoint/Analiza-preferencji-specyfikacji-gier.pdf) |

## 💹 Finance

| Project | Course | Description | Tech | Report |
|---|---|---|---|---|
| [From CAPM to the Fama-French five-factor model](https://github.com/wwapp7/Graduate-projects/tree/main/Multivariate%20analysis/Projekt%20-%20CAPM%20i%20Fama-French) | Multivariate analysis | Backtest of S&P 500 portfolios selected with CAPM, FF3 and FF5 information ratios, compared with SPY, and a comparison of the three models with F-tests, VIF and residual diagnostics | ![Python](./.github/badges/python.svg) ![pandas](./.github/badges/pandas.svg) ![statsmodels](./.github/badges/statsmodels.svg) ![R Markdown](./.github/badges/r-markdown.svg) | [HTML](https://wwapp7.github.io/Graduate-projects/Multivariate%20analysis/Projekt%20-%20CAPM%20i%20Fama-French/CAPM-i-Fama-French.html) |

## 💻 Software Development

| Project | Course | Description | Tech | Report |
|---|---|---|---|---|
| [Football data analysis app](https://github.com/wwapp7/Graduate-projects/tree/main/Advanced%20Python%20programming/Projekt%20zaliczeniowy) | Advanced Python programming | Object-oriented Streamlit dashboard for the top five European leagues: results, match statistics and betting strategy simulations on Bet365 odds, with 16 unit tests | ![Python](./.github/badges/python.svg) ![pandas](./.github/badges/pandas.svg) ![Streamlit](./.github/badges/streamlit.svg) ![Altair](./.github/badges/altair.svg) | [Live app](https://football-data-analysis-project.streamlit.app/) |

## Tech stack

| Area | Tools |
|---|---|
| Languages | R, Python |
| Statistics and reports | R Markdown (HTML with `rmdformats`, PDF with XeLaTeX and the Eisvogel template), `reticulate`, ggplot2, kableExtra |
| Machine learning | caret, class, kknn, e1071, rpart, randomForest, gbm, pROC, DALEX |
| Bayesian statistics | brms, mcp, rjags, HDInterval |
| Time series, clustering and market research | fable, feasts, factoextra, mclust, dbscan, conjoint, sf, osrm |
| Python | pandas, statsmodels, yfinance, matplotlib, Streamlit, Altair, pytest |

## Notes

- Reports are written in **Polish**. READMEs are in English.
- **HTML** reports open directly in the browser through GitHub Pages. **PDF** reports are stored in the project folders.
- Data sources include Statistics Poland (GUS BDL), the Australian Bureau of Statistics, Yahoo Finance, the Kenneth R. French Data Library, OpenStreetMap, Football-Data and surveys prepared by the authors.
- The football data analysis app includes unit tests run automatically with **GitHub Actions**. Its interface is in Polish.

## Project Refinement

Before publication on GitHub, the projects were reviewed and refined to improve their methodological accuracy, analytical quality and presentation. These improvements incorporate feedback received from course instructors, as well as insights gained through continuous learning and the development of my skills in data analysis, visualisation and reproducible reporting.

## Licensing and Data Sources

The projects in this repository are provided for academic,
educational and portfolio purposes.

Copyright in the original source code and reports remains
with the respective rights holders. Co-authors of group
projects are acknowledged in the individual project READMEs.

Unless explicitly stated otherwise, no open-source license
is granted for the original code or reports.

Third-party datasets, libraries, templates and other
external resources remain subject to their respective
licenses and terms of use. Their original sources are
acknowledged in the relevant project documentation.

### Data Availability

Datasets available under appropriate open-data licenses
are included in the repository with corresponding source
references and license information.

Where redistribution rights are restricted or cannot be
confirmed, original datasets are not included. Instead,
instructions for obtaining and preparing the required
data are provided in the individual project directories.

Results and outputs generated by the projects are
identified separately from third-party data.

## Author

Wiktor Wójcik (some projects were team work – co-authors are listed in each project's README)
