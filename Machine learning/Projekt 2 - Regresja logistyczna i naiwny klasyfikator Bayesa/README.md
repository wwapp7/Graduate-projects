# Project 2: Machine Learning – logistic regression and naive Bayes, and the impact of outliers

[View the full interactive HTML report](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%202%20-%20Regresja%20logistyczna%20i%20naiwny%20klasyfikator%20Bayesa/Projekt-2-Regresja-logistyczna-i-naiwny-klasyfikator-Bayesa.html)

A project for the *Machine Learning* course. It builds two probabilistic classifiers, **logistic regression** and the **Gaussian naive Bayes classifier**. It examines how **outliers** and the **classification threshold** affect their results, and compares the models with **ROC curves and AUC**.

## Data

The project uses the **stroke** dataset (Stroke Prediction Dataset). It contains information about patients' health factors, such as age, BMI, average glucose level, hypertension, heart disease and smoking status. The target variable `stroke` indicates whether the person has had a stroke. The positive class makes up only about 5% of the observations, so the dataset is highly imbalanced.

## Project scope

1. **Data preparation**
   - detection of outliers in `bmi` and `avg_glucose_level` with box plots,
   - two variants of the data: original, and with outliers capped at the box plot whiskers (1.5 × IQR),
   - imputation of missing `bmi` values with KNN (`VIM::kNN`), after standardizing the variables,
   - one-hot encoding, with one reference level dropped per categorical variable to avoid collinearity,
   - a stratified 80/20 split into training and test sets.

2. **Logistic regression** (`glm`)
   - model coefficients for both data variants,
   - **accuracy, specificity and sensitivity** for thresholds `0.5, 0.7, 0.8, 0.9`,
   - interpretation of the coefficients as odds ratios.

3. **Naive Bayes** (`e1071::naiveBayes`)
   - a check of the normality assumption with the Shapiro–Wilk test,
   - the same measures and thresholds as for logistic regression.

4. **Comparison**
   - plots of the measures depending on the threshold, model and data variant,
   - **ROC curves and AUC** (`pROC`) on the training and test sets,
   - answers to theoretical questions about both methods.

## Key findings

- Capping outliers had only a marginal effect on the coefficients and on the quality measures.
- The numeric variables were not normally distributed within the classes, so the naive Bayes assumption was not met. The model still gave useful results.
- The most important significant predictors of stroke in logistic regression were **age** (about +7.5% odds per year), **average glucose level** and **hypertension** (about +68% odds).
- The ROC curves of both models were very similar. AUC was about 0.8 for both, with a slight advantage for logistic regression.

## Technologies

R, R Markdown and the packages: `dplyr`, `tidyr`, `stringr`, `ggplot2`, `patchwork`, `caret`, `e1071`, `broom`, `pROC`, `VIM`, `naniar`, `knitr`, `kableExtra`, `rmdformats`, `svglite`.

## Authors

Wiktor Wójcik
