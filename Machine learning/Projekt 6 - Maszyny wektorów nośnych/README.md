# Project 6: Machine Learning – Support Vector Machines (SVM) with different kernels

[View the full interactive HTML report](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%206%20-%20Maszyny%20wektoro%CC%81w%20nos%CC%81nych/Projekt-6-Maszyny-wektorow-nosnych.html)

A project for the *Machine Learning* course. It builds **support vector machine (SVM)** classifiers with three kernels: **linear**, **polynomial** and **radial**. It examines how their parameters affect classification quality and compares the results with the **k-nearest neighbors (KNN)** algorithm.

## Data

The project uses the **stroke** dataset (Stroke Prediction Dataset). It contains information about patients' health factors, such as age, BMI, average glucose level, hypertension, heart disease and smoking status. The target variable `stroke` indicates whether the person has had a stroke.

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

## Key findings

- On the test set, **SVM with a linear kernel** performed best on average: 81.9% accuracy, 89.4% sensitivity and 74.4% specificity. Its best single model (`C = 0.1`) reached 90% sensitivity with 72.5% specificity.
- The **polynomial** and **radial** kernels achieved the highest sensitivity (95% and 97.5% for their best models), but at the cost of very low specificity (about 40%).
- For these two kernels, higher values of `C` and `gamma` lowered sensitivity and accuracy and raised specificity.
- The polynomial kernel scored best on the training set, but not on the test set, which suggests overfitting.
- KNN gave results similar to SVM with the polynomial and radial kernels.

## Technologies

R, R Markdown and the packages: `dplyr`, `tidyr`, `ggplot2`, `caret`, `e1071`, `class`, `VIM`, `naniar`, `knitr`, `kableExtra`, `rmdformats`, `svglite`.

## Author

Wiktor Wójcik
