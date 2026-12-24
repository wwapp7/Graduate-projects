![R Markdown](../../.github/badges/r-markdown.svg) ![Machine Learning](../../.github/badges/machine-learning.svg) ![Classification](../../.github/badges/classification.svg) ![Decision Trees](../../.github/badges/decision-trees.svg) ![Bagging](../../.github/badges/bagging.svg)

# Project 4: Decision trees and bagging

[View the full interactive HTML report](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%204%20-%20Drzewa%20decyzyjne%20i%20bagging/Projekt-4-Drzewa-decyzyjne-i-bagging.html)

A machine learning project in R Markdown. It builds **decision tree** classifiers and their extension, **bagging**. It examines how their parameters affect classification quality and compares the two approaches.

The report is written in Polish.

## Key findings

- The best **decision tree** (depth 1, entropy) uses a single split on **age** (under or over 56). Older people are much more likely to have had a stroke.
- Deeper trees raised specificity but lowered sensitivity.
- The best **bagging** model (10 trees, 90% of the data) reached 90% sensitivity. In general, more trees and a larger share of data improved the results on the test set.
- On the training set, bagging was almost perfect (about 0.97–0.98 on every measure), which points to overfitting.
- On the test set, simple decision trees did slightly better than bagging on average: 0.867 sensitivity vs 0.839, with similar accuracy (about 0.75).

> **Methodological note:** Following the course guidelines, hyperparameters were compared directly on the test set, so the best reported scores are likely optimistic. The [final project](../Projekt%20zaliczeniowy%20-%20Predykcja%20wygranej%20gospodarzy%20w%20La%20Liga/) uses cross-validation and a separate test season instead.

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

## Data Sources and Licensing

The project uses `zaj3_Stroke.csv`, a version of the [Stroke Prediction Dataset](https://www.kaggle.com/datasets/fedesoriano/stroke-prediction-dataset) (fedesoriano, Kaggle) prepared by the course instructor.

- **Observations:** 400 patients
- **Target variable:** `stroke`, with perfectly balanced classes (200 / 200)
- **Missing values:** introduced in `avg_glucose_level`, `bmi`, `heart_disease` and `work_type`

The dataset contains information about patients' health factors, such as age, BMI, average glucose level, hypertension, heart disease and smoking status.

The file was provided for the course and is not publicly available, so it is not included in the repository. All results are presented in the rendered HTML report.

**Attribution:** fedesoriano, Stroke Prediction Dataset, Kaggle;
version with missing values prepared by the course instructor.
Own calculations and visualisations based on these data.

## Running the report

Install the required packages:

```r
install.packages(c("caret", "dplyr", "e1071", "ggplot2", "kableExtra", "knitr",
                   "naniar", "randomForest", "rattle", "rmarkdown", "rmdformats",
                   "rpart", "svglite", "tidyr", "VIM"))
```

The report requires the instructor's data files, which are not publicly available (see [Data Sources and Licensing](#data-sources-and-licensing)). With the files placed next to the `.Rmd` file, open `Projekt-4-Drzewa-decyzyjne-i-bagging.Rmd` in RStudio and click **Knit**, or run:

```r
rmarkdown::render("Projekt-4-Drzewa-decyzyjne-i-bagging.Rmd")
```

The rendered report is an HTML page with a light and dark mode, collapsible code and a table of contents.

## Course

Machine learning (Uczenie maszynowe), AGH University of Krakow, Faculty of Management, November 2025

## Author

Wiktor Wójcik
