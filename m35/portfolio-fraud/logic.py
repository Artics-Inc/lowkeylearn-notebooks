"""Credit card fraud detection: your graded code. Run `python logic.py` to see your numbers.

About 1 in 100 transactions is fraud, so a model that says "never fraud" is 99% accurate and useless.
The grader scores you with average precision (PR AUC) on transactions you've never seen, and checks your
threshold against the costs below. Keep the function names and signatures.
"""
import numpy as np
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.pipeline import Pipeline

DATA = "../../datasets/portfolio/transactions.csv"
TARGET = "is_fraud"
COST_MISSED_FRAUD = 200   # dollars lost when fraud gets through
COST_FALSE_ALARM = 5      # cost of a blocked card and a support call


def features_and_target(df):
    """X (no id, no target) and y."""
    return df.drop(columns=[TARGET]), df[TARGET]


def build_model():
    """An UNFITTED pipeline that prepares the columns and outputs fraud probabilities."""
    return Pipeline([("clf", DummyClassifier(strategy="most_frequent"))])


def fraud_scores(model, X):
    """Probability of fraud for each transaction."""
    return model.predict_proba(X)[:, 1]


def pick_threshold(y_true, scores, cost_fn=COST_MISSED_FRAUD, cost_fp=COST_FALSE_ALARM):
    """The threshold in 0.00, 0.01, ..., 1.00 with the lowest total cost (flag when score >= threshold)."""
    return 0.5


def evaluate(y_true, scores, threshold):
    """Dict with average_precision, precision, recall and cost (total dollars) at this threshold."""
    return {}


if __name__ == "__main__":
    from sklearn.model_selection import train_test_split

    X, y = features_and_target(pd.read_csv(DATA))
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, stratify=y, random_state=0)
    model = build_model().fit(X_tr, y_tr)
    s = fraud_scores(model, X_te)
    t = pick_threshold(y_te, s)
    print("threshold", t, evaluate(y_te, s, t))
