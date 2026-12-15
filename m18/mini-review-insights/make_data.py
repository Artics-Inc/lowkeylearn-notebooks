"""Generates data/reviews.csv: a synthetic product-review dataset (seeded, reproducible)."""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

PRODUCTS = {"wireless earbuds": 4.1, "phone case": 3.6, "usb-c cable": 3.2, "laptop stand": 4.4, "smart lamp": 3.9, "webcam": 3.4}
POS = ["love it", "works great", "super comfy", "worth every penny", "fast shipping and solid build", "exactly as described"]
NEG = ["broke after a week", "stopped charging", "flimsy", "not as pictured", "returned it", "audio keeps cutting out"]
MID = ["it's fine", "does the job", "okay for the price", "mid tbh"]


def main(n=600, seed=7):
    rng = random.Random(seed)
    rows = []
    start = date(2025, 1, 1)
    for i in range(n):
        product = rng.choice(list(PRODUCTS))
        rating = max(1, min(5, round(rng.gauss(PRODUCTS[product], 1.1))))
        text = rng.choice(POS if rating >= 4 else NEG if rating <= 2 else MID)
        if rng.random() < 0.3:
            text += ". " + rng.choice(POS + NEG + MID)
        rows.append({
            "review_id": i + 1,
            "date": (start + timedelta(days=rng.randint(0, 364))).isoformat(),
            "product": product if rng.random() > 0.05 else f"  {product.upper()} ",
            "rating": rating if rng.random() > 0.03 else "",
            "verified": rng.random() > 0.25,
            "text": text,
        })
    out = Path(__file__).parent / "data" / "reviews.csv"
    with out.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {len(rows)} rows to {out}")


if __name__ == "__main__":
    main()
