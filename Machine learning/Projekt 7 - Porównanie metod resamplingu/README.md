![R Markdown](../../.github/badges/r-markdown.svg) ![Machine Learning](../../.github/badges/machine-learning.svg) ![Class Imbalance](../../.github/badges/class-imbalance.svg) ![Resampling](../../.github/badges/resampling.svg) ![K-Nearest Neighbors](../../.github/badges/k-nearest-neighbors.svg)

# Project 7: The impact of class imbalance and sampling methods on the KNN algorithm

[View the full interactive HTML report](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%207%20-%20Por%C3%B3wnanie%20metod%20resamplingu/Projekt-7-Porownanie-metod-resamplingu.html)

A machine learning project in R Markdown. It examines how class imbalance affects classification quality with the **k-nearest neighbors (KNN)** algorithm. It also compares two methods that reduce this problem: **undersampling** and **oversampling**.

The report is written in Polish.

## Key findings

- Without balancing, the model achieves high accuracy and specificity, but its sensitivity is close to zero, so it almost never detects strokes.
- **Undersampling** gave the highest and most stable sensitivity (about 80% on the test set) at the cost of a small drop in accuracy. It proved to be the best approach for predicting stroke.
- With **oversampling**, sensitivity increased with the number of neighbors, while accuracy and specificity decreased.
- As the share of the positive class grew from 10% to 40%, sensitivity without balancing rose clearly (from about 17% to 62%), at the cost of specificity. With oversampling the increase was small.
- Undersampling had the highest sensitivity for every proportion (about 76–86%).

> **Methodological note:** Following the course guidelines, the training and test sets were standardized separately. In practice, the test set should be scaled with the training-set parameters, as in the [final project](../Projekt%20zaliczeniowy%20-%20Predykcja%20wygranej%20gospodarzy%20w%20La%20Liga/).

## Project scope

1. **Data preparation**
   - imputation of missing values in the `bmi` variable with KNN (`VIM::kNN`), after standardizing the variables,
   - descriptive statistics and distributions of the numeric, binary and categorical variables,
   - one-hot encoding of the categorical variables.

2. **Comparison of sampling methods**
   - KNN models for `k = 3, 5, 7, 9`, trained without sampling, with undersampling (`caret::downSample`) and with oversampling (`caret::upSample`),
   - evaluation on the training and test sets (80/20 split) using **accuracy, sensitivity and specificity**.

3. **Impact of the degree of imbalance**
   - simulated datasets with a positive class share of 10%, 20%, 30% and 40%, drawn with replacement separately from the training and test parts, so that no patient appears in both,
   - the sampling method comparison repeated for each of these proportions.

## Data Sources and Licensing

The project uses the [Stroke Prediction Dataset](https://www.kaggle.com/datasets/fedesoriano/stroke-prediction-dataset), published on Kaggle by fedesoriano.

- **Observations:** 5,110 patients
- **Target variable:** `stroke` (1 – the patient has had a stroke)
- **Data file expected by the report:** `stroke.csv`

The dataset contains information about patients' health factors, such as age, BMI, average glucose level, hypertension, heart disease and smoking status. The positive class makes up only about 5% of the observations, so the dataset is highly imbalanced.

The dataset is not redistributed within this repository due to unconfirmed redistribution rights.

To reproduce the report, download `healthcare-dataset-stroke-data.csv` from Kaggle and convert it to the format used in the report (semicolon-separated, without the `id` column, missing BMI values as `NA`):

```r
d <- read.csv("healthcare-dataset-stroke-data.csv", na.strings = "N/A")
d$id <- NULL
write.table(d, "stroke.csv", sep = ";", row.names = FALSE, quote = FALSE)
```

Place `stroke.csv` next to the `.Rmd` file.

**Attribution:** fedesoriano, Stroke Prediction Dataset, Kaggle.
Own calculations and visualisations based on these data.

## Running the report

Install the required packages:

```r
install.packages(c("caret", "class", "dplyr", "e1071", "ggplot2", "kableExtra",
                   "knitr", "naniar", "rmarkdown", "rmdformats", "svglite",
                   "tidyr", "VIM"))
```

Prepare the data file as described in [Data Sources and Licensing](#data-sources-and-licensing) and place it next to `Projekt-7-Porownanie-metod-resamplingu.Rmd`. Then open the file in RStudio and click **Knit**, or run:

```r
rmarkdown::render("Projekt-7-Porownanie-metod-resamplingu.Rmd")
```

The rendered report is an HTML page with a light and dark mode, collapsible code and a table of contents.

## Course

Machine learning (Uczenie maszynowe), AGH University of Krakow, Faculty of Management, December 2025

## Author

Wiktor Wójcik
