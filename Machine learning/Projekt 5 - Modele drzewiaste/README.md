![R Markdown](../../.github/badges/r-markdown.svg) ![Machine Learning](../../.github/badges/machine-learning.svg) ![Classification](../../.github/badges/classification.svg) ![Random Forest](../../.github/badges/random-forest.svg) ![Gradient Boosting](../../.github/badges/gradient-boosting.svg)

# Project 5: Tree-based models – random forest and boosting

[View the full interactive HTML report](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%205%20-%20Modele%20drzewiaste/Projekt-5-Modele-drzewiaste.html)

A machine learning project in R Markdown. It builds two ensemble tree-based classifiers, **random forest** and **gradient boosting (GBM)**. It examines how their hyperparameters affect classification quality and compares them with a single decision tree and bagging.

The report is written in Polish.

## Key findings

- The best **random forest** reached 95% sensitivity with 55% specificity. The best **boosting** model reached 87.5% sensitivity with 62.5% specificity.
- In both models, **age** was by far the most important variable. In boosting it was practically the only one that mattered.
- The number of trees or iterations and the number of variables per split had little effect on the results.
- Smaller trees gave higher sensitivity and lower specificity. In boosting, the lowest learning rate (0.001) gave the best results.
- On the test set, the random forest achieved the highest average sensitivity (0.89) and accuracy (0.754), but the lowest specificity. Bagging scored best on the training set, which suggests overfitting.

> **Methodological note:** Following the course guidelines, hyperparameters were compared directly on the test set, so the best reported scores are likely optimistic. The [final project](../Projekt%20zaliczeniowy%20-%20Predykcja%20wygranej%20gospodarzy%20w%20La%20Liga/) uses cross-validation and a separate test season instead.

## Project scope

1. **Data preparation**
   - imputation of missing values in `avg_glucose_level`, `bmi`, `heart_disease` and `work_type` with KNN (`VIM::kNN`), after standardizing the variables,
   - an 80/20 split into training and test sets.

2. **Random forest** (`randomForest`)
   - number of trees `ntree = 50, 100, 150, 200`,
   - number of variables tried at each split `mtry = 3, 4, 5, 6`,
   - tree size limit `maxnodes = 2, 5, 7, 9`.

3. **Boosting** (`gbm`, Bernoulli distribution)
   - number of iterations `n.trees = 50, 100, 150`,
   - learning rate `shrinkage = 0.001, 0.01, 0.1`,
   - tree depth `interaction.depth = 2, 5, 7, 9`.

4. **Evaluation and comparison**
   - **accuracy, sensitivity and specificity** on the training and test sets,
   - selection of the best model of each type by test-set sensitivity, the key measure for detecting stroke,
   - variable importance plots for the best models,
   - plots showing how each hyperparameter affects the measures,
   - comparison of average results with a single decision tree and bagging (results from the previous project).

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
install.packages(c("caret", "dplyr", "gbm", "ggplot2", "kableExtra", "knitr",
                   "naniar", "randomForest", "rmarkdown", "rmdformats", "svglite",
                   "tidyr", "VIM"))
```

The report requires the instructor's data files, which are not publicly available (see [Data Sources and Licensing](#data-sources-and-licensing)). With the files placed next to the `.Rmd` file, open `Projekt-5-Modele-drzewiaste.rmd` in RStudio and click **Knit**, or run:

```r
rmarkdown::render("Projekt-5-Modele-drzewiaste.rmd")
```

The rendered report is an HTML page with a light and dark mode, collapsible code and a table of contents.

## Course

Machine learning (Uczenie maszynowe), AGH University of Krakow, Faculty of Management, November 2025

## Author

Wiktor Wójcik
