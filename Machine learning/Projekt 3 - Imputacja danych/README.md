![R Markdown](../../.github/badges/r-markdown.svg) ![Machine Learning](../../.github/badges/machine-learning.svg) ![Missing Data Imputation](../../.github/badges/missing-data-imputation.svg) ![Classification](../../.github/badges/classification.svg) ![K-Nearest Neighbors](../../.github/badges/k-nearest-neighbors.svg) ![Logistic Regression](../../.github/badges/logistic-regression.svg)

# Project 3: Missing data imputation and its impact on classification

[View the full interactive HTML report](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%203%20-%20Imputacja%20danych/Projekt-3-Imputacja-danych.html)

A machine learning project in R Markdown. It compares methods of filling in missing values for numeric and non-numeric variables. It then checks how the choice of method affects the quality of two classifiers: **k-nearest neighbors (KNN)** and **logistic regression**.

The report is written in Polish.

## Key findings

- All numeric imputation methods changed the descriptive statistics only marginally. The shape of the distributions stayed the same.
- For binary variables, both non-numeric methods gave almost identical results. For variables with many levels, the results differed noticeably. For example, KNN favored `Self-employed` in `work_type` and `ST` in `RestingECG`.
- **stroke:** both models worked best with mean imputation for numeric variables and KNN for non-numeric ones. KNN reached sensitivity above 0.9. For the KNN model, proportional sampling of categories gave clearly worse results.
- **heart:** all combinations gave high results. Logistic regression with KNN for numeric variables and proportional sampling for categories exceeded 0.9 on almost every measure. Mean imputation of numeric variables performed worst.

> **Methodological note:** Following the course guidelines, the training and test sets were standardized separately. In practice, the test set should be scaled with the training-set parameters, as in the [final project](../Projekt%20zaliczeniowy%20-%20Predykcja%20wygranej%20gospodarzy%20w%20La%20Liga/).

## Project scope

1. **Exploratory analysis**
   - descriptive statistics of the numeric variables,
   - distributions and class shares of the binary and categorical variables,
   - identification of missing values in both datasets.

2. **Imputation of numeric variables**
   - **mean**, **median** and **KNN** (`VIM::kNN`, `k = 5`, after standardization),
   - heatmaps of changes in descriptive statistics compared with the original data.

3. **Imputation of non-numeric variables**
   - **proportional sampling**, where missing values are drawn according to each class's share,
   - **KNN** (`k = 5`),
   - tables showing how class counts and shares changed.

4. **Models**
   - six datasets per source (3 numeric methods × 2 non-numeric methods), one-hot encoded,
   - **KNN** (`class::knn`, `k = 5`) and **logistic regression** (`glm`) trained on each combination (80/20 split),
   - evaluation with **accuracy, sensitivity and specificity**, plus comparison plots.

## Data Sources and Licensing

The project uses two medical datasets prepared by the course instructor:

| File | Source | Observations | Target | Variables with missing values |
|---|---|---|---|---|
| `zaj3_Stroke.csv` | [Stroke Prediction Dataset](https://www.kaggle.com/datasets/fedesoriano/stroke-prediction-dataset) (fedesoriano, Kaggle) | 400 (200 / 200) | `stroke` | `avg_glucose_level`, `bmi`, `heart_disease`, `work_type` |
| `zaj3_Heart.csv` | [Heart Failure Prediction Dataset](https://www.kaggle.com/datasets/fedesoriano/heart-failure-prediction) (fedesoriano, Kaggle) | 818 (410 / 408) | `HeartDisease` | `Age`, `Cholesterol`, `Oldpeak`, `ExerciseAngina`, `RestingECG` |

- **stroke** – patients' health factors, such as age, BMI, average glucose level, hypertension, heart disease and smoking status.
- **heart** – clinical measurements, such as age, cholesterol, resting blood pressure, maximum heart rate, chest pain type and ECG results.

Both files are versions of the public datasets with missing values introduced by the course instructor. They were provided for the course and are not publicly available, so they are not included in the repository. All results are presented in the rendered HTML report.

**Attribution:** fedesoriano, Stroke Prediction Dataset and Heart Failure Prediction Dataset, Kaggle;
versions with missing values prepared by the course instructor.
Own calculations and visualisations based on these data.

## Running the report

Install the required packages:

```r
install.packages(c("caret", "class", "dplyr", "e1071", "ggplot2", "kableExtra",
                   "knitr", "naniar", "patchwork", "reshape2", "rmarkdown",
                   "rmdformats", "svglite", "tidyr", "VIM"))
```

The report requires the instructor's data files, which are not publicly available (see [Data Sources and Licensing](#data-sources-and-licensing)). With the files placed next to the `.Rmd` file, open `Projekt-3-Imputacja-danych.Rmd` in RStudio and click **Knit**, or run:

```r
rmarkdown::render("Projekt-3-Imputacja-danych.Rmd")
```

The rendered report is an HTML page with a light and dark mode, collapsible code and a table of contents.

## Course

Machine learning (Uczenie maszynowe), AGH University of Krakow, Faculty of Management, October 2025

## Author

Wiktor Wójcik
