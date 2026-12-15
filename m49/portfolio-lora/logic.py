"""LoRA sentiment tuner: your graded code. Run `python logic.py` to adapt a product-review model to movie reviews.

A small frozen network was trained on product reviews: features x -> h = tanh(H x + c) -> logits = V h + d.
On movie reviews it's close to a coin flip. Adapt it with LoRA on the hidden layer H: train only two thin
matrices A and B. H, c, V and d never change. NumPy only. Keep the class and method names.
"""
import numpy as np

from support_practice import base_model, reviews


def softmax(z):
    e = np.exp(z - z.max(axis=1, keepdims=True))
    return e / e.sum(axis=1, keepdims=True)


class LoRANet:
    def __init__(self, params, r=4, alpha=8.0, seed=0):
        rng = np.random.default_rng(seed)
        self.p, self.r, self.alpha = params, r, alpha
        out_dim, in_dim = params["H"].shape
        self.A = rng.normal(0, 0.01, (r, in_dim))
        self.B = rng.normal(0, 0.01, (out_dim, r))   # think about this one: should B start random?

    @property
    def scale(self):
        return self.alpha / self.r

    def effective_H(self):
        """H plus the scaled low-rank update."""
        return self.p["H"]

    def hidden(self, X):
        return np.tanh(X @ self.effective_H().T + self.p["c"])

    def forward(self, X):
        """Logits: tanh(X @ (H + scale * B @ A).T + c) @ V.T + d"""
        return self.hidden(X) @ self.p["V"].T + self.p["d"]

    def loss(self, X, y):
        p = softmax(self.forward(X))
        return float(-np.mean(np.log(p[np.arange(len(y)), y] + 1e-12)))

    def grads(self, X, y):
        """(dA, dB): gradients of the mean cross-entropy loss. Nothing else gets a gradient: it's frozen."""
        return np.zeros_like(self.A), np.zeros_like(self.B)

    def train(self, X, y, steps=400, lr=1.0):
        for _ in range(steps):
            dA, dB = self.grads(X, y)
            self.A -= lr * dA
            self.B -= lr * dB
        return self

    def merge(self):
        """A plain parameter dict (same keys as the base) whose H already includes the update, for serving."""
        return dict(self.p)

    def trainable_params(self):
        return 0


def plain_forward(params, X):
    return np.tanh(X @ params["H"].T + params["c"]) @ params["V"].T + params["d"]


def accuracy(logits, y):
    return float(np.mean(np.argmax(logits, axis=1) == y))


if __name__ == "__main__":
    embed, base = base_model()
    train, test = reviews("movie", 1, 300), reviews("movie", 2, 300)
    Xtr, ytr = embed([r["text"] for r in train]), np.array([r["label"] for r in train])
    Xte, yte = embed([r["text"] for r in test]), np.array([r["label"] for r in test])
    print(f"base model on movie reviews: {accuracy(plain_forward(base, Xte), yte):.2f}")
    net = LoRANet({k: v.copy() for k, v in base.items()}).train(Xtr, ytr)
    print(f"after LoRA ({net.trainable_params()} trainable numbers vs {base['H'].size} in H): {accuracy(net.forward(Xte), yte):.2f}")
