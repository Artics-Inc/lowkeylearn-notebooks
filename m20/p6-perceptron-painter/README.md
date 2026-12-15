# P6 · Perceptron Painter

Paint points with the mouse (**left click** = class 1 ■, **right click** = class 0 ●), then watch a perceptron learn the dividing line live (Module 20).

**Controls:** click to add points · Space train one epoch · A auto-train · C clear · R reset weights.

## Your job: `logic.py`
Points are `((x, y), label)` with x, y in roughly [−1, 1].

| Function | Meaning |
|---|---|
| `predict(w, b, point)` | 1 if w·point + b ≥ 0 else 0 |
| `train_epoch(w, b, points, lr)` | one pass in order with the perceptron rule; return `(new_w, new_b, mistakes)` |
| `accuracy(w, b, points)` | fraction correct (1.0 for no points) |
| `boundary_y(w, b, x)` | y on the line w0·x + w1·y + b = 0, or `None` if w1 == 0 |
