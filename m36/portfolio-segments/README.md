# Customer Segmentation

Find natural customer groups with no labels at all, then describe each group so a marketing team could use it.

## Files

- `logic.py`: the code you submit. Keep the function names.
- Data: `datasets/portfolio/customers.csv` in the repo (regenerate with `python datasets/generators/portfolio.py`).

## Steps

1. Scale the five behaviour features (they're in days, counts, dollars and shares).
2. Write `choose_k` so it picks the number of groups from a score you can defend. The grader checks it finds 4.
3. Your segments must match the hidden groups with adjusted Rand index above 0.8, and `profile` summarises each one.

## Run it

```bash
pip install numpy pandas scikit-learn
python logic.py
```

## Make it portfolio-ready

Put this folder in its own GitHub repo with a README that covers: the problem, the data, your approach, a results table, one chart, and what you'd try next.
