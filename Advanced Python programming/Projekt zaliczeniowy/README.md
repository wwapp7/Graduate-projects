![Python](../../.github/badges/python.svg) ![pandas](../../.github/badges/pandas.svg) ![Streamlit](../../.github/badges/streamlit.svg) ![Altair](../../.github/badges/altair.svg) ![Interactive Dashboards](../../.github/badges/interactive-dashboards.svg) ![Sports Analytics](../../.github/badges/sports-analytics.svg) ![Object-Oriented Programming](../../.github/badges/object-oriented-programming.svg) ![Unit Testing](../../.github/badges/unit-testing.svg) ![16 Tests Passed](../../.github/badges/16-tests-passed.svg) [![Tests](https://github.com/wwapp7/Graduate-projects/actions/workflows/football-app.yml/badge.svg?branch=main)](https://github.com/wwapp7/Graduate-projects/actions/workflows/football-app.yml)

# Football data analysis app

[View the full interactive app](https://football-data-analysis-project.streamlit.app/)

An interactive **Streamlit** dashboard for exploring match results and statistics from the top five European football leagues and testing simple betting strategies on historical Bet365 odds. The application is built with an object-oriented design and covered by unit tests. Data are downloaded on demand from [Football-Data](https://www.football-data.co.uk/), so no data are stored in the repository.

The app's interface is in Polish.

## My contribution

- Came up with the idea for the application and found the data source
- Fixed bugs in the betting simulation: the high-odds strategy no longer counts a $1 loss when no bet is placed, and matches without odds are skipped
- Wrote the description of the application and its features shown in the app
- Prepared the project for publication on GitHub after submission

## Features

The league and season are chosen in the sidebar (Premier League, Bundesliga, La Liga, Serie A and Ligue 1; seasons 2005/06 – 2025/26). The data are then shown in four tabs:

| Tab | Content |
|---|---|
| **Analiza ogólna** (overview) | Table of all matches, distribution of home wins, draws and away wins in the league, win/draw/loss record of a selected team and its cumulative points match by match |
| **Analiza statystyk** (statistics) | Average per match of goals, shots, shots on target, yellow or red cards for a selected team, and a comparison with other teams |
| **Strategie obstawiania** (betting strategies) | Number of bets, profit, ROI and capital over time for two strategies: $1 on the bookmaker's favourite in every match, or $1 on the first outcome with odds above 5 |
| **Opis** (description) | Description of the application and its functionality |

Matches without Bet365 odds are skipped in the betting simulation, and the loading time of each dataset is shown in the sidebar.

## Object-oriented design

| Class | Role |
|---|---|
| `Match` | A single match: teams, score, Bet365 odds and match statistics; computes the result and the points earned by a team |
| `MatchDataset` | A collection of matches with the list of teams |
| `DataLoader` | Downloads a season file and converts its rows into `Match` objects |
| `AnalysisBase` | Abstract base class for analyses working on a `MatchDataset` |
| `ResultsAnalysis`, `TeamStatsAnalysis`, `TeamTrendsAnalysis` | League results, team averages of match statistics and cumulative points |
| `BettingStrategy` | Abstract base class implementing the simulation, bet count, profit and ROI; subclasses only decide which outcome to bet on |
| `FavoriteStrategy`, `HighOddsStrategy` | Bet on the favourite, or on the first outcome with odds above a threshold |

The `@time_decorator` decorator measures the execution time of data loading and returns it together with the result.

## Project structure

```
.
├── app.py                      # Streamlit user interface
├── main.py                     # loads one season and prints the league results in the console
├── analysis/
│   ├── results.py              # ResultsAnalysis
│   ├── teamstats.py            # TeamStatsAnalysis
│   └── trends.py               # TeamTrendsAnalysis
├── betting/
│   ├── strategy_base.py        # BettingStrategy (abstract)
│   ├── favorite.py             # FavoriteStrategy
│   └── high_odds.py            # HighOddsStrategy
├── core/
│   ├── analysis_base.py        # AnalysisBase (abstract)
│   ├── dataset.py              # MatchDataset
│   └── match.py                # Match
├── data/
│   ├── constants.py            # leagues, seasons and statistics
│   └── loader.py               # DataLoader
├── utils/
│   └── time_decorator.py       # execution time decorator
├── tests/
│   ├── test_analysis.py
│   ├── test_betting.py
│   └── test_core.py
└── requirements.txt
```

## Unit Testing

The project includes 16 unit tests written with `pytest`.

The tests cover:

- Match results, points and match statistics
- The list of teams in a dataset
- The execution time decorator
- Data loading, including skipping empty rows and handling missing odds and statistics (the download is mocked, so no internet connection is needed)
- League results, team averages and cumulative points
- Both betting strategies: winning and losing bets, matches without a bet, skipped matches without odds, and ROI

| Metric | Result |
| :--- | ---: |
| Total tests | 16 |
| Passed | 16 |
| Failed | 0 |
| Pass rate | 100% |

To run all tests from the project directory:

```bash
python -m pytest -v
```

## Data Sources and Licensing

Match results, statistics and Bet365 odds are provided by
[Football-Data](https://www.football-data.co.uk/) (football-data.co.uk).

- **Leagues:** English Premier League (`E0`), German Bundesliga (`D1`), Spanish La Liga (`SP1`), Italian Serie A (`I1`), French Ligue 1 (`F1`)
- **Seasons:** 2005/06 – 2025/26
- **Access:** season files are downloaded by the app at runtime

No data are stored in this repository.

**Attribution:** Football-Data (football-data.co.uk) – match results, statistics and betting odds.
Own calculations and visualisations.

The betting simulation is an analytical exercise on historical data, not betting advice.

## Running the app

Requires Python 3.10 or newer and an internet connection.

```bash
pip install -r requirements.txt
streamlit run app.py
```

The app opens in the browser. Choose a league and a season in the sidebar and click **Wczytaj dane** (load data).

To load a single season in the console without the user interface, run:

```bash
python main.py
```

## Course

Advanced Python programming (Zaawansowane programowanie w języku Python), AGH University of Krakow, Faculty of Management, January 2026

## Authors

Wojciech Kantor, Wiktor Wójcik
