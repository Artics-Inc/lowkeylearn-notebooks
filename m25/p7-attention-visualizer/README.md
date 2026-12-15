# P7 · Attention Visualizer (browser + NumPy)

Two parts:
1. **In the browser:** open the *Self-Attention, Step by Step* lesson (Module 25). Type sentences into the heat map and see which words attend to which.
2. **In code:** implement real scaled dot-product attention in `logic.py` with NumPy, then run `python visualize.py "the cat sat on the mat"` to draw a Matplotlib heat map from **your** implementation.

## Your job: `logic.py`
| Function | Meaning |
|---|---|
| `softmax(x, axis=-1)` | numerically stable (subtract the max) |
| `causal_mask(n)` | boolean (n, n) array, True where attention is **allowed** (lower triangle incl. diagonal) |
| `scaled_dot_product_attention(Q, K, V, mask=None)` | returns `(output, weights)`; weights = softmax(QKᵀ/√d_k), with masked-out scores set to −1e9 before the softmax |
