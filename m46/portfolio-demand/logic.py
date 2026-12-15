"""Demand forecaster: your graded code. Run `python logic.py` to backtest your forecast against seasonal naive.

Monthly bike-share riders (thousands) with growth, a summer peak, a December dip, noise and one strike month.
The grader generates fresh series from the same process and checks your backtest is walk-forward and that your
forecast beats seasonal naive. Keep the function names and signatures.
"""
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).parent
DATA = HERE / ".." / ".." / "datasets" / "portfolio" / "demand.csv"
SEASON = 12


def load(path=DATA):
    """The riders column as a monthly pandas Series with a date index."""
    df = pd.read_csv(path, parse_dates=["month"])
    return df.set_index("month")["riders"].asfreq("MS")


def seasonal_naive(history, horizon, season=SEASON):
    """The baseline: repeat the last `season` values."""
    last = np.asarray(history, float)[-season:]
    return np.array([last[i % season] for i in range(horizon)])


def forecast(history, horizon=SEASON):
    """Your forecast for the next `horizon` months from `history` (a 1-D array). Beat seasonal naive."""
    return seasonal_naive(history, horizon)


def mae(y, yhat):
    return float(np.mean(np.abs(np.asarray(y, float) - np.asarray(yhat, float))))


def backtest(y, forecast_fn, n_folds=3, horizon=SEASON):
    """Walk-forward backtest. The last n_folds * horizon months are tested in blocks of `horizon`, in order. For each
    block call forecast_fn(everything before the block, horizon) and record the MAE. Return the list of MAEs."""
    return []


if __name__ == "__main__":
    y = load().to_numpy()
    mine = backtest(y, forecast)
    base = backtest(y, seasonal_naive)
    print("fold MAE  yours:", np.round(mine, 2), " seasonal naive:", np.round(base, 2))
    if mine and base:
        print(f"average  yours {np.mean(mine):.2f}  vs  seasonal naive {np.mean(base):.2f}")
