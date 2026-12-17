# Machine Learning – final project: predicting home wins in La Liga

[View the full interactive HTML report](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%20zaliczeniowy%20-%20Predykcja%20wygranej%20gospodarzy%20w%20La%20Liga/Projekt-zaliczeniowy-Predykcja-wygranych-gospodarzy-w-La-Liga.html)

The final project for the *Machine Learning* course. It checks whether machine learning can predict if the **home team wins** a football match in the Spanish **Primera División**, a question relevant to sports betting. Four classifiers are compared, and the best one is explained with model interpretation methods.

## Data

The dataset was built from three spreadsheets covering the seasons **2019/2020 – 2024/2025**:

- **match statistics** (goals, shots, shots on target, fouls, corners, yellow and red cards) from [Football-Data](https://www.football-data.co.uk/spainm.php),
- **average league position of each team over the previous five seasons**, collected manually from Flashscore and Transfermarkt (lower divisions are mapped to positions below 20),
- **promoted teams** in each season, also prepared manually.

The target variable `Outcome` equals 1 when the home team wins and 0 for a draw or an away win. The classes are fairly balanced (about 45% / 55%).

## Feature engineering

- Each match statistic is replaced by the team's **average from its previous five matches in the same season**, so no information from the match itself is used. The first five rounds of each season are dropped.
- Every feature is the **difference between the home and away team** (for example `Diff_GoalsFor`, `Diff_ShotsOnTargetFor`, `Diff_AvgPlace`).
- `Diff_Last5Win` (difference in the share of wins in the last five matches) is treated as a categorical variable with 11 levels.
- Two binary variables mark whether the home or away team was promoted that season.
- Matches with missing values caused by postponed games were removed.

## Project scope

1. **Exploratory analysis** – distributions and descriptive statistics, a Spearman correlation matrix, box plots and Cramér's V for relationships between variables and with the target.
2. **Validation scheme** – **leave-one-season-out cross-validation** on the five training seasons; the latest season (2024/2025) is the test set. Class shares and feature statistics were checked for each season.
3. **Models**, tuned by cross-validated **F1 score** (accuracy, sensitivity and specificity also reported):
   - **decision tree** (`rpart`) – Gini or entropy, maximum depth `2, 5, 7, 9`,
   - **random forest** (`randomForest`) – `ntree = 100, 160, 200`, `mtry = 3, 4, 5`, `maxnodes = 2, 5, 9`,
   - **logistic regression** (`glm`) – thresholds `0.2, 0.4, 0.6, 0.8`,
   - **KNN** (`class::knn`) – `k = 3, 5, 7, 9`.
4. **Interpretation** of the best model with `DALEX` and `ingredients`: **partial dependence plots (PDP)**, **ceteris paribus profiles** and **SHAP** values for a single match.

## Key findings

- All models reached similar accuracy of about **60%** on the 2024/2025 test season. Predicting match results remains difficult.
- **Logistic regression** (threshold 0.4) offered the best balance: 62% accuracy, 70% sensitivity, 56% specificity and the highest F1 score (0.62).
- Tree-based models were better at predicting that the home team would *not* win (specificity of about 73%), but missed many actual home wins. KNN performed worst overall.
- The best decision tree used a single split on `Diff_AvgPlace`. Home teams win most often when they finished at least about three places higher on average over the previous five seasons.
- Interpretation confirmed that **long-term team quality** (`Diff_AvgPlace`) dominates the predictions, followed by attacking statistics (goals, shots, shots on target). Short-term form and promotion status had only a minor effect.

## Technologies

R, R Markdown and the packages: `readxl`, `dplyr`, `tidyr`, `stringr`, `reshape2`, `ggplot2`, `naniar`, `e1071`, `caret`, `class`, `rpart`, `rattle`, `randomForest`, `broom`, `DALEX`, `ingredients`, `knitr`, `kableExtra`, `rmdformats`, `svglite`.

## Authors

Wojciech Kantor, Wiktor Wójcik
