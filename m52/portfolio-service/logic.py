"""Model service: your graded code. Run `uvicorn logic:app --reload` and open http://127.0.0.1:8000/docs.

A moderation model behind a small FastAPI service: validated input, a health check, a version endpoint,
privacy-friendly prediction logging and a drift check. The grader calls it with FastAPI's TestClient (no network).
Keep the names: app, MODEL_VERSION, train_model, PREDICTIONS, drift_check.
"""
import uuid
from datetime import datetime, timezone
from typing import Literal

import numpy as np
from fastapi import FastAPI
from lowkey_llm import Embedder
from pydantic import BaseModel, ConfigDict, Field

from support_practice import messages

MODEL_VERSION = "1.0.0"
EMB = Embedder(dim=256)
PREDICTIONS: list[dict] = []   # the prediction log (no raw message text: privacy)


def featurize(texts):
    return np.array([EMB.embed(t) for t in texts])


def train_model(seed=0):
    """Logistic regression on synthetic labelled messages. Called ONCE, when the module is imported."""
    rows = messages(seed, 600)
    X, y = featurize([r["text"] for r in rows]), np.array([r["label"] for r in rows], float)
    w, b = np.zeros(X.shape[1]), 0.0
    for _ in range(500):
        p = 1 / (1 + np.exp(-(X @ w + b)))
        w -= 2.0 * X.T @ (p - y) / len(y)
        b -= 2.0 * float(np.mean(p - y))
    lengths = [len(r["text"].split()) for r in rows]
    return {"w": w, "b": b, "reference_lengths": lengths}


MODEL = train_model()


class Message(BaseModel):
    """Validate requests here: text 1 to 2,000 characters; channel one of chat, forum, email; no extra fields."""
    text: str
    channel: str


def score(text):
    x = featurize([text])[0]
    return float(1 / (1 + np.exp(-(x @ MODEL["w"] + MODEL["b"]))))


app = FastAPI(title="Moderation model")


@app.get("/health")
def health():
    return {"ok": True, "model_version": MODEL_VERSION}


# TODO: a GET /version endpoint that reports MODEL_VERSION


@app.post("/predict")
def predict(msg: Message):
    """Return request_id, flagged, score and model_version, and append a log entry to PREDICTIONS with the
    request id, time, model version and score. Never log the raw text."""
    s = score(msg.text)
    PREDICTIONS.append({"text": msg.text, "score": s})
    return {"flagged": s >= 0.5, "score": s}


def _psi(expected, actual, bins=10, floor=1e-4):
    expected, actual = np.asarray(expected, float), np.asarray(actual, float)
    edges = np.unique(np.quantile(expected, np.linspace(0, 1, bins + 1)))
    edges[0], edges[-1] = -np.inf, np.inf
    e = np.clip(np.histogram(expected, edges)[0] / len(expected), floor, None)
    a = np.clip(np.histogram(actual, edges)[0] / len(actual), floor, None)
    return float(np.sum((a - e) * np.log(a / e)))


def drift_check(live_word_counts, threshold=0.2):
    """Compare live message lengths (words) with the training data's (MODEL["reference_lengths"]) using PSI.
    Returns {"psi": float, "drifted": bool}."""
    return {"psi": 0.0, "drifted": False}
