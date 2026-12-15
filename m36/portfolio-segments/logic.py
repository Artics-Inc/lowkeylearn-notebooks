"""Customer segmentation: your graded code. Run `python logic.py` to print your segments.

There's no label column. The grader generates fresh customers from the same hidden groups and checks how well
your segments recover them. Keep the function names and signatures.
"""
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans

DATA = "../../datasets/portfolio/customers.csv"
FEATURES = ["recency_days", "orders_per_year", "avg_basket", "web_share", "discount_share"]


def prepare(df):
    """A NumPy array of the behaviour features, ready for distance-based clustering."""
    return df[FEATURES].to_numpy(dtype=float)


def choose_k(X, k_range=range(2, 9)):
    """Pick the number of segments using a score you can justify (elbow or silhouette). Return an int."""
    return 2


def segment(df, k):
    """Cluster labels (0..k-1), one per customer, using prepare() and k-means with random_state=0."""
    return KMeans(k, n_init=10, random_state=0).fit_predict(prepare(df))


def profile(df, labels):
    """One row per segment: the mean of each feature plus `size` (customer count)."""
    return pd.DataFrame()


if __name__ == "__main__":
    df = pd.read_csv(DATA)
    k = choose_k(prepare(df))
    labels = segment(df, k)
    print(f"k = {k}")
    print(profile(df, labels).round(2))
