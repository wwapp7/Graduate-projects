![R Markdown](../.github/badges/r-markdown.svg)
![fable](../.github/badges/fable.svg)
![Data Mining](../.github/badges/data-mining.svg)
![Time Series](../.github/badges/time-series.svg)
![Forecasting](../.github/badges/forecasting.svg)
![Cluster Analysis](../.github/badges/cluster-analysis.svg)

# Data mining in business

Projects completed for the **Data mining in business** (*Eksploracja danych w biznesie*) course at the AGH University of Krakow, Faculty of Management (Computer Science and Econometrics, Master's studies, 2nd semester, June 2026). The first project forecasts a monthly sales series, and the second segments customers by their purchase behaviour. Both analyses are written in R Markdown and published as interactive HTML reports with a light and dark mode.

The reports are written in Polish.

## Projects

| # | Project | Methods | Report |
|---|---|---|---|
| 1 | [Forecasting monthly retail turnover](./Projekt%201%20-%20Prognozowanie/) | STL decomposition, Box-Cox transformation, seasonal naive, Holt-Winters, ETS, ARIMA, Theta, linear regression, NNETAR | [View report](https://wwapp7.github.io/Graduate-projects/Data%20mining%20in%20business/Projekt%201%20-%20Prognozowanie/Prognozowanie-szeregow-czasowych.html) |
| 2 | [Customer segmentation based on purchase behaviour](./Projekt%202%20-%20Segmentacja/) | Winsorisation, CLR transformation, PCA, Ward's clustering, k-means, Gaussian mixture model, DBSCAN, silhouette, Calinski–Harabasz, ARI | [View report](https://wwapp7.github.io/Graduate-projects/Data%20mining%20in%20business/Projekt%202%20-%20Segmentacja/Segmentacja-gospodarstw-domowych.html) |

Each project folder has its own `README.md` with a detailed description, key findings, data sources and instructions for rendering the report.

### Project 1: Forecasting monthly retail turnover

The project forecasts the monthly turnover of pharmaceutical, cosmetic and toiletry goods retailing in Victoria (Australia) and compares classical, exponential smoothing, ARIMA and machine learning methods on the period from January 2011. The automatically selected **ARIMA(2,1,1)(0,1,2)[12]** is the most accurate model (RMSE 34.97, MAPE 6.72%), followed by NNETAR and Holt-Winters without trend damping.

### Project 2: Customer segmentation based on purchase behaviour

The project groups 600 Indian households by their bath soap purchases. Four clustering methods are compared on nine principal components, and **k-means** gives the best separated segments. The four segments differ mainly in socioeconomic status and brand structure, from the least affluent households loyal to Lifebuoy to the most affluent ones spread across many brands. DBSCAN finds no density-separated groups.

## Data

- **Project 1:** the `aus_retail` dataset from the [`tsibbledata`](https://cran.r-project.org/package=tsibbledata) R package (Australian Bureau of Statistics, Retail Trade, Australia), loaded directly from the package
- **Project 2:** the **BathSoap** dataset from *Data Mining for Business Analytics* (Shmueli et al., Wiley). It is not stored in the repository because its redistribution rights are unconfirmed. [Projekt 2 - Segmentacja/data/README.md](./Projekt%202%20-%20Segmentacja/data/README.md) explains where to place the file.

## Structure

```
Data mining in business/
├── Projekt 1 - Prognozowanie/
│   ├── Prognozowanie-szeregow-czasowych.Rmd
│   ├── Prognozowanie-szeregow-czasowych.html
│   └── README.md
└── Projekt 2 - Segmentacja/
    ├── data/README.md
    ├── Segmentacja-gospodarstw-domowych.Rmd
    ├── Segmentacja-gospodarstw-domowych.html
    └── README.md
```

## Running the reports

Install the packages used by both projects:

```r
install.packages(c("cluster", "clusterSim", "corrplot", "dbscan", "dplyr", "e1071",
                   "fable", "fabletools", "factoextra", "feasts", "ggcorrplot", "ggplot2",
                   "gridExtra", "kableExtra", "knitr", "mclust", "readxl", "reshape2",
                   "rmarkdown", "rmdformats", "scales", "svglite", "tidyr", "tseries",
                   "tsibble", "tsibbledata", "urca"))
```

Then open the project folder and run:

```r
rmarkdown::render("<name>.Rmd")
```

## Authors

Wojciech Kantor, Wiktor Wójcik
