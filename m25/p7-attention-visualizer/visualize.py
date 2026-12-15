"""Draw an attention heat map from YOUR logic.py:  python visualize.py "your sentence here" [--causal]"""
import hashlib
import sys

import matplotlib.pyplot as plt
import numpy as np

import logic


def embed(word, d=16):
    seed = int(hashlib.md5(word.lower().encode()).hexdigest()[:8], 16)
    return np.random.default_rng(seed).normal(size=d)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    words = (args[0] if args else "the cat sat on the mat because it was tired").split()
    X = np.stack([embed(w) for w in words])
    rng = np.random.default_rng(0)
    Wq, Wk, Wv = (rng.normal(size=(16, 16)) / 4 for _ in range(3))
    mask = logic.causal_mask(len(words)) if "--causal" in sys.argv else None
    _, weights = logic.scaled_dot_product_attention(X @ Wq, X @ Wk, X @ Wv, mask)
    fig, ax = plt.subplots(figsize=(7, 6))
    im = ax.imshow(weights, cmap="Purples")
    ax.set_xticks(range(len(words)), words, rotation=45, ha="right")
    ax.set_yticks(range(len(words)), words)
    ax.set_xlabel("key (looked at)")
    ax.set_ylabel("query (looking)")
    ax.set_title("Attention weights (each row sums to 1)")
    fig.colorbar(im)
    fig.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
