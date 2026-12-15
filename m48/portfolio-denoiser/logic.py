"""Digit denoiser: your graded code. Run `python logic.py` to measure your denoiser on noisy digits.

The grader trains your model on the first 1,200 of scikit-learn's 8x8 digits, adds fresh noise to the other 597,
and needs the cleaned images' error to be at most 55% of the noisy images'. Keep the function names.
"""
import numpy as np
from sklearn.datasets import load_digits
from sklearn.neural_network import MLPRegressor  # noqa: F401  (one way to build the autoencoder)

NOISE = 0.25


def load(split="train"):
    X = load_digits().data / 16.0
    return X[:1200] if split == "train" else X[1200:]


def add_noise(X, std, rng):
    return np.clip(X + rng.normal(0, std, X.shape), 0, 1)


def fit(X_clean, seed=0):
    """Train your denoiser on clean training digits and return the model. Make noisy copies with add_noise and
    train to output the CLEAN versions. Use `seed` for every random choice."""
    mean = X_clean.mean(axis=0)
    _, _, Vt = np.linalg.svd(X_clean - mean, full_matrices=False)
    return {"mean": mean, "W": Vt[:8]}


def denoise(model, X_noisy):
    """Cleaned images, values in [0, 1]. The starter projects onto 8 principal components (a linear autoencoder)."""
    Z = (X_noisy - model["mean"]) @ model["W"].T
    return np.clip(Z @ model["W"] + model["mean"], 0, 1)


def encode(model, X):
    """The bottleneck code for each image (32 numbers or fewer), for your latent-space plot."""
    return (X - model["mean"]) @ model["W"].T


def mse(a, b):
    return float(np.mean((np.asarray(a) - np.asarray(b)) ** 2))


if __name__ == "__main__":
    train, test = load("train"), load("test")
    model = fit(train)
    noisy = add_noise(test, NOISE, np.random.default_rng(1))
    print(f"noisy MSE {mse(noisy, test):.4f}  ->  denoised MSE {mse(denoise(model, noisy), test):.4f}")
    print("bottleneck code shape:", encode(model, test).shape)
