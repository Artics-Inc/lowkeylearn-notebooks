"""FAQ matcher: your graded code. Run `python logic.py` to see how your matcher does on the sample questions.

Match each customer question to the closest help-centre FAQ, or return None when nothing is close enough.
The grader writes brand-new wordings of the same questions (and new off-topic ones), so tune for meaning, not
for the exact sample sentences. Keep the function names and signatures.
"""
import csv
import json
import re
from pathlib import Path

import numpy as np
from lowkey_llm import Embedder

HERE = Path(__file__).parent
DATA = HERE / ".." / ".." / "datasets" / "portfolio"
EMB = Embedder(dim=512)


def normalize(text):
    """Clean a question before embedding it. Ideas: lower case, strip punctuation, plurals, a few synonyms."""
    return text.lower()


def build_index(faq):
    """One embedding per FAQ entry, as a NumPy array (rows are unit vectors from EMB.embed)."""
    return np.array([EMB.embed(normalize(f["question"])) for f in faq])


def match(index, faq, text, threshold):
    """The id of the best-matching FAQ, or None if its cosine similarity is below the threshold."""
    q = np.array(EMB.embed(normalize(text)))
    best = int(np.argmax(index @ q))
    return faq[best]["id"]


def choose_threshold(index, faq, labelled):
    """Pick the threshold that gets the most labelled rows right. A row is right when match() returns its
    faq_id, or None for an off-topic row (faq_id is None)."""
    return 0.0


if __name__ == "__main__":
    faq = json.loads((DATA / "faq.json").read_text())
    rows = [{"text": r["text"], "faq_id": r["faq_id"] or None} for r in csv.DictReader(open(DATA / "faq_questions.csv"))]
    index = build_index(faq)
    t = choose_threshold(index, faq, rows)
    right = sum(match(index, faq, r["text"], t) == r["faq_id"] for r in rows)
    print(f"threshold {t:.2f}: {right}/{len(rows)} correct (matches and 'no match' answers)")
