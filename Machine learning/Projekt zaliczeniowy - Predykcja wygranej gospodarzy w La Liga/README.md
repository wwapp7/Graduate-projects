![R Markdown](../../.github/badges/r-markdown.svg) ![DALEX](../../.github/badges/dalex.svg) ![Machine Learning](../../.github/badges/machine-learning.svg) ![Sports Analytics](../../.github/badges/sports-analytics.svg) ![Classification](../../.github/badges/classification.svg) ![Cross-Validation](../../.github/badges/cross-validation.svg) ![Random Forest](../../.github/badges/random-forest.svg) ![Logistic Regression](../../.github/badges/logistic-regression.svg) ![SHAP](../../.github/badges/shap.svg)

# Final project: Predicting home wins in La Liga

[View the full interactive HTML report](https://wwapp7.github.io/Graduate-projects/Machine%20learning/Projekt%20zaliczeniowy%20-%20Predykcja%20wygranej%20gospodarzy%20w%20La%20Liga/Projekt-zaliczeniowy-Predykcja-wygranych-gospodarzy-w-La-Liga.html)

The final project of the machine learning course, written in R Markdown. It checks whether machine learning can predict if the **home team wins** a football match in the Spanish **Primera División**, a question relevant to sports betting. Four classifiers are compared, and the best one is explained with model interpretation methods.

The report is written in Polish.

## My contribution

- Designed and wrote the whole analysis: data preparation, feature engineering, exploratory analysis, validation scheme, models and their interpretation (PDP, ceteris paribus, SHAP)
- Prepared the final report in R Markdown

My contribution covers everything except the descriptions of the results.

## Key findings

- All models reached similar accuracy of about **60–65%** on the 2024/2025 test season, compared with **56%** for a naive rule that never predicts a home win. Predicting match results remains difficult.
- **Logistic regression** (threshold 0.4) offered the best balance: 62% accuracy, 70% sensitivity, 56% specificity and the highest F1 score (0.62). The F1 advantage is marginal, though: always predicting a home win gives 0.61.
- Tree-based models were better at predicting that the home team would *not* win (specificity of 73% for the decision tree), but missed many actual home wins. KNN reached 61% accuracy and did not stand out in any metric.
- The best decision tree used a single split on `Diff_AvgPlace`. Home teams win most often when they finished at least about three places higher on average over the previous five seasons.
- Interpretation confirmed that **long-term team quality** (`Diff_AvgPlace`) dominates the predictions, followed by attacking statistics (goals, shots, shots on target). Short-term form and promotion status had only a minor effect.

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
   - **KNN** (`class::knn`) – `k = 3, 5, 7, 9`, with features standardised using training-set means and standard deviations only.

   The final models are compared on the test season with two **naive baselines**: never and always predicting a home win.
4. **Interpretation** of the best model with `DALEX` and `ingredients`: **partial dependence plots (PDP)**, **ceteris paribus profiles** and **SHAP** values for a single match.

## Data Sources and Licensing

The dataset was built from three spreadsheets covering the Spanish **Primera División**, seasons **2019/2020 – 2024/2025**:

| Sheet | Content | Source |
|---|---|---|
| 1 | Match statistics: date, teams, goals, shots, shots on target, fouls, corners, yellow and red cards (2,280 matches) | [Football-Data](https://www.football-data.co.uk/spainm.php) |
| 2 | Average league position of each team over the previous five seasons (lower divisions mapped to positions below 20) | collected manually from [Flashscore](https://www.flashscore.pl/) and [Transfermarkt](https://www.transfermarkt.pl/) |
| 3 | Promoted teams in each season | prepared manually |

The target variable `Outcome` equals 1 when the home team wins and 0 for a draw or an away win. The classes are fairly balanced (about 45% / 55%).

The data file `Dane_Wojcik_Kantor.xlsx` is not included in the repository due to unconfirmed redistribution rights for the match statistics.

To reproduce the report, create `Dane_Wojcik_Kantor.xlsx` next to the `.Rmd` file with three sheets, in this order:

1. Match statistics from the Football-Data season files for La Liga (`SP1`) with the columns `Season`, `Date`, `HomeTeam`, `AwayTeam`, `FTHG`, `FTAG`, `HS`, `AS`, `HST`, `AST`, `HF`, `AF`, `HC`, `AC`, `HY`, `AY`, `HR`, `AR`, where `Season` has the form `2019/2020`.
2. Average league positions: a `Team` column and one column per season (`2019/2020` … `2024/2025`).
3. Promoted teams: a `Team` column and one 0/1 column per season.

Team names must match the Football-Data naming in all three sheets.

**Attribution:** Football-Data (football-data.co.uk) – match statistics;
Flashscore and Transfermarkt – league positions.
Own calculations, feature engineering and visualisations.

## Running the report

Install the required packages:

```r
install.packages(c("broom", "caret", "class", "DALEX", "dplyr", "e1071",
                   "ggplot2", "ingredients", "kableExtra", "knitr", "naniar",
                   "randomForest", "rattle", "readxl", "reshape2", "rmarkdown",
                   "rmdformats", "rpart", "stringr", "svglite", "tidyr"))
```

Prepare the data file as described in [Data Sources and Licensing](#data-sources-and-licensing) and place it next to `Projekt-zaliczeniowy-Predykcja-wygranych-gospodarzy-w-La-Liga.Rmd`. Then open the file in RStudio and click **Knit**, or run:

```r
rmarkdown::render("Projekt-zaliczeniowy-Predykcja-wygranych-gospodarzy-w-La-Liga.Rmd")
```

The rendered report is an HTML page with a light and dark mode, collapsible code and a table of contents.

## Course

Machine learning (Uczenie maszynowe), AGH University of Krakow, Faculty of Management, January 2026

## Authors

Wojciech Kantor, Wiktor Wójcik
