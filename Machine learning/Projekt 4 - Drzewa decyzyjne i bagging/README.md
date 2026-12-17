# Project 4: Machine Learning – decision trees and bagging

[View the full interactive HTML report](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%204%20-%20Drzewa%20decyzyjne%20i%20bagging/Projekt-4-Drzewa-decyzyjne-i-bagging.html)

A project for the *Machine Learning* course. It builds **decision tree** classifiers and their extension, **bagging**. It examines how their parameters affect classification quality and compares the two approaches.

## Data

The project uses the **stroke** dataset (Stroke Prediction Dataset). It contains information about patients' health factors, such as age, BMI, average glucose level, hypertension, heart disease and smoking status. The target variable `stroke` indicates whether the person has had a stroke. In this version of the dataset the classes are perfectly balanced (1:1).

## Project scope

1. **Data preparation**
   - imputation of missing values in `avg_glucose_level`, `bmi`, `heart_disease` and `work_type` with KNN (`VIM::kNN`), after standardizing the variables,
   - descriptive statistics and distributions of the numeric, binary and categorical variables,
   - an 80/20 split into training and test sets.

2. **Decision trees** (`rpart`)
   - split criterion: **Gini index** or **entropy**,
   - maximum tree depth `maxdepth = 1, 3, 5, 7, 10`,
   - a visualization of the best tree (`rattle::fancyRpartPlot`) with its interpretation.

3. **Bagging** (`randomForest` with all variables tried at each split)
   - number of trees `ntree = 10, 25, 50, 100`,
   - share of the training data drawn for each tree: `0.5, 0.7, 0.9, 1.0`.

4. **Evaluation and comparison**
   - **accuracy, sensitivity and specificity** on the training and test sets,
   - selection of the best model of each type by test-set sensitivity, the key measure for detecting stroke,
   - plots showing how each parameter affects the measures,
   - comparison of average results of both methods,
   - a summary of the strengths and weaknesses of each method.

## Key findings

- The best **decision tree** (depth 1, entropy) uses a single split on **age** (under or over 56). Older people are much more likely to have had a stroke.
- Deeper trees raised specificity but lowered sensitivity.
- The best **bagging** model (10 trees, 90% of the data) reached 90% sensitivity. In general, more trees and a larger share of data improved the results on the test set.
- On the training set, bagging was almost perfect (about 0.97–0.98 on every measure), which points to overfitting.
- On the test set, simple decision trees did slightly better than bagging on average: 0.867 sensitivity vs 0.839, with similar accuracy (about 0.75).

## Technologies

R, R Markdown and the packages: `dplyr`, `tidyr`, `ggplot2`, `caret`, `rpart`, `rattle`, `randomForest`, `e1071`, `VIM`, `naniar`, `knitr`, `kableExtra`, `rmdformats`, `svglite`.

## Authors

Wiktor Wójcik
