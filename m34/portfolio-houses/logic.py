"""House price prediction: your graded code. Run `python logic.py` to see your error on a validation split.

The grader trains on data like `datasets/portfolio/houses.csv` and measures RMSE in dollars on sales you've
never seen. Keep the function names and signatures.
"""
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import Pipeline

DATA = "../../datasets/portfolio/houses.csv"
TARGET = "price"


def clean(df):
    """Return a cleaned copy: duplicates removed, impossible values handled (look closely at sqft)."""
    return df.copy()


def add_features(df):
    """Return a copy with extra columns built from the others (never from the price)."""
    return df.copy()


def features_and_target(df):
    """X (no id, no target) and y."""
    return df.drop(columns=[TARGET]), df[TARGET]


def build_model():
    """An UNFITTED pipeline: prepare every column and regress."""
    return Pipeline([("reg", LinearRegression())])


def predict_price(model, X):
    """Prices in dollars (if your model learns log-price, convert back here)."""
    return model.predict(X)


if __name__ == "__main__":
    from sklearn.model_selection import train_test_split

    df = add_features(clean(pd.read_csv(DATA)))
    X, y = features_and_target(df)
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=0)
    model = build_model().fit(X_tr, y_tr)
    rmse = np.sqrt(np.mean((predict_price(model, X_te) - y_te) ** 2))
    print(f"validation RMSE: ${rmse:,.0f}  (median-price baseline: ${np.sqrt(np.mean((y_tr.median() - y_te) ** 2)):,.0f})")
