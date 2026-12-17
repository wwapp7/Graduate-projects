# Project 7: Machine Learning – the impact of class imbalance and sampling methods on the KNN algorithm

[View the full interactive HTML report](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%207%20-%20Poro%CC%81wnanie%20metod%20resamplingu/Projekt-7-Porownanie-metod-resamplingu.html)

A project for the *Machine Learning* course. It examines how class imbalance affects classification quality with the **k-nearest neighbors (KNN)** algorithm. It also compares two methods that reduce this problem: **undersampling** and **oversampling**.

## Data

The project uses the **stroke** dataset (Stroke Prediction Dataset). It contains information about patients' health factors, such as age, BMI, average glucose level, hypertension, heart disease and smoking status. The target variable `stroke` indicates whether the person has had a stroke. The positive class makes up only about 5% of the observations, so the dataset is highly imbalanced.

## Project scope

1. **Data preparation**
   - imputation of missing values in the `bmi` variable with KNN (`VIM::kNN`), after standardizing the variables,
   - descriptive statistics and distributions of the numeric, binary and categorical variables,
   - one-hot encoding of the categorical variables.

2. **Comparison of sampling methods**
   - KNN models for `k = 3, 5, 7, 9`, trained without sampling, with undersampling (`caret::downSample`) and with oversampling (`caret::upSample`),
   - evaluation on the training and test sets (80/20 split) using **accuracy, sensitivity and specificity**.

3. **Impact of the degree of imbalance**
   - simulated datasets with a positive class share of 10%, 20%, 30% and 40%,
   - the sampling method comparison repeated for each of these proportions.

## Key findings

- Without balancing, the model achieves high accuracy and specificity, but its sensitivity is close to zero, so it almost never detects strokes.
- **Undersampling** gave the highest and most stable sensitivity (about 80% on the test set) at the cost of a small drop in accuracy. It proved to be the best approach for predicting stroke.
- With **oversampling**, sensitivity increased with the number of neighbors, while accuracy and specificity decreased.
- The larger the share of the positive class, the higher the sensitivity for every method. In most cases this came at the cost of specificity.

## Technologies

R, R Markdown and the packages: `dplyr`, `tidyr`, `ggplot2`, `caret`, `class`, `VIM`, `naniar`, `e1071`, `knitr`, `kableExtra`, `rmdformats`, `svglite`.

## Author

Wiktor Wójcik
