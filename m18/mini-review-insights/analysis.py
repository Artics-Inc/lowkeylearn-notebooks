"""Mini-project: Product Review Insights. Fill in each function, then use them in your notebook."""
import pandas as pd


def load_reviews(path):
    """Read the CSV, parse 'date' as datetime, strip+lowercase 'product', drop rows with no rating, make rating int."""
    return pd.read_csv(path)


def sentiment_bucket(rating):
    """1–2 → 'negative', 3 → 'neutral', 4–5 → 'positive'."""
    return "neutral"


def add_sentiment(df):
    """Return a NEW DataFrame with a 'sentiment' column."""
    return df


def monthly_review_counts(df):
    """Series of review counts indexed by 'YYYY-MM' strings, sorted by month."""
    return pd.Series(dtype=int)


def key_findings(df, min_reviews=20):
    """Return a dict with:
    'most_reviewed_product': product with the most reviews,
    'highest_rated_product': highest mean rating among products with >= min_reviews reviews,
    'pct_positive': percent of reviews that are positive (0–100, rounded to 1 decimal)."""
    return {}
