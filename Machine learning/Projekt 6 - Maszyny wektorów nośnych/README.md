![R Markdown](../../.github/badges/r-markdown.svg) ![Machine Learning](../../.github/badges/machine-learning.svg) ![Classification](../../.github/badges/classification.svg) ![Support Vector Machines](../../.github/badges/support-vector-machines.svg) ![K-Nearest Neighbors](../../.github/badges/k-nearest-neighbors.svg)

# Project 6: Support vector machines (SVM) with different kernels

[View the full interactive HTML report](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%206%20-%20Maszyny%20wektor%C3%B3w%20no%C5%9Bnych/Projekt-6-Maszyny-wektorow-nosnych.html)

A machine learning project in R Markdown. It builds **support vector machine (SVM)** classifiers with three kernels: **linear**, **polynomial** and **radial**. It examines how their parameters affect classification quality and compares the results with the **k-nearest neighbors (KNN)** algorithm.

The report is written in Polish.

## Key findings

- On the test set, **SVM with a linear kernel** performed best on average: 81.9% accuracy, 89.4% sensitivity and 74.4% specificity. Its best single model (`C = 0.1`) reached 90% sensitivity with 72.5% specificity.
- The **polynomial** and **radial** kernels achieved the highest sensitivity (95% and 97.5% for their best models), but at the cost of very low specificity (about 40%).
- For these two kernels, higher values of `C` and `gamma` lowered sensitivity and accuracy and raised specificity.
- The polynomial kernel scored best on the training set, but not on the test set, which suggests overfitting.
- KNN gave results similar to SVM with the polynomial and radial kernels.

> **Methodological notes**
>
> - **Model selection:** Following the course guidelines, hyperparameters were compared directly on the test set, so the best reported scores are likely optimistic. The [final project](../Projekt%20zaliczeniowy%20-%20Predykcja%20wygranej%20gospodarzy%20w%20La%20Liga/) uses cross-validation and a separate test season instead.
> - **Scaling:** Following the course guidelines, the training and test sets used for KNN were standardized separately. In practice, the test set should be scaled with the training-set parameters.

## Project scope

1. **Data preparation**
   - imputation of missing values in `avg_glucose_level`, `bmi`, `heart_disease` and `work_type` with KNN (`VIM::kNN`), after standardizing the variables,
   - one-hot encoding of the categorical variables,
   - an 80/20 split into training and test sets.

2. **SVM models** (`e1071::svm`) with regularization parameter `C = 0.1, 1, 10, 100`:
   - **linear kernel** – only the `C` parameter,
   - **polynomial kernel** – `gamma = 0.01, 0.05, 0.1`, degree `3, 4, 5`, constant `coef0 = 1, 1.2, 1.5`,
   - **radial kernel** – `gamma = 0.01, 0.05, 0.1`.

3. **Evaluation and comparison**
   - **accuracy, sensitivity and specificity** on the training and test sets,
   - selection of the best model for each kernel by test-set sensitivity, the key measure for detecting stroke,
   - plots showing how each parameter affects the measures,
   - comparison of average results with KNN (`k = 3, 5, 7, 9`).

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
install.packages(c("caret", "class", "dplyr", "e1071", "ggplot2", "kableExtra",
                   "knitr", "naniar", "rmarkdown", "rmdformats", "svglite",
                   "tidyr", "VIM"))
```

The report requires the instructor's data files, which are not publicly available (see [Data Sources and Licensing](#data-sources-and-licensing)). With the files placed next to the `.Rmd` file, open `Projekt-6-Maszyny-wektorow-nosnych.Rmd` in RStudio and click **Knit**, or run:

```r
rmarkdown::render("Projekt-6-Maszyny-wektorow-nosnych.Rmd")
```

The rendered report is an HTML page with a light and dark mode, collapsible code and a table of contents.

## Course

Machine learning (Uczenie maszynowe), AGH University of Krakow, Faculty of Management, November 2025

## Author

Wiktor Wójcik
