"""lowkey_track: a tiny, offline experiment tracker for LowkeyLearn.

Real teams use MLflow or Weights & Biases. They do the same job as this file: write down what you tried
(parameters, seed, which data), what happened (metrics), and let you compare runs later. This one keeps
everything in a local JSON file, so it works in the grader sandbox and in the browser with no network.

    from lowkey_track import Tracker
    t = Tracker("runs.json")
    with t.run("forest-200", params={"n_estimators": 200}, seed=0, data=df) as run:
        run.log("val_mae", 3.1)
    t.best("val_mae")            # lowest val_mae
    t.compare("val_mae")         # [(run name, value), ...] best first
"""
from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path
from typing import Any

__all__ = ["Tracker", "Run", "data_hash"]


def data_hash(data: Any) -> str:
    """A short fingerprint of a dataset, so you can tell later whether two runs used the same data.

    Works for pandas objects, NumPy arrays, lists, strings and bytes.
    """
    if data is None:
        return ""
    if hasattr(data, "to_csv"):  # pandas DataFrame or Series
        raw = data.to_csv(index=True).encode()
    elif hasattr(data, "tobytes"):  # NumPy array
        raw = repr(getattr(data, "shape", "")).encode() + data.tobytes()
    elif isinstance(data, bytes):
        raw = data
    else:
        raw = json.dumps(data, sort_keys=True, default=str).encode()
    return hashlib.sha256(raw).hexdigest()[:12]


class Run:
    """One experiment: its name, settings and results."""

    def __init__(self, tracker: "Tracker", name: str, params: dict | None, seed: int | None, data: Any):
        self.tracker = tracker
        self.record = {
            "name": name, "params": dict(params or {}), "seed": seed, "data_hash": data_hash(data),
            "metrics": {}, "started": time.time(), "status": "running",
        }

    def log(self, metric: str, value: float) -> None:
        """Record a result. Logging the same metric twice keeps the latest value."""
        self.record["metrics"][metric] = float(value)

    def __enter__(self) -> "Run":
        return self

    def __exit__(self, exc_type, exc, tb) -> bool:
        self.record["status"] = "failed" if exc_type else "finished"
        self.record["seconds"] = round(time.time() - self.record.pop("started"), 3)
        self.tracker._save(self.record)
        return False  # never hide an error


class Tracker:
    """Keeps every run in one JSON file (or only in memory when `path` is None)."""

    def __init__(self, path: str | Path | None = None):
        self.path = Path(path) if path else None
        self.runs: list[dict] = []
        if self.path and self.path.exists():
            self.runs = json.loads(self.path.read_text() or "[]")

    def run(self, name: str, params: dict | None = None, seed: int | None = None, data: Any = None) -> Run:
        return Run(self, name, params, seed, data)

    def _save(self, record: dict) -> None:
        self.runs.append(record)
        if self.path:
            self.path.write_text(json.dumps(self.runs, indent=2))

    def compare(self, metric: str, lower_is_better: bool = True) -> list[tuple[str, float]]:
        """Finished runs that logged `metric`, best first."""
        rows = [(r["name"], r["metrics"][metric]) for r in self.runs
                if r.get("status") == "finished" and metric in r["metrics"]]
        return sorted(rows, key=lambda x: x[1], reverse=not lower_is_better)

    def best(self, metric: str, lower_is_better: bool = True) -> dict | None:
        ranked = self.compare(metric, lower_is_better)
        if not ranked:
            return None
        return next(r for r in self.runs if r["name"] == ranked[0][0] and r.get("status") == "finished")

    def same_data(self, a: str, b: str) -> bool:
        """Did two runs (by name) train on identical data?"""
        ra = next(r for r in self.runs if r["name"] == a)
        rb = next(r for r in self.runs if r["name"] == b)
        return bool(ra["data_hash"]) and ra["data_hash"] == rb["data_hash"]
