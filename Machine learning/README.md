![R Markdown](../.github/badges/r-markdown.svg)
![Machine Learning](../.github/badges/machine-learning.svg)
![Classification](../.github/badges/classification.svg)
![K-Nearest Neighbors](../.github/badges/k-nearest-neighbors.svg)
![Logistic Regression](../.github/badges/logistic-regression.svg)
![Random Forest](../.github/badges/random-forest.svg)
![Support Vector Machines](../.github/badges/support-vector-machines.svg)

# Machine learning

Projects completed for the *Machine learning* course. Each project is an R Markdown report that walks through data preparation, model training, evaluation and conclusions. The rendered reports are interactive HTML pages with a light and dark mode, published with GitHub Pages.

The reports are written in Polish.

## Projects

| # | Project | Methods | Authors | Report |
|---|---------|---------|---------|--------|
| 1 | [k-nearest neighbors and the impact of dataset size](./Projekt%201%20-%20KNN%20i%20KKNN%20wraz%20z%20wp%C5%82ywem%20wielko%C5%9Bci%20zbioru%20danych/) | KNN, weighted KKNN | W. Wójcik | [HTML](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%201%20-%20KNN%20i%20KKNN%20wraz%20z%20wp%C5%82ywem%20wielko%C5%9Bci%20zbioru%20danych/Projekt-1-KNN-i-KKNN-wraz-z-wplywem-wielkosci-zbioru-danych.html) |
| 2 | [Logistic regression and naive Bayes, and the impact of outliers](./Projekt%202%20-%20Regresja%20logistyczna%20i%20naiwny%20klasyfikator%20Bayesa/) | logistic regression, Gaussian naive Bayes, ROC/AUC | W. Wójcik | [HTML](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%202%20-%20Regresja%20logistyczna%20i%20naiwny%20klasyfikator%20Bayesa/Projekt-2-Regresja-logistyczna-i-naiwny-klasyfikator-Bayesa.html) |
| 3 | [Missing data imputation and its impact on classification](./Projekt%203%20-%20Imputacja%20danych/) | mean / median / KNN / proportional imputation, KNN, logistic regression | W. Wójcik | [HTML](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%203%20-%20Imputacja%20danych/Projekt-3-Imputacja-danych.html) |
| 4 | [Decision trees and bagging](./Projekt%204%20-%20Drzewa%20decyzyjne%20i%20bagging/) | decision trees (Gini, entropy), bagging | W. Wójcik | [HTML](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%204%20-%20Drzewa%20decyzyjne%20i%20bagging/Projekt-4-Drzewa-decyzyjne-i-bagging.html) |
| 5 | [Tree-based ensembles](./Projekt%205%20-%20Modele%20drzewiaste/) | random forest, gradient boosting (GBM) | W. Wójcik | [HTML](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%205%20-%20Modele%20drzewiaste/Projekt-5-Modele-drzewiaste.html) |
| 6 | [Support vector machines with different kernels](./Projekt%206%20-%20Maszyny%20wektor%C3%B3w%20no%C5%9Bnych/) | SVM (linear, polynomial, radial), comparison with KNN | W. Wójcik | [HTML](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%206%20-%20Maszyny%20wektor%C3%B3w%20no%C5%9Bnych/Projekt-6-Maszyny-wektorow-nosnych.html) |
| 7 | [Class imbalance and sampling methods](./Projekt%207%20-%20Por%C3%B3wnanie%20metod%20resamplingu/) | KNN, undersampling, oversampling | W. Wójcik | [HTML](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%207%20-%20Por%C3%B3wnanie%20metod%20resamplingu/Projekt-7-Porownanie-metod-resamplingu.html) |
| Final | [Predicting home wins in La Liga](./Projekt%20zaliczeniowy%20-%20Predykcja%20wygranej%20gospodarzy%20w%20La%20Liga/) | decision tree, random forest, logistic regression, KNN, PDP, ceteris paribus, SHAP | W. Kantor, W. Wójcik | [HTML](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%20zaliczeniowy%20-%20Predykcja%20wygranej%20gospodarzy%20w%20La%20Liga/Projekt-zaliczeniowy-Predykcja-wygranych-gospodarzy-w-La-Liga.html) |

Each project folder has its own `README.md` with a detailed description, key findings, data sources and instructions for running the report.

## Overview

**Projects 1–7** use medical data, mainly the **Stroke Prediction Dataset**, where the task is to predict whether a patient has had a stroke. Project 3 also uses the **Heart Failure Prediction Dataset**. Because missing a stroke is the costliest error, **sensitivity** is treated as the key quality measure. Together, the projects cover:

- data preparation: outlier handling, missing data imputation (including KNN imputation), standardization and one-hot encoding,
- classic classifiers: KNN, logistic regression, naive Bayes, decision trees and SVM,
- ensemble methods: bagging, random forest and boosting,
- hyperparameter tuning and its effect on accuracy, sensitivity and specificity,
- class imbalance and resampling methods.

**The final project** uses football data from the Spanish **Primera División** (seasons 2019/2020 – 2024/2025). It includes feature engineering of rolling team statistics, season-based cross-validation, a comparison of four models tuned by F1 score, and an interpretation of the best model with explainable AI methods (`DALEX`, `ingredients`).

## Data Sources and Licensing

| Data | Used in | Source | Included |
|---|---|---|---|
| `stroke.csv` | Projects 1, 2, 7 | [Stroke Prediction Dataset](https://www.kaggle.com/datasets/fedesoriano/stroke-prediction-dataset) (fedesoriano, Kaggle) | No – conversion script in the project READMEs |
| `zaj3_Stroke.csv` | Projects 3–6 | Stroke Prediction Dataset, version with missing values prepared by the course instructor | No – not publicly available |
| `zaj3_Heart.csv` | Project 3 | [Heart Failure Prediction Dataset](https://www.kaggle.com/datasets/fedesoriano/heart-failure-prediction) (fedesoriano, Kaggle), version with missing values prepared by the course instructor | No – not publicly available |
| `Dane_Wojcik_Kantor.xlsx` | Final project | [Football-Data](https://www.football-data.co.uk/spainm.php) match statistics and manually collected league positions | No – structure described in the project README |

The datasets are not redistributed within this repository due to unconfirmed redistribution rights. All results are presented in the rendered HTML reports.

## Folder structure

```
Machine learning/
├── README.md
├── Projekt 1 - .../
│   ├── *.Rmd          # source code of the report
│   ├── *.html         # rendered report
│   └── README.md      # project description
├── ...
└── Projekt zaliczeniowy - .../
```

## Technologies

- **R** and **R Markdown**, reports rendered with `rmdformats::downcute` (light and dark mode)
- data processing: `dplyr`, `tidyr`, `stringr`, `reshape2`, `readxl`
- visualization: `ggplot2`, `patchwork`, `svglite`, `knitr`, `kableExtra`
- missing data: `naniar`, `VIM`
- modeling: `caret`, `class`, `kknn`, `e1071`, `rpart`, `rattle`, `randomForest`, `gbm`, `pROC`, `broom`
- model interpretation: `DALEX`, `ingredients`

## Course

Machine learning (Uczenie maszynowe), AGH University of Krakow, Faculty of Management, October 2025 – January 2026

## Authors

Wiktor Wójcik (the final project was co-authored with Wojciech Kantor)
