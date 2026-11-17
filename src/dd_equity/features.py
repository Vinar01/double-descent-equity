"""Fixed random Fourier features and training-only scaling."""
import numpy as np


def rff(X, p, seed=0, bandwidth=2.0, normalized=True, weights=None):
    X = np.asarray(X, dtype=float)
    if p <= 0 or p % 2:
        raise ValueError("p must be positive and even")
    if weights is None:
        weights = np.random.default_rng(seed).normal(size=(p//2, X.shape[1]))
    weights = np.asarray(weights)
    if weights.shape[0] < p//2 or weights.shape[1] != X.shape[1]:
        raise ValueError("Incompatible projection matrix")
    theta = bandwidth * (X @ weights[:p//2].T)
    out = np.stack([np.sin(theta), np.cos(theta)], axis=-1).reshape(len(X), p)
    return out / np.sqrt(p/2) if normalized else out


def train_scale(X, new, center=False):
    """Sample std ddof=1, deterministic constant-column safeguard.

    Exact zero variance columns become zero after centering; uncentered
    constants are retained unchanged, so their treatment is explicit.
    """
    X, new = np.asarray(X, float), np.asarray(new, float)
    scale = X.std(0, ddof=1)
    scale = np.where(scale > 1e-12, scale, 1.0)
    mean = X.mean(0) if center else np.zeros(X.shape[1])
    return (X-mean)/scale, (new-mean)/scale
