import warnings
warnings.filterwarnings("ignore")

import pandas as pd
import numpy as np
import yfinance as yf
import statsmodels.api as sm
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import requests
from io import StringIO
from scipy import stats
from scipy.stats import jarque_bera, shapiro
from statsmodels.stats.outliers_influence import variance_inflation_factor
import openpyxl
import zipfile
from io import BytesIO
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.drawing.image import Image as XLImage
import os
import time
import logging


START      = "2010-01-01"
END        = "2025-12-31"
WINDOW     = 36
TOP_N      = 20
TC         = 0.005
OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_dynamic_universe() -> dict:
    SIBLIS_URL = (
        "https://raw.githubusercontent.com/fja05680/sp500/master/"
        "S%26P%20500%20Historical%20Components%20%26%20Changes.csv"
    )
    try:
        print("Pobieranie historycznych składów S&P 500 (GitHub/fja05680)...")
        r = requests.get(SIBLIS_URL, timeout=30, headers={"User-Agent": "Mozilla/5.0"})
        r.raise_for_status()

        df = pd.read_csv(StringIO(r.text))
        df.columns = [c.strip().lower() for c in df.columns]

        date_col   = [c for c in df.columns if "date"   in c][0]
        ticker_col = [c for c in df.columns if "ticker" in c or "symbol" in c][0]

        df[date_col] = pd.to_datetime(df[date_col])
        df = df.sort_values(date_col)

        universe_by_month = {}
        all_months = pd.period_range(start=START, end=END, freq="M")

        for month in all_months:
            month_ts = month.to_timestamp()
            mask = df[date_col] <= month_ts
            if mask.sum() == 0:
                continue
            latest_row  = df.loc[mask].iloc[-1]
            tickers_raw = str(latest_row[ticker_col])
            tickers = set()
            for t in tickers_raw.split(","):
                t = t.strip().replace(".", "-")
                if not t:
                    continue
                if "-" in t:
                    left, right = t.rsplit("-", 1)
                    if len(right) == 6 and right.isdigit():
                        t = left
                tickers.add(t)
            universe_by_month[month] = tickers

        total = sum(len(v) for v in universe_by_month.values())
        print(f"  Załadowano dynamiczną pulę: {len(universe_by_month)} miesięcy, "
              f"śr. {total / max(len(universe_by_month), 1):.0f} spółek/miesiąc")
        return universe_by_month, False

    except Exception as e:
        print(f"  OSTRZEŻENIE: Nie można załadować historycznych składów: {e}")
        print("  Fallback: bieżący skład S&P 500 — SURVIVORSHIP BIAS AKTYWNY")

        wiki = requests.get(
            "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies",
            headers={"User-Agent": "Mozilla/5.0"}
        )
        sp500_table = pd.read_html(StringIO(wiki.text))[0]
        current_tickers = set(
            sp500_table["Symbol"].str.replace(".", "-", regex=False).tolist()
        )
        all_months = pd.period_range(start=START, end=END, freq="M")
        universe_by_month = {m: current_tickers for m in all_months}
        return universe_by_month, True


universe_by_month, has_survivorship_bias = load_dynamic_universe()

all_tickers = set()
for tickers in universe_by_month.values():
    for t in tickers:
        if "-" in t:
            left, right = t.rsplit("-", 1)
            if len(right) == 6 and right.isdigit():
                t = left
        all_tickers.add(t)
all_tickers = sorted(all_tickers)


print("\nPobieranie cen miesięcznych z Yahoo Finance...")
print("(Może potrwać kilka minut dla ~700+ tickerów)")

BATCH_SIZE  = 50
prices_list = []

for i in range(0, len(all_tickers), BATCH_SIZE):
    batch = all_tickers[i : i + BATCH_SIZE]
    print(f"  Batch {i // BATCH_SIZE + 1}/{(len(all_tickers) - 1) // BATCH_SIZE + 1} "
          f"({len(batch)} tickerów)...")
    try:
        raw = yf.download(
            batch,
            start=START,
            end=END,
            interval="1mo",
            auto_adjust=True,
            progress=False,
            threads=False,
        )

        if raw is None or raw.empty:
            continue

        close = None

        if isinstance(raw.columns, pd.MultiIndex):
            lvl0 = raw.columns.get_level_values(0).unique().tolist()
            lvl1 = raw.columns.get_level_values(1).unique().tolist()

            if "Close" in lvl0:
                close = raw["Close"]
            elif "Close" in lvl1:
                close = raw.xs("Close", axis=1, level=1)
            elif "Adj Close" in lvl0:
                close = raw["Adj Close"]
            elif "Adj Close" in lvl1:
                close = raw.xs("Adj Close", axis=1, level=1)
        else:
            for col_name in ["Close", "Adj Close"]:
                if col_name in raw.columns:
                    close = raw[[col_name]]
                    active = [t for t in batch if t in str(raw.columns.tolist())]
                    close.columns = [active[0]] if active else [batch[0]]
                    break

        if close is None:
            print(f"    Batch {i // BATCH_SIZE + 1}: nie znaleziono kolumny Close")
            continue

        if isinstance(close, pd.Series):
            close = close.to_frame()

        close = close.dropna(axis=1, how="all")

        if not close.empty:
            prices_list.append(close)
            print(f"    OK: {close.shape[1]} spółek z danymi")

    except Exception as e:
        print(f"    Błąd batcha {i // BATCH_SIZE + 1}: {type(e).__name__}: {e}")
        continue

fetched = set()
for frame in prices_list:
    fetched |= set(frame.columns)
missing = [t for t in all_tickers if t not in fetched]

if missing:
    print(f"\nPonowna próba pobrania {len(missing)} tickerów pojedynczo...")
    logging.getLogger("yfinance").setLevel(logging.CRITICAL)
    recovered = 0
    for ticker in missing:
        time.sleep(0.5)
        try:
            raw = yf.download(ticker, start=START, end=END, interval="1mo",
                              auto_adjust=True, progress=False, threads=False)
        except Exception:
            continue
        if raw is None or raw.empty:
            continue
        if isinstance(raw.columns, pd.MultiIndex):
            if "Close" not in raw.columns.get_level_values(0):
                continue
            close = raw["Close"].iloc[:, 0]
        elif "Close" in raw.columns:
            close = raw["Close"]
        else:
            continue
        close = close.dropna()
        if not close.empty:
            prices_list.append(close.rename(ticker).to_frame())
            recovered += 1
    print(f"  Odzyskano: {recovered} z {len(missing)}")

if not prices_list:
    raise RuntimeError(
        "Nie pobrano żadnych danych cenowych. "
        "Sprawdź połączenie z internetem i dostępność Yahoo Finance."
    )

print(f"Łącznie batchów z danymi: {len(prices_list)}")

prices_raw = pd.concat(prices_list, axis=1)
prices_raw = prices_raw.loc[:, ~prices_raw.columns.duplicated()]
prices_raw = prices_raw.dropna(axis=1, how="all")

returns_raw = prices_raw.pct_change(fill_method=None).dropna(how="all")
returns_raw.index = pd.PeriodIndex(returns_raw.index, freq="M")
returns_raw = returns_raw[~returns_raw.index.duplicated(keep="last")]

print(f"Spółki po filtrze braków: {returns_raw.shape[1]}")


spy_raw    = yf.download("SPY", start=START, end=END,
                          interval="1mo", auto_adjust=True, progress=False)

if isinstance(spy_raw.columns, pd.MultiIndex):
    spy_prices = spy_raw["Close"]["SPY"]
else:
    spy_prices = spy_raw["Close"]

spy_returns       = spy_prices.pct_change()
spy_returns.index = pd.PeriodIndex(spy_returns.index, freq="M")
spy_returns       = spy_returns[~spy_returns.index.duplicated(keep="last")]


print("\nWczytywanie czynników Fama-French 5...")

FF5_URL = (
    "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/"
    "F-F_Research_Data_5_Factors_2x3_CSV.zip"
)

def download_ff5(path="ff5.csv"):
    r = requests.get(FF5_URL, timeout=60, headers={"User-Agent": "Mozilla/5.0"})
    r.raise_for_status()
    with zipfile.ZipFile(BytesIO(r.content)) as z:
        text = z.read(z.namelist()[0]).decode("latin-1")
    lines = text.splitlines()
    start = next(i for i, line in enumerate(lines) if line.replace(" ", "").startswith(",Mkt-RF"))
    monthly = [lines[start]]
    for line in lines[start + 1:]:
        first = line.split(",")[0].strip()
        if not (len(first) == 6 and first.isdigit()):
            break
        monthly.append(line)
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(monthly) + "\n")

if not os.path.exists("ff5.csv"):
    print("  Pobieranie czynników z Kenneth R. French Data Library...")
    download_ff5("ff5.csv")

ff = pd.read_csv("ff5.csv")
ff.rename(columns={ff.columns[0]: "Date"}, inplace=True)
ff["Date"]  = pd.to_datetime(ff["Date"].astype(str), format="%Y%m")
ff.index    = ff["Date"].dt.to_period("M")
ff.drop(columns=["Date"], inplace=True)
ff /= 100

print(f"  Dane FF5: {ff.index.min()} → {ff.index.max()} "
      f"({ff.index.min().year}–{ff.index.max().year}), "
      f"przycinanie do zakresu backtestu przez intersection...")


common_dates = (
    returns_raw.index
    .intersection(ff.index)
    .intersection(spy_returns.index)
)

returns_all = returns_raw.loc[common_dates]
ff          = ff.loc[common_dates]
spy_returns = spy_returns.loc[common_dates]

print(f"\nZakres danych: {common_dates.min()} → {common_dates.max()}")
print(f"Liczba miesięcy: {len(common_dates)}")


def fit_capm(y, ff_train):
    X = sm.add_constant(ff_train[["Mkt-RF"]])
    return sm.OLS(y, X).fit()

def fit_ff3(y, ff_train):
    X = sm.add_constant(ff_train[["Mkt-RF", "SMB", "HML"]])
    return sm.OLS(y, X).fit()

def fit_ff5(y, ff_train):
    X = sm.add_constant(ff_train[["Mkt-RF", "SMB", "HML", "RMW", "CMA"]])
    return sm.OLS(y, X).fit()

def compute_ir(model):
    alpha     = model.params["const"]
    resid_std = model.resid.std()
    return alpha / resid_std if resid_std != 0 else np.nan


def vif_table(ff_data, factors):
    if len(factors) < 2:
        return pd.DataFrame({
            "Factor": factors,
            "VIF":    [float("nan")],
        })
    X = sm.add_constant(ff_data[factors]).values
    return pd.DataFrame({
        "Factor": factors,
        "VIF":    [variance_inflation_factor(X, i) for i in range(1, len(factors) + 1)],
    })

def interpret_vif(v):
    if pd.isna(v): return "N/A (1 czynnik)"
    if v < 5:      return "OK"
    if v < 10:     return "Umiarkowana"
    return "Wysoka (problem)"


portfolio_capm, portfolio_ff3, portfolio_ff5 = [], [], []
dates_out = []
prev_capm, prev_ff3, prev_ff5 = set(), set(), set()

print("\nStart backtestu z dynamiczną pulą spółek (equal-weight, TOP_N={})...".format(TOP_N))

for t in range(WINDOW, len(returns_all)):

    train_idx  = returns_all.index[t - WINDOW : t]
    next_month = returns_all.index[t]

    eligible      = universe_by_month.get(next_month, set())
    available_cols = set(returns_all.columns)
    eligible_cols  = list(eligible & available_cols)

    if len(eligible_cols) < TOP_N * 2:
        continue

    ff_train = ff.loc[train_idx]

    ir_capm, ir_ff3, ir_ff5 = {}, {}, {}

    for stock in eligible_cols:
        y_raw = returns_all.loc[train_idx, stock]
        if y_raw.isna().any():
            continue
        y = y_raw - ff_train["RF"]
        try:
            ir_capm[stock] = compute_ir(fit_capm(y, ff_train))
            ir_ff3[stock]  = compute_ir(fit_ff3(y, ff_train))
            ir_ff5[stock]  = compute_ir(fit_ff5(y, ff_train))
        except Exception:
            continue

    ir_capm = {k: v for k, v in ir_capm.items() if pd.notna(v)}
    ir_ff3  = {k: v for k, v in ir_ff3.items()  if pd.notna(v)}
    ir_ff5  = {k: v for k, v in ir_ff5.items()  if pd.notna(v)}

    if len(ir_capm) < TOP_N:
        continue

    top_capm = sorted(ir_capm, key=ir_capm.get, reverse=True)[:TOP_N]
    top_ff3  = sorted(ir_ff3,  key=ir_ff3.get,  reverse=True)[:TOP_N]
    top_ff5  = sorted(ir_ff5,  key=ir_ff5.get,  reverse=True)[:TOP_N]

    curr_capm, curr_ff3, curr_ff5 = set(top_capm), set(top_ff3), set(top_ff5)

    to_capm = len(curr_capm.symmetric_difference(prev_capm)) / (2 * TOP_N)
    to_ff3  = len(curr_ff3.symmetric_difference(prev_ff3))  / (2 * TOP_N)
    to_ff5  = len(curr_ff5.symmetric_difference(prev_ff5))  / (2 * TOP_N)

    def safe_mean(tickers, month):
        cols = [s for s in tickers if s in returns_all.columns]
        if not cols:
            return np.nan
        return returns_all.loc[month, cols].mean(skipna=True)

    ret_capm = safe_mean(top_capm, next_month) - to_capm * TC
    ret_ff3  = safe_mean(top_ff3,  next_month) - to_ff3  * TC
    ret_ff5  = safe_mean(top_ff5,  next_month) - to_ff5  * TC

    if any(np.isnan([ret_capm, ret_ff3, ret_ff5])):
        continue

    portfolio_capm.append(ret_capm)
    portfolio_ff3.append(ret_ff3)
    portfolio_ff5.append(ret_ff5)
    dates_out.append(next_month)

    prev_capm, prev_ff3, prev_ff5 = curr_capm, curr_ff3, curr_ff5

print(f"Backtest zakończony. Liczba miesięcy w wynikach: {len(dates_out)}")


results = pd.DataFrame(
    {"CAPM": portfolio_capm, "FF3": portfolio_ff3, "FF5": portfolio_ff5},
    index=dates_out
)
results["SPY"] = spy_returns.loc[results.index].values

rf_test = ff.loc[results.index, "RF"]

wealth = (1 + results).cumprod()
years  = len(results) / 12

def cagr(wealth_series):
    return wealth_series.iloc[-1] ** (1 / years) - 1

def sharpe(series):
    excess = series - rf_test
    return (excess.mean() / excess.std()) * np.sqrt(12)

def max_dd(wealth_series):
    return (wealth_series / wealth_series.cummax() - 1).min()

def sortino(series):
    excess   = series - rf_test
    downside = np.sqrt((np.minimum(excess, 0) ** 2).mean()) * np.sqrt(12)
    return (excess.mean() * 12) / downside if downside != 0 else np.nan

def calmar(monthly_returns, wealth_series):
    return cagr(wealth_series) / abs(max_dd(wealth_series))

metrics = pd.DataFrame(index=["CAPM", "FF3", "FF5", "SPY"])
for col in metrics.index:
    metrics.loc[col, "CAGR"]            = cagr(wealth[col])
    metrics.loc[col, "Sharpe"]          = sharpe(results[col])
    metrics.loc[col, "Sortino"]         = sortino(results[col])
    metrics.loc[col, "Max Drawdown"]    = max_dd(wealth[col])
    metrics.loc[col, "Calmar"]          = calmar(results[col], wealth[col])
    metrics.loc[col, "Końcowa wartość"] = wealth[col].iloc[-1]

print("\n" + "=" * 60)
print("METRYKI PORTFELI")
print("=" * 60)
print(metrics.round(4).to_string())


print("\n" + "=" * 60)
print("ANALIZA STATYSTYCZNA MODELI (portfel FF3 jako przykład)")
print("=" * 60)

ff_test   = ff.loc[results.index]
portfolio = results["FF3"]
y_excess  = portfolio.values - ff_test["RF"].values

models_fit = {
    "CAPM": fit_capm(pd.Series(y_excess, index=results.index), ff_test),
    "FF3":  fit_ff3(pd.Series(y_excess, index=results.index), ff_test),
    "FF5":  fit_ff5(pd.Series(y_excess, index=results.index), ff_test),
}


comparison_rows = []
for name, m in models_fit.items():
    comparison_rows.append({
        "Model":    name,
        "Alpha_m%": m.params["const"] * 100,
        "Alpha_t":  m.tvalues["const"],
        "Alpha_p":  m.pvalues["const"],
        "R2":       m.rsquared,
        "Adj_R2":   m.rsquared_adj,
        "AIC":      m.aic,
        "BIC":      m.bic,
        "F_stat":   m.fvalue,
        "F_p":      m.f_pvalue,
        "N":        int(m.nobs),
    })

model_comparison = pd.DataFrame(comparison_rows).set_index("Model")
print("\n--- Porównanie modeli ---")
print(model_comparison.round(4).to_string())


factor_tables = {}
for name, m in models_fit.items():
    ft = pd.DataFrame({
        "Współczynnik": m.params,
        "Błąd std":     m.bse,
        "t-stat":       m.tvalues,
        "p-value":      m.pvalues,
        "Istotny (5%)": m.pvalues < 0.05,
    })
    factor_tables[name] = ft
    print(f"\n--- Czynniki modelu {name} ---")
    print(ft.round(4).to_string())


def incremental_f_test(restricted_model, unrestricted_model):
    rss_r = restricted_model.ssr
    rss_u = unrestricted_model.ssr
    df_r  = restricted_model.df_resid
    df_u  = unrestricted_model.df_resid
    q     = df_r - df_u
    if q <= 0:
        return np.nan, np.nan
    f_stat = ((rss_r - rss_u) / q) / (rss_u / df_u)
    p_val  = 1 - stats.f.cdf(f_stat, q, df_u)
    return f_stat, p_val

f_ff3_vs_capm_stat, f_ff3_vs_capm_p = incremental_f_test(models_fit["CAPM"], models_fit["FF3"])
f_ff5_vs_ff3_stat,  f_ff5_vs_ff3_p  = incremental_f_test(models_fit["FF3"],  models_fit["FF5"])

incremental_f = pd.DataFrame({
    "Test":    ["FF3 vs CAPM (SMB+HML=0)", "FF5 vs FF3 (RMW+CMA=0)"],
    "F-stat":  [f_ff3_vs_capm_stat, f_ff5_vs_ff3_stat],
    "p-value": [f_ff3_vs_capm_p,    f_ff5_vs_ff3_p],
    "Wniosek": [
        "SMB+HML są istotne"  if f_ff3_vs_capm_p < 0.05 else "SMB+HML nieistotne",
        "RMW+CMA są istotne"  if f_ff5_vs_ff3_p  < 0.05 else "RMW+CMA nieistotne",
    ]
})
print("\n--- Przyrostowe F-testy ---")
print(incremental_f.to_string(index=False))


assumptions_rows = []
for name, m in models_fit.items():
    resid = m.resid.values
    n     = len(resid)

    jb_stat, jb_p = jarque_bera(resid)
    sw_stat, sw_p = shapiro(resid) if n <= 5000 else (np.nan, np.nan)
    dw            = sm.stats.stattools.durbin_watson(resid)

    try:
        bp_lm, bp_p, _, _ = sm.stats.diagnostic.het_breuschpagan(resid, m.model.exog)
    except Exception:
        bp_lm = bp_p = np.nan

    try:
        lb_res  = sm.stats.diagnostic.acorr_ljungbox(resid, lags=[12], return_df=True)
        lb_stat = float(lb_res["lb_stat"].iloc[0])
        lb_p    = float(lb_res["lb_pvalue"].iloc[0])
    except Exception:
        lb_stat = lb_p = np.nan

    assumptions_rows.append({
        "Model":           name,
        "JB_stat":         round(jb_stat, 3),
        "JB_p":            round(jb_p, 4),
        "JB_OK (p>0.05)":  jb_p > 0.05,
        "SW_stat":         round(sw_stat, 4) if not np.isnan(sw_stat) else "n/a",
        "SW_p":            round(sw_p,    4) if not np.isnan(sw_p)    else "n/a",
        "Durbin-Watson":   round(dw, 3),
        "DW_OK (1.5-2.5)": 1.5 < dw < 2.5,
        "LjungBox_12_p":   round(lb_p, 4) if not np.isnan(lb_p) else "n/a",
        "LB_OK (p>0.05)":  lb_p > 0.05    if not np.isnan(lb_p) else "n/a",
        "BP_p":            round(bp_p, 4) if not np.isnan(bp_p) else "n/a",
        "BP_OK (p>0.05)":  bp_p > 0.05   if not np.isnan(bp_p) else "n/a",
    })

assumptions_df = pd.DataFrame(assumptions_rows).set_index("Model")
print("\n--- Testy założeń modeli ---")
print(assumptions_df.to_string())


vif_capm = vif_table(ff_test, ["Mkt-RF"])
vif_ff3  = vif_table(ff_test, ["Mkt-RF", "SMB", "HML"])
vif_ff5  = vif_table(ff_test, ["Mkt-RF", "SMB", "HML", "RMW", "CMA"])

for name, vdf in [("CAPM", vif_capm), ("FF3", vif_ff3), ("FF5", vif_ff5)]:
    vdf["Interpretacja"] = vdf["VIF"].apply(interpret_vif)
    print(f"\n--- VIF: {name} ---")
    print(vdf.round(3).to_string(index=False))


print("\n--- Test 1: Czy portfele biją SPY? (t-test) ---")
test1_rows = []
for col in ["CAPM", "FF3", "FF5"]:
    diff = results[col] - results["SPY"]
    t, p = stats.ttest_1samp(diff, popmean=0)
    p1   = p / 2 if t > 0 else 1 - p / 2
    test1_rows.append({
        "Portfel":               col,
        "Śr. przewaga roczna %": diff.mean() * 12 * 100,
        "t-stat":                round(t, 3),
        "p (dwustronny)":        round(p, 4),
        "p (jednostronny)":      round(p1, 4),
        "Istotny (p<0.05)":      p1 < 0.05,
    })
test1_df = pd.DataFrame(test1_rows).set_index("Portfel")
print(test1_df.to_string())

print("\n--- Test 2: Alpha portfela wg FF5 ---")
test2_rows = []
ff_aligned = ff.loc[results.index]
for col in ["CAPM", "FF3", "FF5"]:
    excess = results[col].values - ff_aligned["RF"].values
    X      = sm.add_constant(ff_aligned[["Mkt-RF", "SMB", "HML", "RMW", "CMA"]].values)
    m      = sm.OLS(excess, X).fit()
    a, t, p = m.params[0], m.tvalues[0], m.pvalues[0]
    p1 = p / 2 if t > 0 else 1 - p / 2
    test2_rows.append({
        "Portfel":            col,
        "Alpha miesięczne %": a * 100,
        "Alpha roczne %":     a * 12 * 100,
        "t-stat":             round(t, 3),
        "p (jednostronny)":   round(p1, 4),
        "R²":                 round(m.rsquared, 3),
        "Istotny (p<0.05)":   p1 < 0.05,
    })
test2_df = pd.DataFrame(test2_rows).set_index("Portfel")

results.index = results.index.astype(str)
results.drop(columns="SPY").to_csv(f"{OUTPUT_DIR}/zwroty_portfeli.csv", index_label="Miesiac")
results.index = pd.PeriodIndex(results.index, freq="M")
metrics.to_csv(f"{OUTPUT_DIR}/metryki_portfeli.csv", index_label="Portfel")
model_comparison.to_csv(f"{OUTPUT_DIR}/porownanie_modeli.csv")
pd.concat(factor_tables, names=["Model", "Parametr"]).to_csv(f"{OUTPUT_DIR}/wspolczynniki_modeli.csv")
incremental_f.to_csv(f"{OUTPUT_DIR}/testy_f.csv", index=False)
assumptions_df.to_csv(f"{OUTPUT_DIR}/testy_zalozen.csv")
pd.concat({"FF3": vif_ff3, "FF5": vif_ff5}, names=["Model", "Nr"]).to_csv(f"{OUTPUT_DIR}/vif.csv")
test1_df.to_csv(f"{OUTPUT_DIR}/test_vs_spy.csv")
test2_df.to_csv(f"{OUTPUT_DIR}/alfa_ff5.csv")
pd.Series({"liczba_spolek": returns_all.shape[1]}).to_csv(f"{OUTPUT_DIR}/info.csv", header=["Wartosc"])
print(test2_df.to_string())


print("\nGenerowanie wykresów...")

COLORS = {"CAPM": "#9E9E9E", "FF3": "#2196F3", "FF5": "#E91E63", "SPY": "#FF9800"}
LW     = {"CAPM": 1.3,       "FF3": 2.1,        "FF5": 2.3,       "SPY": 1.6}
LS     = {"CAPM": "--",      "FF3": "-",         "FF5": "-",       "SPY": ":"}

x_labels = [str(p) for p in wealth.index]
step     = max(1, len(wealth) // 10)

fig, ax = plt.subplots(figsize=(14, 6))
for col in wealth.columns:
    ax.plot(x_labels, wealth[col], label=col, color=COLORS[col], lw=LW[col], ls=LS[col])
    ax.annotate(
        f"{col}  {wealth[col].iloc[-1]:.2f}x",
        xy=(x_labels[-1], wealth[col].iloc[-1]),
        xytext=(5, 0), textcoords="offset points",
        va="center", fontsize=9, color=COLORS[col]
    )
ax.set_xticks(range(0, len(wealth), step))
ax.set_xticklabels([x_labels[i] for i in range(0, len(wealth), step)],
                    rotation=45, ha="right")
sb_note = " ⚠ SURVIVORSHIP BIAS" if has_survivorship_bias else " ✓ dynamiczna pula"
ax.set_title(f"Backtest: CAPM vs FF3 vs FF5 — selekcja wg IR, equal-weight{sb_note}", fontsize=13)
ax.set_ylabel("Wartość portfela (start = 1)")
ax.legend(); ax.grid(True, alpha=0.35)
plt.tight_layout()
chart1_path = f"{OUTPUT_DIR}/wykres1_portfele.png"
plt.savefig(chart1_path, dpi=150); plt.close()

fig, ax = plt.subplots(figsize=(14, 5))
for col in results.columns:
    excess_col  = results[col] - rf_test
    roll_sharpe = (
        excess_col.rolling(12).mean() / excess_col.rolling(12).std()
    ) * np.sqrt(12)
    ax.plot(x_labels, roll_sharpe, label=col, color=COLORS[col], lw=LW[col], ls=LS[col])
ax.axhline(0, color="black", lw=0.8, ls="--")
ax.set_xticks(range(0, len(wealth), step))
ax.set_xticklabels([x_labels[i] for i in range(0, len(wealth), step)],
                    rotation=45, ha="right")
ax.set_title("Rolling 12-miesięczne Sharpe Ratio", fontsize=13)
ax.set_ylabel("Sharpe Ratio (annualizowane)")
ax.legend(); ax.grid(True, alpha=0.35)
plt.tight_layout()
chart2_path = f"{OUTPUT_DIR}/wykres2_rolling_sharpe.png"
plt.savefig(chart2_path, dpi=150); plt.close()

fig = plt.figure(figsize=(15, 10))
gs  = gridspec.GridSpec(3, 3, figure=fig, hspace=0.5, wspace=0.4)
for row_idx, (name, m) in enumerate(models_fit.items()):
    resid = m.resid.values
    color = list(COLORS.values())[row_idx]
    ax1 = fig.add_subplot(gs[row_idx, 0])
    ax1.hist(resid, bins=20, color=color, edgecolor="white", alpha=0.8)
    ax1.set_title(f"{name}: Histogram residuów"); ax1.set_xlabel("Residuum")
    ax2 = fig.add_subplot(gs[row_idx, 1])
    sm.qqplot(resid, line="s", ax=ax2, alpha=0.6, markerfacecolor=color)
    ax2.set_title(f"{name}: Q-Q plot")
    ax3 = fig.add_subplot(gs[row_idx, 2])
    ax3.plot(resid, color=color, lw=0.8)
    ax3.axhline(0, color="black", lw=0.7, ls="--")
    ax3.set_title(f"{name}: Residua w czasie"); ax3.set_xlabel("Miesiąc")
fig.suptitle("Diagnostyka residuów modeli (portfel FF3)", fontsize=14, y=1.01)
plt.tight_layout()
chart3_path = f"{OUTPUT_DIR}/wykres3_diagnostyka_residuow.png"
plt.savefig(chart3_path, dpi=150, bbox_inches="tight"); plt.close()

fig, ax = plt.subplots(figsize=(14, 5))
for col in wealth.columns:
    dd = wealth[col] / wealth[col].cummax() - 1
    ax.fill_between(x_labels, dd, 0, color=COLORS[col], alpha=0.25, label=col)
    ax.plot(x_labels, dd, color=COLORS[col], lw=0.8)
ax.set_xticks(range(0, len(wealth), step))
ax.set_xticklabels([x_labels[i] for i in range(0, len(wealth), step)],
                    rotation=45, ha="right")
ax.set_title("Drawdown portfeli", fontsize=13)
ax.set_ylabel("Drawdown")
ax.legend(); ax.grid(True, alpha=0.35)
plt.tight_layout()
chart4_path = f"{OUTPUT_DIR}/wykres4_drawdown.png"
plt.savefig(chart4_path, dpi=150); plt.close()

print("Wykresy zapisane.")


print("\nGenerowanie raportu Excel...")

from openpyxl import Workbook

wb = Workbook()

HDR_FILL   = PatternFill("solid", start_color="1F3864", end_color="1F3864")
HDR_FONT   = Font(bold=True, color="FFFFFF", size=11, name="Arial")
SUB_FILL   = PatternFill("solid", start_color="D6E4F0", end_color="D6E4F0")
SUB_FONT   = Font(bold=True, size=10, name="Arial")
GOOD_FILL  = PatternFill("solid", start_color="C6EFCE", end_color="C6EFCE")
BAD_FILL   = PatternFill("solid", start_color="FFC7CE", end_color="FFC7CE")
NEUT_FILL  = PatternFill("solid", start_color="FFEB9C", end_color="FFEB9C")
TITLE_FONT = Font(bold=True, size=13, name="Arial")

thin   = Side(style="thin", color="CCCCCC")
border = Border(left=thin, right=thin, top=thin, bottom=thin)

def write_header(ws, row, col, text, span=1):
    cell = ws.cell(row=row, column=col, value=text)
    cell.fill      = HDR_FILL
    cell.font      = HDR_FONT
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    cell.border    = border
    if span > 1:
        ws.merge_cells(start_row=row, start_column=col,
                       end_row=row,   end_column=col + span - 1)

def write_cell(ws, row, col, value, bold=False, fill=None, fmt=None, align="center"):
    cell = ws.cell(row=row, column=col, value=value)
    cell.font      = Font(bold=bold, size=10, name="Arial")
    cell.alignment = Alignment(horizontal=align, vertical="center")
    cell.border    = border
    if fill: cell.fill = fill
    if fmt:  cell.number_format = fmt
    return cell

def write_subheader(ws, row, col, text, ncols=1):
    cell = ws.cell(row=row, column=col, value=text)
    cell.fill      = SUB_FILL
    cell.font      = SUB_FONT
    cell.alignment = Alignment(horizontal="left", vertical="center")
    cell.border    = border
    if ncols > 1:
        ws.merge_cells(start_row=row, start_column=col,
                       end_row=row,   end_column=col + ncols - 1)

def autowidth(ws, min_w=10, max_w=40):
    for col_cells in ws.columns:
        length = max(
            (len(str(c.value)) if c.value is not None else 0)
            for c in col_cells
        )
        ws.column_dimensions[
            get_column_letter(col_cells[0].column)
        ].width = min(max(length + 2, min_w), max_w)

ws1 = wb.active
ws1.title = "Podsumowanie"
ws1.row_dimensions[1].height = 30

ws1.cell(row=1, column=1, value="Backtest portfela: CAPM vs FF3 vs FF5 (equal-weight, selekcja wg IR)").font = TITLE_FONT
ws1.merge_cells("A1:H1")
ws1.cell(row=1, column=1).alignment = Alignment(horizontal="center", vertical="center")

sb_text = ("⚠ UWAGA: Używany bieżący skład S&P 500 — wyniki zawyżone (survivorship bias)"
           if has_survivorship_bias
           else "Dynamiczna pula spółek (historyczne składy S&P 500); spółki bez notowań w Yahoo Finance są pominięte, więc survivorship bias jest ograniczony, ale nie wyeliminowany")
ws1.cell(row=2, column=1, value=sb_text)
ws1.merge_cells("A2:H2")
ws1.cell(row=2, column=1).font = Font(
    bold=True, size=10, name="Arial",
    color="FF0000" if has_survivorship_bias else "006400"
)

r = 4
write_subheader(ws1, r, 1, "Metryki portfeli", 8)
r += 1
for ci, h in enumerate(["Portfel", "CAGR", "Sharpe", "Sortino",
                          "Max Drawdown", "Calmar", "Końcowa wartość",
                          "Wygranych miesięcy vs SPY"], 1):
    write_header(ws1, r, ci, h)

r += 1
for port in ["CAPM", "FF3", "FF5", "SPY"]:
    beats = (results[port] > results["SPY"]).sum() if port != "SPY" else "-"
    beats_pct = (f"{beats}/{len(results)} ({beats / len(results) * 100:.1f}%)"
                 if port != "SPY" else "-")
    vals = [port,
            metrics.loc[port, "CAGR"],
            metrics.loc[port, "Sharpe"],
            metrics.loc[port, "Sortino"],
            metrics.loc[port, "Max Drawdown"],
            metrics.loc[port, "Calmar"],
            metrics.loc[port, "Końcowa wartość"],
            beats_pct]
    fmts = [None, "0.00%", "0.000", "0.000", "0.00%", "0.000", "0.00x", None]
    fill = SUB_FILL if port == "SPY" else None
    for ci, (v, f) in enumerate(zip(vals, fmts), 1):
        write_cell(ws1, r, ci, v, fmt=f, fill=fill)
    r += 1

r += 1
write_subheader(ws1, r, 1, "Miesięczne zwroty portfeli", 4)
r += 1
for ci, h in enumerate(["Data", "CAPM", "FF3", "FF5"], 1):
    write_header(ws1, r, ci, h)
r += 1
for date, row_data in results.iterrows():
    write_cell(ws1, r, 1, str(date))
    for ci, col in enumerate(["CAPM", "FF3", "FF5"], 2):
        write_cell(ws1, r, ci, row_data[col], fmt="0.00%")
    r += 1

autowidth(ws1)

ws2 = wb.create_sheet("Analiza modeli")
ws2.cell(row=1, column=1, value="Analiza modeli: CAPM vs FF3 vs FF5").font = TITLE_FONT
ws2.merge_cells("A1:K1")
ws2.cell(row=1, column=1).alignment = Alignment(horizontal="center")

r = 3
write_subheader(ws2, r, 1, "Porównanie modeli — dopasowanie i jakość", 11)
r += 1
for ci, h in enumerate(["Model", "Alpha m%", "Alpha t", "Alpha p",
                          "R²", "Adj R²", "AIC", "BIC",
                          "F-stat", "F-p", "N obs"], 1):
    write_header(ws2, r, ci, h)
r += 1
best_adj_r2 = max(comparison_rows, key=lambda x: x["Adj_R2"])["Model"]
for crow in comparison_rows:
    fill = GOOD_FILL if crow["Model"] == best_adj_r2 else None
    for ci, (v, f) in enumerate(zip(
        [crow["Model"], crow["Alpha_m%"], crow["Alpha_t"], crow["Alpha_p"],
         crow["R2"], crow["Adj_R2"], crow["AIC"], crow["BIC"],
         crow["F_stat"], crow["F_p"], crow["N"]],
        [None, "0.0000%", "0.000", "0.0000",
         "0.0000", "0.0000", "0.00", "0.00",
         "0.00", "0.0000", "0"]
    ), 1):
        write_cell(ws2, r, ci, v, fmt=f, fill=fill)
    r += 1

r += 1
ws2.cell(row=r, column=1,
         value="* Zielone tło = model z najwyższym Adj R². Alpha p < 0.05 → istotne odchylenie od zerowej alfy.")
ws2.merge_cells(f"A{r}:K{r}")
ws2.cell(row=r, column=1).font = Font(italic=True, size=9, name="Arial")

r += 2
write_subheader(ws2, r, 1, "Przyrostowe F-testy (czy dodatkowe czynniki wnoszą?)", 4)
r += 1
for ci, h in enumerate(["Test", "F-stat", "p-value", "Wniosek"], 1):
    write_header(ws2, r, ci, h)
r += 1
for _, frow in incremental_f.iterrows():
    fill = GOOD_FILL if frow["p-value"] < 0.05 else NEUT_FILL
    write_cell(ws2, r, 1, frow["Test"],    align="left")
    write_cell(ws2, r, 2, frow["F-stat"],  fmt="0.000")
    write_cell(ws2, r, 3, frow["p-value"], fmt="0.0000")
    write_cell(ws2, r, 4, frow["Wniosek"], fill=fill, align="left")
    r += 1

r += 2
write_subheader(ws2, r, 1, "Czynniki modeli — t-testy istotności", 7)
r += 1
for ci, h in enumerate(["Model", "Czynnik", "Współczynnik",
                          "Błąd std", "t-stat", "p-value", "Istotny?"], 1):
    write_header(ws2, r, ci, h)
r += 1
for name, ft in factor_tables.items():
    for factor_name, frow in ft.iterrows():
        sig  = frow["Istotny (5%)"]
        fill = GOOD_FILL if sig else BAD_FILL
        write_cell(ws2, r, 1, name)
        write_cell(ws2, r, 2, factor_name,          align="left")
        write_cell(ws2, r, 3, frow["Współczynnik"], fmt="0.0000")
        write_cell(ws2, r, 4, frow["Błąd std"],     fmt="0.0000")
        write_cell(ws2, r, 5, frow["t-stat"],       fmt="0.000")
        write_cell(ws2, r, 6, frow["p-value"],      fmt="0.0000")
        write_cell(ws2, r, 7, "TAK" if sig else "NIE", fill=fill)
        r += 1

r += 2
write_subheader(ws2, r, 1, "Analiza multikolinearności czynników — VIF", 4)
r += 1
ws2.cell(row=r, column=1,
         value="VIF: < 5 = brak problemu  |  5–10 = umiarkowana kolinearność  |  > 10 = wysoka → wyniki modelu mogą być niestabilne")
ws2.merge_cells(f"A{r}:D{r}")
ws2.cell(row=r, column=1).font = Font(italic=True, size=9, name="Arial", color="444444")
r += 1
for ci, h in enumerate(["Model", "Czynnik", "VIF", "Interpretacja"], 1):
    write_header(ws2, r, ci, h)
r += 1
for name, vdf in [("CAPM", vif_capm), ("FF3", vif_ff3), ("FF5", vif_ff5)]:
    for _, vrow in vdf.iterrows():
        vif_val = vrow["VIF"]
        interp  = interpret_vif(vif_val)
        fill    = GOOD_FILL if vif_val < 5 else (NEUT_FILL if vif_val < 10 else BAD_FILL)
        write_cell(ws2, r, 1, name)
        write_cell(ws2, r, 2, vrow["Factor"], align="left")
        write_cell(ws2, r, 3, vif_val,        fmt="0.000")
        write_cell(ws2, r, 4, interp,         fill=fill, align="left")
        r += 1

autowidth(ws2)

ws3 = wb.create_sheet("Testy założeń")
ws3.cell(row=1, column=1,
         value="Testy założeń modeli regresji (portfel FF3)").font = TITLE_FONT
ws3.merge_cells("A1:M1")
ws3.cell(row=1, column=1).alignment = Alignment(horizontal="center")

r = 3
write_subheader(ws3, r, 1, "Objaśnienia testów", 2)
r += 1
for test_name, desc in [
    ("Jarque-Bera (JB)",      "Test normalności residuów. H0: residua są normalnie rozłożone. p > 0.05 → brak podstaw do odrzucenia normalności."),
    ("Shapiro-Wilk (SW)",     "Alternatywny test normalności (dokładniejszy dla małych prób). p > 0.05 → normalność."),
    ("Durbin-Watson (DW)",    "Test autokorelacji residuów. Wartość ~2 = brak autokorelacji. <1.5 lub >2.5 = problem."),
    ("Ljung-Box (LB lag=12)", "Test autokorelacji (łączny, lag 1–12). H0: brak autokorelacji. p > 0.05 = OK."),
    ("Breusch-Pagan (BP)",    "Test heteroskedastyczności. H0: wariancja residuów jest stała. p > 0.05 = homoskedastyczność."),
]:
    write_cell(ws3, r, 1, test_name, bold=True, align="left")
    write_cell(ws3, r, 2, desc, align="left")
    ws3.row_dimensions[r].height = 30
    r += 1

r += 1
write_subheader(ws3, r, 1, "Wyniki testów", 12)
r += 1
for ci, h in enumerate([
    "Model",
    "JB stat", "JB p", "JB OK?",
    "SW stat", "SW p",
    "DW", "DW OK?",
    "LB(12) p", "LB OK?",
    "BP p", "BP OK?",
], 1):
    write_header(ws3, r, ci, h)
r += 1

def bool_fill(val):
    if val == "n/a": return NEUT_FILL
    return GOOD_FILL if val else BAD_FILL

for name, arow in assumptions_df.iterrows():
    write_cell(ws3, r, 1,  name)
    write_cell(ws3, r, 2,  arow["JB_stat"],         fmt="0.000")
    write_cell(ws3, r, 3,  arow["JB_p"],             fmt="0.0000")
    write_cell(ws3, r, 4,  "OK" if arow["JB_OK (p>0.05)"] else "NARUSZENIE",
               fill=bool_fill(arow["JB_OK (p>0.05)"]))
    write_cell(ws3, r, 5,  arow["SW_stat"] if arow["SW_stat"] != "n/a" else "-",
               fmt="0.0000" if arow["SW_stat"] != "n/a" else None)
    write_cell(ws3, r, 6,  arow["SW_p"]    if arow["SW_p"]    != "n/a" else "-",
               fmt="0.0000" if arow["SW_p"] != "n/a"    else None)
    write_cell(ws3, r, 7,  arow["Durbin-Watson"],    fmt="0.000")
    write_cell(ws3, r, 8,  "OK" if arow["DW_OK (1.5-2.5)"] else "NARUSZENIE",
               fill=bool_fill(arow["DW_OK (1.5-2.5)"]))
    write_cell(ws3, r, 9,  arow["LjungBox_12_p"] if arow["LjungBox_12_p"] != "n/a" else "-",
               fmt="0.0000" if arow["LjungBox_12_p"] != "n/a" else None)
    write_cell(ws3, r, 10, "OK" if arow["LB_OK (p>0.05)"] is True else
               ("n/a" if arow["LB_OK (p>0.05)"] == "n/a" else "NARUSZENIE"),
               fill=bool_fill(arow["LB_OK (p>0.05)"]))
    write_cell(ws3, r, 11, arow["BP_p"] if arow["BP_p"] != "n/a" else "-",
               fmt="0.0000" if arow["BP_p"] != "n/a" else None)
    write_cell(ws3, r, 12, "OK" if arow["BP_OK (p>0.05)"] is True else
               ("n/a" if arow["BP_OK (p>0.05)"] == "n/a" else "NARUSZENIE"),
               fill=bool_fill(arow["BP_OK (p>0.05)"]))
    r += 1

r += 1
ws3.cell(row=r, column=1,
         value="Interpretacja: zielone = założenie spełnione, "
               "czerwone = naruszenie (wyniki mogą być niespójne), "
               "żółte = brak danych").font = Font(italic=True, size=9, name="Arial")
ws3.merge_cells(f"A{r}:L{r}")

autowidth(ws3)

ws4 = wb.create_sheet("Wykresy")
ws4.cell(row=1, column=1, value="Wykresy backtestu").font = TITLE_FONT

for idx, (path, anchor, h) in enumerate([
    (chart1_path, "A3",   380),
    (chart2_path, "A33",  380),
    (chart3_path, "A63",  660),
    (chart4_path, "A108", 380),
]):
    if os.path.exists(path):
        img = XLImage(path)
        img.width  = 900
        img.height = h
        ws4.add_image(img, anchor)

ws5 = wb.create_sheet("Dane surowe")
ws5.cell(row=1, column=1,
         value="Miesięczne zwroty i wartości portfeli").font = TITLE_FONT

r = 3
for ci, h in enumerate(["Data", "CAPM ret", "FF3 ret", "FF5 ret",
                          "CAPM wealth", "FF3 wealth", "FF5 wealth"], 1):
    write_header(ws5, r, ci, h)
r += 1
for date in results.index:
    row_r = results.loc[date]
    row_w = wealth.loc[date]
    vals  = [str(date),
             row_r["CAPM"], row_r["FF3"], row_r["FF5"],
             row_w["CAPM"], row_w["FF3"], row_w["FF5"]]
    fmts  = [None, "0.00%", "0.00%", "0.00%",
             "0.0000", "0.0000", "0.0000"]
    for ci, (v, f) in enumerate(zip(vals, fmts), 1):
        write_cell(ws5, r, ci, v, fmt=f)
    r += 1

autowidth(ws5)

xlsx_path = f"{OUTPUT_DIR}/backtest_raport.xlsx"
wb.save(xlsx_path)
print(f"Raport Excel zapisany: {xlsx_path}")

print("\n" + "=" * 60)
print("ZAKOŃCZONO — pliki wyjściowe:")
print(f"  {OUTPUT_DIR}/backtest_raport.xlsx")
print(f"  {OUTPUT_DIR}/wykres1_portfele.png")
print(f"  {OUTPUT_DIR}/wykres2_rolling_sharpe.png")
print(f"  {OUTPUT_DIR}/wykres3_diagnostyka_residuow.png")
print(f"  {OUTPUT_DIR}/wykres4_drawdown.png")
print("=" * 60)