"""Customer churn prediction: your graded code. Run it with `python logic.py` to see your numbers.

The grader imports these functions, trains on `datasets/portfolio/churn.csv`-style data and scores you on
customers you've never seen. Keep the function names and signatures.
"""
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

DATA = "../../datasets/portfolio/churn.csv"
TARGET = "churned"
THRESHOLD = 0.5   # choose this from the business trade-off (see the README), not by guessing


def clean(df):
    """Return a cleaned copy: drop duplicate customers and any column that leaks the answer."""
    return df.copy()


def features_and_target(df):
    """Split a cleaned table into X (feature columns only, no ids, no target) and y."""
    return df.drop(columns=[TARGET]), df[TARGET]


def build_model():
    """An UNFITTED Pipeline that prepares every column (missing values, scaling, text categories) and classifies."""
    return Pipeline([("clf", LogisticRegression(max_iter=1000))])


def predict(model, X, threshold=THRESHOLD):
    """0/1 churn predictions: 1 where the predicted probability is at least `threshold`."""
    return model.predict(X)


if __name__ == "__main__":
    from sklearn.metrics import classification_report
    from sklearn.model_selection import train_test_split

    df = clean(pd.read_csv(DATA))
    X, y = features_and_target(df)
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, stratify=y, random_state=0)
    model = build_model().fit(X_tr, y_tr)
    print(classification_report(y_te, predict(model, X_te)))
