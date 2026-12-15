# Demand Forecaster

Forecast next year's monthly bike-share riders, honestly: walk-forward validation, a seasonal-naive baseline to
beat, and a model that handles growth, seasons and one very strange month.

## Files

- `logic.py`: the code you submit. Keep the function names.
- Data: `datasets/portfolio/demand.csv` (96 months). Regenerate with `python datasets/generators/practice.py`.

## Steps

1. Write `backtest`: walk-forward folds of 12 months, each forecast only from the months before it (Module 46).
2. Run seasonal naive through it: that's the number to beat.
3. Write `forecast`. Ideas: trend plus monthly effects; a tree on lag features (Module 46) predicting the
   change; robust fitting so the strike month doesn't drag everything down.
4. Optional, ungraded: train an LSTM on windows of the series (Module 38) on your own computer with PyTorch and
   add it to your comparison table.

The grader makes fresh series from the same process and needs your average backtest MAE to be at most 80% of
seasonal naive's.

## Run it

```bash
pip install numpy pandas
python logic.py
```

## Make it portfolio-ready

Add a README with a results table (your model, seasonal naive, and the LSTM if you tried it), a chart of the
forecast against the actual months, and a note on the strike month. The data is synthetic.
