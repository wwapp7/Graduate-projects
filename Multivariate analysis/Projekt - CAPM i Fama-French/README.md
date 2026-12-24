![Python](../../.github/badges/python.svg) ![pandas](../../.github/badges/pandas.svg) ![statsmodels](../../.github/badges/statsmodels.svg) ![R Markdown](../../.github/badges/r-markdown.svg) ![Financial Statistics](../../.github/badges/financial-statistics.svg) ![Regression](../../.github/badges/regression.svg) ![Backtesting](../../.github/badges/backtesting.svg) ![CAPM](../../.github/badges/capm.svg) ![Fama-French Model](../../.github/badges/fama-french-model.svg)

# Project: From CAPM to the Fama-French five-factor model

[View the full interactive HTML report](https://wwapp7.github.io/Graduate-projects/Multivariate%20analysis/Projekt%20-%20CAPM%20i%20Fama-French/CAPM-i-Fama-French.html)

A comparison of three asset pricing models – CAPM, Fama-French 3 and Fama-French 5 – in two experiments. The first uses the models to pick stocks for monthly rebalanced S&P 500 portfolios and compares them with the SPY ETF. The second checks which model best explains the returns of the resulting portfolio.

The backtest is written in Python. The report is an R Markdown document with Python code chunks (`reticulate`) and is written in Polish.

## My contribution

- Came up with the idea for the experiment
- Wrote all of the code in `main.py`: data download, backtest, model comparison and statistical tests
- Prepared the final report in R Markdown

## Key findings

| Portfolio | CAGR | Sharpe | Max drawdown | Months beating SPY |
|---|---|---|---|---|
| CAPM | 13.22% | 0.801 | −34.5% | 79/155 |
| FF3 | 15.08% | 0.915 | −30.2% | 84/155 |
| FF5 | 15.57% | 0.912 | −28.6% | 82/155 |
| SPY | 14.43% | 0.914 | −23.9% | – |

- The FF3 and FF5 portfolios earned a higher return than SPY, but with deeper drawdowns and practically the same Sharpe ratio. The advantage over SPY is not statistically significant (one-sided t-test p = 0.37 and 0.29), and the portfolios' five-factor alphas are not significant either.
- For the FF3 portfolio, FF5 has the highest adjusted R² (0.787) and the lowest AIC, while BIC prefers FF3. Adding SMB and HML to CAPM clearly improves the fit (p < 0.001), and adding RMW and CMA only marginally (p = 0.047).
- The portfolio has a market beta of about 0.87–0.90, a negative HML loading (growth stocks) and a positive RMW loading (profitable firms).

## Methods

- **Universe:** in each month only stocks that belonged to the S&P 500 at that time
- **Stock selection:** CAPM, FF3 and FF5 estimated for every stock on the previous 36 months of excess returns, ranking by the information ratio (alpha divided by the residual standard deviation), top 20 stocks, equal weights
- **Backtest:** monthly rebalancing from February 2013 to December 2025 (155 months), 0.5% transaction cost on turnover, SPY buy-and-hold as the benchmark
- **Performance:** CAGR, Sharpe and Sortino ratios on excess returns, maximum drawdown, Calmar ratio, t-test against SPY and five-factor alpha
- **Model comparison:** adjusted R², AIC, BIC, incremental F-tests, t-tests of coefficients, VIF, Shapiro–Wilk, Ljung–Box and Breusch–Pagan tests

## Limitations

Yahoo Finance has no price data for most companies that were delisted (acquisitions, bankruptcies), including firms that left the market in 2024–2025. These companies could not be included even in the months when they belonged to the index, so the results still carry some survivorship bias and may overstate the strategies' returns.

## Data

- Historical S&P 500 constituents from [fja05680/sp500](https://github.com/fja05680/sp500), downloaded at runtime
- Monthly prices of stocks and SPY from Yahoo Finance (`yfinance`), downloaded at runtime
- Fama-French five factors and the risk-free rate from the [Kenneth R. French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html), downloaded at runtime to `ff5.csv` (not stored in the repository)

The `outputs/` folder contains the backtest results used by the report. The SPY benchmark returns are not stored there, because Yahoo Finance data may not be redistributed. The report downloads them when it is rendered.

## Repository structure

```
Projekt - CAPM i Fama-French/
├── main.py                    # data download, backtest and statistical analysis
├── requirements.txt           # Python dependencies
├── CAPM-i-Fama-French.Rmd     # report (R Markdown with Python chunks → HTML)
├── CAPM-i-Fama-French.html    # rendered report
└── outputs/                   # results (CSV), charts and Excel summary
```

## Running the project

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

The backtest downloads data for about 700 tickers and takes several minutes. To render the report, install the R packages `rmarkdown`, `rmdformats`, `reticulate` and `knitr`, then run in the project folder:

```r
rmarkdown::render("CAPM-i-Fama-French.Rmd")
```

The report uses the `.venv` environment from the project folder and needs internet access to download the SPY returns.

## Course

Multivariate analysis (Analiza wielowymiarowa), AGH University of Krakow, Faculty of Management, June 2026

## Authors

Kinga Maciasz, Wojciech Kantor, Wiktor Wójcik
