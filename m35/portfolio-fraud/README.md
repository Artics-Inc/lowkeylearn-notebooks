# Credit Card Fraud Detection

Flag fraudulent card transactions when only 1 in 100 is fraud. Accuracy is useless here; you'll work with average precision and real costs.

## Files

- `logic.py`: the code you submit. Keep the function names.
- Data: `datasets/portfolio/transactions.csv` in the repo (regenerate with `python datasets/generators/portfolio.py`).

## Steps

1. Build a pipeline that scores each transaction's fraud probability (leave `tx_id` out).
2. Reach average precision above 0.35 on transactions the grader holds back.
3. Pick the threshold that minimises cost: a missed fraud costs $200, a false alarm costs $5. Report AP, precision, recall and cost, never accuracy.

## Run it

```bash
pip install numpy pandas scikit-learn
python logic.py
```

## Make it portfolio-ready

Put this folder in its own GitHub repo with a README that covers: the problem, the data, your approach, a results table, one chart, and what you'd try next.
