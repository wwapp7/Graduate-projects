![R Markdown](../.github/badges/r-markdown.svg)
![Market Research](../.github/badges/market-research.svg)
![Spatial Analysis](../.github/badges/spatial-analysis.svg)
![Huff Model](../.github/badges/huff-model.svg)
![Survey Research](../.github/badges/survey-research.svg)
![Conjoint Analysis](../.github/badges/conjoint-analysis.svg)

# Statistical methods in market research

Projects completed for the **Statistical methods in market research** (*Metody analizy statystycznej w badaniach rynku*) course at the AGH University of Krakow, Faculty of Management (Computer Science and Econometrics, Master's studies, 2nd semester, April–May 2026). The first project chooses a location for a new cinema in Krakow with a spatial interaction model, and the second studies video game preferences with conjoint analysis based on an own survey.

The reports are written in Polish.

## Projects

| # | Project | Methods | Report |
|---|---|---|---|
| 1 | [Location of a new cinema in Krakow](./Projekt%201%20-%20Modele%20przestrzenne/) | Attractiveness index, OSRM car travel times, Huff model, Monte Carlo sensitivity analysis | [PDF](./Projekt%201%20-%20Modele%20przestrzenne/Modele-przestrzenne.pdf) |
| 2 | [Conjoint analysis of video game preferences](./Projekt%202%20-%20Analiza%20conjoint/) | Own survey, orthogonal design, part-worth utilities, Mahalanobis outliers, k-means segmentation, PCA, BTL / maximum utility / logit simulation | [PDF](./Projekt%202%20-%20Analiza%20conjoint/Analiza-preferencji-specyfikacji-gier.pdf) |

Each project folder has its own `README.md` with a detailed description, key findings, data sources and instructions for rendering the report.

### Project 1: Location of a new cinema in Krakow

Nine existing cinemas are described by an attractiveness index and compared with eight candidate locations using the Huff model and real car travel times from the district centres. The north-east of the city has the weakest access to cinemas. A **small cinema in Wzgórza Krzesławickie** attracts the most potential customers (about 11 450), ahead of a small cinema and a multiplex in Nowa Huta, and the ranking holds in the Monte Carlo simulation.

### Project 2: Conjoint analysis of video game preferences

Twenty-five respondents rated 18 game profiles built from genre, platform, game mode and payment model. Genre is the most important attribute (36.9%), and the most preferred configuration is an **RPG for PC, single player, one-time purchase**. Three segments of players differ mainly in whether they choose by genre or by platform, and the RPG for PC profile wins the market share simulation in all three models.

## Data

- **Project 1:** cinema features compiled by the authors, district population from the [Public Information Bulletin of Krakow](https://www.bip.krakow.pl/?dok_id=212104), district boundaries from [krakow-dzielnice-geojson](https://github.com/andilabs/krakow-dzielnice-geojson) and travel times from the public [OSRM](https://project-osrm.org/) server (OpenStreetMap data), saved in `data/` so the results do not change when the road network is updated (© OpenStreetMap contributors, ODbL 1.0)
- **Project 2:** answers to an anonymous online survey prepared by the authors, in `data/ankiety.csv`

## Structure

```
Statistical methods in market research/
├── Projekt 1 - Modele przestrzenne/
│   ├── data/
│   │   ├── kina.xlsx
│   │   ├── czasy_kina.csv
│   │   └── czasy_nowe_kina.csv
│   ├── img/logo_agh.png
│   ├── Modele-przestrzenne.Rmd
│   ├── Modele-przestrzenne.pdf
│   └── README.md
└── Projekt 2 - Analiza conjoint/
    ├── data/ankiety.csv
    ├── img/logo_agh.png
    ├── Analiza-preferencji-specyfikacji-gier.Rmd
    ├── Analiza-preferencji-specyfikacji-gier.pdf
    └── README.md
```

## Tools

The projects are written in **R Markdown** and rendered to PDF with XeLaTeX and the [Eisvogel](https://github.com/Wandmalfarbe/pandoc-latex-template) template, with the Times New Roman font. Install the packages used by both projects:

```r
install.packages(c("ade4", "conjoint", "dplyr", "factoextra", "FactoMineR", "ggplot2",
                   "ggrepel", "kableExtra", "knitr", "NbClust", "osrm", "patchwork",
                   "purrr", "readr", "readxl", "rmarkdown", "sf", "showtext", "stringr",
                   "tidyr", "tinytex", "vcd"))
```

Then open the project folder and run:

```r
rmarkdown::render("<name>.Rmd")
```

Project 1 needs internet access to download the district boundaries.

## Authors

Wojciech Kantor, Wiktor Wójcik
