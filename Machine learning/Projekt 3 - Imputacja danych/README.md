# Project 3: Machine Learning – missing data imputation and its impact on classification

[View the full interactive HTML report](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%203%20-%20Imputacja%20danych/Projekt-3-Imputacja-danych.html)

A project for the *Machine Learning* course. It compares methods of filling in missing values for numeric and non-numeric variables. It then checks how the choice of method affects the quality of two classifiers: **k-nearest neighbors (KNN)** and **logistic regression**.

## Data

The project uses two medical datasets:

- **stroke** (Stroke Prediction Dataset) – patients' health factors, such as age, BMI, average glucose level, hypertension, heart disease and smoking status. The target variable `stroke` indicates whether the person has had a stroke. Missing values occur in `avg_glucose_level`, `bmi`, `heart_disease` and `work_type`.
- **heart** (Heart Failure Prediction Dataset) – clinical measurements, such as age, cholesterol, resting blood pressure, maximum heart rate, chest pain type and ECG results. The target variable `HeartDisease` indicates whether the person has heart disease. Missing values occur in `Age`, `Cholesterol`, `Oldpeak`, `ExerciseAngina` and `RestingECG`.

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

## Key findings

- All numeric imputation methods changed the descriptive statistics only marginally. The shape of the distributions stayed the same.
- For binary variables, both non-numeric methods gave almost identical results. For variables with many levels, the results differed noticeably. For example, KNN favored `Self-employed` in `work_type` and `ST` in `RestingECG`.
- **stroke:** both models worked best with mean imputation for numeric variables and KNN for non-numeric ones. KNN reached sensitivity above 0.9. For the KNN model, proportional sampling of categories gave clearly worse results.
- **heart:** all combinations gave high results. Logistic regression with KNN for numeric variables and proportional sampling for categories exceeded 0.9 on almost every measure. Mean imputation of numeric variables performed worst.

## Technologies

R, R Markdown and the packages: `dplyr`, `tidyr`, `ggplot2`, `patchwork`, `reshape2`, `caret`, `class`, `VIM`, `naniar`, `e1071`, `knitr`, `kableExtra`, `rmdformats`, `svglite`.

## Authors

Wiktor Wójcik
