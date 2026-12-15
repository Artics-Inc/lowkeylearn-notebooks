# Churn Prediction

Predict which subscribers will cancel next month, from a 6,000-row dataset with a leaky column, duplicates and mixed column types. You'll pick a decision threshold that fits the business, not 0.5.

## Files

- `logic.py`: the code you submit. Keep the function names.
- Data: `datasets/portfolio/churn.csv` in the repo (regenerate with `python datasets/generators/portfolio.py`).

## Steps

1. Drop duplicate customers and the `cancel_reason` column (it's only filled in after someone leaves, so it leaks the answer).
2. Build one sklearn Pipeline: impute + scale numbers, one-hot encode categories, then a classifier.
3. Choose `THRESHOLD` so you catch most churners: the grader wants recall ≥ 0.60 and precision ≥ 0.28 on customers it holds back.

## Run it

```bash
pip install numpy pandas scikit-learn
python logic.py
```

## Make it portfolio-ready

Put this folder in its own GitHub repo with a README that covers: the problem, the data, your approach, a results table, one chart, and what you'd try next.
