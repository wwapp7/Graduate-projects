# Project 5: Machine Learning – tree-based models: random forest and boosting

[View the full interactive HTML report](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%205%20-%20Modele%20drzewiaste/Projekt-5-Modele-drzewiaste.html)

A project for the *Machine Learning* course. It builds two ensemble tree-based classifiers, **random forest** and **gradient boosting (GBM)**. It examines how their hyperparameters affect classification quality and compares them with a single decision tree and bagging.

## Data

The project uses the **stroke** dataset (Stroke Prediction Dataset). It contains information about patients' health factors, such as age, BMI, average glucose level, hypertension, heart disease and smoking status. The target variable `stroke` indicates whether the person has had a stroke.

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

## Key findings

- The best **random forest** reached 95% sensitivity with 55% specificity. The best **boosting** model reached 87.5% sensitivity with 62.5% specificity.
- In both models, **age** was by far the most important variable. In boosting it was practically the only one that mattered.
- The number of trees or iterations and the number of variables per split had little effect on the results.
- Smaller trees gave higher sensitivity and lower specificity. In boosting, the lowest learning rate (0.001) gave the best results.
- On the test set, the random forest achieved the highest average sensitivity (0.89) and accuracy (0.754), but the lowest specificity. Bagging scored best on the training set, which suggests overfitting.

## Technologies

R, R Markdown and the packages: `dplyr`, `tidyr`, `ggplot2`, `caret`, `randomForest`, `gbm`, `VIM`, `naniar`, `knitr`, `kableExtra`, `rmdformats`, `svglite`.

## Author

Wiktor Wójcik
