"""P7 Attention Visualizer: scaled dot-product attention in NumPy."""
import numpy as np


def softmax(x, axis=-1):
    return x


def causal_mask(n):
    return np.ones((n, n), dtype=bool)


def scaled_dot_product_attention(Q, K, V, mask=None):
    """Return (output, weights)."""
    n = Q.shape[0]
    return V, np.zeros((n, K.shape[0]))
