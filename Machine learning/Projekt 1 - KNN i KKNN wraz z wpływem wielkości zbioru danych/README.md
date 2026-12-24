![R Markdown](../../.github/badges/r-markdown.svg) ![Machine Learning](../../.github/badges/machine-learning.svg) ![Classification](../../.github/badges/classification.svg) ![K-Nearest Neighbors](../../.github/badges/k-nearest-neighbors.svg)

# Project 1: k-nearest neighbors (KNN and weighted KKNN) and the impact of dataset size

[View the full interactive HTML report](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%201%20-%20KNN%20i%20KKNN%20wraz%20z%20wp%C5%82ywem%20wielko%C5%9Bci%20zbioru%20danych/Projekt-1-KNN-i-KKNN-wraz-z-wplywem-wielkosci-zbioru-danych.html)

A machine learning project in R Markdown. It builds **k-nearest neighbors (KNN)** classifiers and their weighted variant, **KKNN**. It examines how the number of neighbors `k` and the **size of the dataset** affect classification quality.

The report is written in Polish.

## Key findings

- Because of the strong class imbalance, both methods reached high accuracy and specificity, but very low sensitivity. They rarely detected strokes.
- The highest test-set sensitivity came from KKNN with `k = 1` on the full dataset, but it was still unacceptably low.
- Dataset size had no clear effect on the results. For larger `k`, there was a slight upward trend with more data, but it was not consistent.
- Means and standard deviations of the training and test sets were very similar, so standardizing them separately should have only a limited effect on the results.

> **Methodological note:** Following the course guidelines, the training and test sets were standardized separately. In practice, the test set should be scaled with the training-set parameters, as in the [final project](../Projekt%20zaliczeniowy%20-%20Predykcja%20wygranej%20gospodarzy%20w%20La%20Liga/).

## Project scope

1. **Data preparation**
   - detection of outliers in `bmi` and `avg_glucose_level` with box plots, and capping them at the box plot whiskers (1.5 × IQR),
   - imputation of missing `bmi` values with KNN (`VIM::kNN`), after standardizing the variables,
   - one-hot encoding of the categorical variables,
   - descriptive statistics of the numeric variables and class distributions of the categorical variables.

2. **Data subsets and splitting**
   - subsets containing 25%, 50%, 75% and 100% of the records,
   - a stratified 80/20 split into training and test sets for each subset,
   - a comparison of means and standard deviations between the training and test sets, to check how similar they are before standardizing them separately.

3. **Models**
   - **KNN** (`class::knn`) and **weighted KKNN** (`kknn`), where closer neighbors have more influence,
   - number of neighbors `k = 1, 3, 5, 7, 9`,
   - confusion matrices for every model on the test set.

4. **Evaluation**
   - **accuracy, sensitivity and specificity** on the training and test sets,
   - plots showing how dataset size affects each measure for every `k`,
   - answers to theoretical questions about data splitting, quality measures, KNN and KKNN.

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
                   "kknn", "knitr", "naniar", "patchwork", "rmarkdown",
                   "rmdformats", "svglite", "tidyr", "VIM"))
```

Prepare the data file as described in [Data Sources and Licensing](#data-sources-and-licensing) and place it next to `Projekt-1-KNN-i-KKNN-wraz-z-wplywem-wielkosci-zbioru-danych.Rmd`. Then open the file in RStudio and click **Knit**, or run:

```r
rmarkdown::render("Projekt-1-KNN-i-KKNN-wraz-z-wplywem-wielkosci-zbioru-danych.Rmd")
```

The rendered report is an HTML page with a light and dark mode, collapsible code and a table of contents.

## Course

Machine learning (Uczenie maszynowe), AGH University of Krakow, Faculty of Management, October 2025

## Author

Wiktor Wójcik
