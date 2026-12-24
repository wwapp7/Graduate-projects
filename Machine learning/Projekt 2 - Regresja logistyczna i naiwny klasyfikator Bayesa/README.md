![R Markdown](../../.github/badges/r-markdown.svg) ![Machine Learning](../../.github/badges/machine-learning.svg) ![Classification](../../.github/badges/classification.svg) ![Logistic Regression](../../.github/badges/logistic-regression.svg) ![Naive Bayes](../../.github/badges/naive-bayes.svg) ![ROC Analysis](../../.github/badges/roc-analysis.svg)

# Project 2: Logistic regression and naive Bayes, and the impact of outliers

[View the full interactive HTML report](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%202%20-%20Regresja%20logistyczna%20i%20naiwny%20klasyfikator%20Bayesa/Projekt-2-Regresja-logistyczna-i-naiwny-klasyfikator-Bayesa.html)

A machine learning project in R Markdown. It builds two probabilistic classifiers, **logistic regression** and the **Gaussian naive Bayes classifier**. It examines how **outliers** and the **classification threshold** affect their results, and compares the models with **ROC curves and AUC**.

The report is written in Polish.

## Key findings

- Capping outliers had only a marginal effect on the coefficients and on the quality measures.
- The numeric variables were not normally distributed within the classes, so the naive Bayes assumption was not met. The model still gave useful results.
- The most important significant predictors of stroke in logistic regression were **age** (about +7.5% odds per year), **average glucose level** and **hypertension** (about +68% odds).
- The ROC curves of both models were very similar. AUC was about 0.8 for both, with a slight advantage for logistic regression.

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
install.packages(c("broom", "caret", "dplyr", "e1071", "ggplot2", "kableExtra",
                   "knitr", "naniar", "patchwork", "pROC", "rmarkdown",
                   "rmdformats", "stringr", "svglite", "tidyr", "VIM"))
```

Prepare the data file as described in [Data Sources and Licensing](#data-sources-and-licensing) and place it next to `Projekt-2-Regresja-logistyczna-i-naiwny-klasyfikator-Bayesa.Rmd`. Then open the file in RStudio and click **Knit**, or run:

```r
rmarkdown::render("Projekt-2-Regresja-logistyczna-i-naiwny-klasyfikator-Bayesa.Rmd")
```

The rendered report is an HTML page with a light and dark mode, collapsible code and a table of contents.

## Course

Machine learning (Uczenie maszynowe), AGH University of Krakow, Faculty of Management, October 2025

## Author

Wiktor Wójcik
