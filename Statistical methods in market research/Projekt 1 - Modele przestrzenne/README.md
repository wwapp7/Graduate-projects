![R Markdown](../../.github/badges/r-markdown.svg) ![sf](../../.github/badges/sf.svg) ![Market Research](../../.github/badges/market-research.svg) ![Spatial Analysis](../../.github/badges/spatial-analysis.svg) ![Huff Model](../../.github/badges/huff-model.svg) ![Monte Carlo](../../.github/badges/monte-carlo.svg)

# Project 1: Location of a new cinema in Krakow – Huff model

[View the full PDF report](Modele-przestrzenne.pdf)

A spatial market analysis in R Markdown. It checks whether Krakow needs a new cinema and in which district it should be built. Nine existing cinemas are described by an attractiveness index and compared with eight candidate locations using the Huff model and real car travel times from the district centres.

## My contribution

- Corrected errors in the code and updated the related descriptions, e.g. removed a double normalisation of the features of the candidate cinemas
- Described the theory used in the project
- Prepared the final report in R Markdown

## Data

- **Cinemas** (`data/kina.xlsx`): nine Krakow cinemas compiled by the authors – Google rating, number of screens, location in a shopping centre, IMAX, price of a standard ticket and coordinates from Google Maps.
- **Population** of the 18 districts as of 31 December 2024, from the [Public Information Bulletin of Krakow](https://www.bip.krakow.pl/?dok_id=212104) (entered in the code).
- **District boundaries** from the [krakow-dzielnice-geojson](https://github.com/andilabs/krakow-dzielnice-geojson) repository, downloaded during rendering.
- **Travel times by car** from the public [OSRM](https://project-osrm.org/) demo server (OpenStreetMap data). They are saved to `data/czasy_kina.csv` and `data/czasy_nowe_kina.csv` on the first render and read from these files afterwards, so the results do not change when the road network is updated. The travel times are derived from OpenStreetMap data, © OpenStreetMap contributors, available under the [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/), and the two CSV files are shared under the same licence.

## Methods

- Min-max normalisation of the cinema features to a 1–10 scale (price as a destimulant). The candidate cinemas are normalised with the minimum and maximum of the existing cinemas, so all attractiveness indices are on the same scale.
- Weighted attractiveness index: rating 0.25, screens 0.25, shopping centre 0.10, IMAX 0.05, price 0.35.
- Travel time matrix between district centres and cinemas, and selection of the districts with the longest travel time to the nearest multiplex and to the nearest small cinema.
- Huff model (distance exponent λ = 2, market penetration f = 0.1) for eight candidates: a multiplex and a small cinema in Wzgórza Krzesławickie, Bronowice, Nowa Huta and Bieżanów-Prokocim.
- Monte Carlo sensitivity analysis: 1 000 draws of λ ~ U(1.5, 2.5) and f ~ U(0.05, 0.2).

## Key findings

- The north-east of the city (Nowa Huta and Wzgórza Krzesławickie) has the weakest access to cinemas and the largest potential customer base.
- A small cinema in Wzgórza Krzesławickie attracts the most potential customers (about 11 450), followed by a small cinema in Nowa Huta (about 10 330) and a multiplex in Nowa Huta (about 8 600). In both districts the small cinema beats the multiplex, mainly because of the lower ticket price, which has the largest weight. A multiplex in Wzgórza Krzesławickie, despite the highest attractiveness index among the candidates (6.40), ranks only fifth (about 6 620).
- The ranking is the same in the Monte Carlo simulation (mean of about 14 110 customers for the best location). The coefficient of variation is about 0.35 for every location.

## Repository structure

```
Projekt 1 - Modele przestrzenne/
├── Modele-przestrzenne.Rmd        # report (R Markdown → PDF)
├── Modele-przestrzenne.pdf        # rendered report
├── data/
│   ├── kina.xlsx                  # existing cinemas
│   ├── czasy_kina.csv             # travel times to existing cinemas (OSRM)
│   └── czasy_nowe_kina.csv        # travel times to candidate cinemas (OSRM)
└── img/logo_agh.png               # title-page logo
```

## Rendering the report

The report needs R with the packages `rmarkdown`, `knitr`, `tinytex`, `kableExtra`, `sf`, `osrm`, `dplyr`, `readxl`, `ggrepel` and `showtext`. It also needs XeLaTeX with the [Eisvogel](https://github.com/Wandmalfarbe/pandoc-latex-template) Pandoc template and the Times New Roman font. Rendering needs internet access to download the district boundaries, and to query OSRM if the travel time files are missing.

```r
rmarkdown::render("Modele-przestrzenne.Rmd")
```

## Course

Statistical Methods in Market Research (Metody analizy statystycznej w badaniach rynku), AGH University of Krakow, Faculty of Management, April 2026

## Authors

Wojciech Kantor, Wiktor Wójcik
