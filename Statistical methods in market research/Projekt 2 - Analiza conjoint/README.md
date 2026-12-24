![R Markdown](../../.github/badges/r-markdown.svg) ![Market Research](../../.github/badges/market-research.svg) ![Survey Research](../../.github/badges/survey-research.svg) ![Conjoint Analysis](../../.github/badges/conjoint-analysis.svg) ![Cluster Analysis](../../.github/badges/cluster-analysis.svg) ![K-means](../../.github/badges/k-means.svg)

# Project 2: Conjoint analysis of video game preferences

[View the full PDF report](Analiza-preferencji-specyfikacji-gier.pdf)

A conjoint analysis in R Markdown based on an own survey. Respondents rated 18 video game profiles built from four attributes. The project estimates part-worth utilities and attribute importance, segments the respondents with k-means and simulates the preference shares of new game profiles.

## My contribution

- Corrected errors in the code for the stages preceding the segmentation, e.g. fixed the Mahalanobis distance, where a singular covariance matrix was caused by using all attribute importances, which sum to 100%
- Carried out the segmentation of respondents and the preference share simulation
- Prepared the final report in R Markdown

## Data

The data come from an anonymous online survey prepared by the authors (`data/ankiety.csv`, 25 responses from students aged 22–24). The survey has three sections:

- general questions: gender and how often the respondent plays;
- ten Likert-scale statements about the player profile (competition, relaxation, spending, plot, graphics, price and others);
- ratings from 1 to 5 of 18 game profiles.

The profiles form an orthogonal design built from four attributes:

| Attribute | Levels |
|---|---|
| Genre | FPS, RPG, strategy, adventure |
| Platform | mobile, PC, console |
| Game mode | single player, co-op multiplayer, competitive multiplayer |
| Payment model | one-time purchase, free-to-play with microtransactions, one-time purchase with paid DLC |

## Methods

- Exploratory analysis of the survey answers, a ranking of the profiles by mean rating, and Cramér's V between the general questions and the player profile
- Conjoint analysis with a linear model on the ratings (`conjoint` package): part-worth utilities and attribute importance
- Outlier detection with Mahalanobis distances on the individual attribute importances
- Number of segments: elbow method and silhouette
- k-means segmentation of the respondents by attribute importance, with PCA and profiling by the survey questions
- Part-worth utilities for each segment
- Simulation of preference shares for three new profiles with the BTL, maximum utility and logit models

## Key findings

- The model explains about 14% of the variance of the ratings (R² = 0.14), but it is significant overall. Preferences differ strongly between respondents.
- Genre is the most important attribute (36.9%), followed by platform (25.6%), payment model (20.2%) and game mode (17.4%).
- The most preferred configuration is an **RPG for PC, single player, one-time purchase**. FPS games, mobile games and microtransactions or paid DLC lower the ratings.
- Three segments were identified:
  - **Segment 1** – casual players, mostly women, who play rarely and choose mainly by genre (importance 48.6%);
  - **Segment 2** – active, all-round players, for whom platform and payment model matter most;
  - **Segment 3** – committed players, mostly men, who choose mainly by platform (importance 53.9%) and prefer PC.
- In the simulation the RPG for PC profile gets the highest share in all three models (BTL 7.76%, maximum utility 28%, logit 12.84%).

## Repository structure

```
Projekt 2 - Analiza conjoint/
├── Analiza-preferencji-specyfikacji-gier.Rmd   # report (R Markdown → PDF)
├── Analiza-preferencji-specyfikacji-gier.pdf   # rendered report
├── data/ankiety.csv                            # survey responses
└── img/logo_agh.png                            # title-page logo
```

## Rendering the report

The report needs R with the packages `rmarkdown`, `knitr`, `tinytex`, `kableExtra`, `dplyr`, `tidyr`, `ggplot2`, `ggrepel`, `conjoint`, `NbClust`, `factoextra`, `stringr`, `ade4`, `patchwork`, `vcd`, `purrr`, `FactoMineR`, `readr` and `showtext`. It also needs XeLaTeX with the [Eisvogel](https://github.com/Wandmalfarbe/pandoc-latex-template) Pandoc template and the Times New Roman font.

```r
rmarkdown::render("Analiza-preferencji-specyfikacji-gier.Rmd")
```

## Course

Statistical Methods in Market Research (Metody analizy statystycznej w badaniach rynku), AGH University of Krakow, Faculty of Management, May 2026

## Authors

Wojciech Kantor, Wiktor Wójcik
