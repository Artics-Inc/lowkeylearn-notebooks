# P4 · Gradient Golf

The ball sits on a hilly course and the hole is at the lowest valley. You pick a **learning rate** and a starting spot, then gradient descent "putts" the ball. Too big and it overshoots, too small and it never arrives, and a bad start leaves it stuck in a local minimum.

**Controls:** ← → move start · ↑ ↓ learning rate · Space putt (run descent) · R reset.

## Your job: `logic.py`
| Function | Meaning |
|---|---|
| `numerical_gradient(f, x, h=1e-5)` | central difference: (f(x+h) − f(x−h)) / 2h |
| `gd_step(x, grad, lr)` | one update: x − lr·grad |
| `run_descent(f, x0, lr, steps)` | list of positions **including x0** (length steps + 1) |
| `converged(path, tol=1e-3)` | True if the last two positions differ by less than tol |
