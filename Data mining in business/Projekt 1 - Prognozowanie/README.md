![R Markdown](../../.github/badges/r-markdown.svg) ![fable](../../.github/badges/fable.svg) ![Time Series](../../.github/badges/time-series.svg) ![Forecasting](../../.github/badges/forecasting.svg) ![Exponential Smoothing](../../.github/badges/exponential-smoothing.svg) ![ARIMA](../../.github/badges/arima.svg)

# Project 1: Forecasting monthly retail turnover

[View the full interactive HTML report](https://wwapp7.github.io/Graduate-projects/Data%20mining%20in%20business/Projekt%201%20-%20Prognozowanie/Prognozowanie-szeregow-czasowych.html)

A time series forecasting project in R Markdown. It analyses the monthly turnover of pharmaceutical, cosmetic and toiletry goods retailing in Victoria (Australia) and compares the accuracy of classical, exponential smoothing, ARIMA and machine learning forecasting methods on a hold-out period.

The report is written in Polish.

## My contribution

- Corrected errors in the code
- Wrote part of the descriptions and interpretations
- Prepared the final HTML report

## Key findings

- The series has a strong upward trend and yearly seasonality whose amplitude grows with the level of the series. The Guerrero method gives a Box-Cox parameter of λ ≈ 0.13, close to a log transformation.
- The augmented Dickey-Fuller test does not reject non-stationarity of the training series (p ≈ 0.81).
- The Box-Cox transformation improved the seasonal naive forecast (RMSE from 100.61 to 90.36).
- Holt-Winters without trend damping outperformed the damped variant (RMSE 65.43 vs 80.39), consistent with the persistent upward trend.
- The automatically selected **ARIMA(2,1,1)(0,1,2)[12]** was the most accurate model on the test period: RMSE 34.97, MAE 26.51 and MAPE 6.72%. It was followed by the neural network autoregression NNETAR (RMSE 51.20) and Holt-Winters.
- Seasonal naive, linear regression with trend and seasonality, and the STL + Box-Cox + ETS combination (RMSE 122.75) were the least accurate.

## Project scope

1. **Exploration:** time plot, seasonal and subseries plots, lag plot, ACF, STL decomposition and Box-Cox transformation (Guerrero method).
2. **Benchmarks:** training data before January 2011, test data from January 2011; ADF stationarity test; seasonal naive forecast with and without Box-Cox transformation (λ estimated on the training data) and STL seasonal adjustment; residual diagnostics.
3. **Exponential smoothing:** multiplicative Holt-Winters (ETS(M,A,M)) with and without trend damping, residual diagnostics, comparison with the seasonal naive forecast, and STL decomposition of the Box-Cox transformed series combined with ETS on the seasonally adjusted component.
4. **ARIMA:** automatic model selection and evaluation of differencing.
5. **Comparison:** naive, seasonal naive, ETS, ARIMA, Theta, linear regression with trend and seasonality, neural network autoregression (NNETAR), Holt-Winters variants and STL + ETS, ranked by RMSE, MAE and MAPE on the test period.

## Data Sources and Licensing

The project uses the `aus_retail` dataset from the [`tsibbledata`](https://cran.r-project.org/package=tsibbledata) R package, which contains monthly retail turnover from the Australian Bureau of Statistics (Retail Trade, Australia).

- **Series:** Victoria – Pharmaceutical, cosmetic and toiletry goods retailing (`A3349349F`)
- **Frequency:** monthly
- **Training period:** up to December 2010
- **Test period:** January 2011 to the end of the data

The series is drawn from the dataset with a fixed random seed. The data are loaded directly from the R package and are not stored in this repository.

**Attribution:** Australian Bureau of Statistics, Retail Trade, Australia, via the `tsibbledata` R package.
Own calculations and visualisations.

## Running the report

Install the required packages:

```r
install.packages(c("dplyr", "fable", "fabletools", "feasts", "ggplot2", "kableExtra",
                   "knitr", "rmarkdown", "rmdformats", "svglite", "tseries",
                   "tsibble", "tsibbledata", "urca"))
```

Then open `Prognozowanie-szeregow-czasowych.Rmd` in RStudio and click **Knit**, or run:

```r
rmarkdown::render("Prognozowanie-szeregow-czasowych.Rmd")
```

The rendered report is an HTML page with a light and dark mode, collapsible code and a table of contents.

## Course

Data mining in business (Eksploracja danych w biznesie), AGH University of Krakow, Faculty of Management, June 2026

## Authors

Wojciech Kantor, Wiktor Wójcik
