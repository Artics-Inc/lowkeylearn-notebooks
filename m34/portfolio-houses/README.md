# House Prices

Predict sale prices for a city with five neighbourhoods. Location matters more than size, a few rows have typos, and prices are skewed.

## Files

- `logic.py`: the code you submit. Keep the function names.
- Data: `datasets/portfolio/houses.csv` in the repo (regenerate with `python datasets/generators/portfolio.py`).

## Steps

1. Remove duplicate sales and fix the `sqft` typos (values with an extra zero).
2. Engineer at least one feature (like the house's age) and encode the neighbourhood.
3. Get holdout RMSE under $50,000 and at least 50% better than always guessing the median. Tree ensembles and a log-price target help.

## Run it

```bash
pip install numpy pandas scikit-learn
python logic.py
```

## Make it portfolio-ready

Put this folder in its own GitHub repo with a README that covers: the problem, the data, your approach, a results table, one chart, and what you'd try next.
