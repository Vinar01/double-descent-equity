"""Stable linear estimators for mean squared loss + lam * ||beta||^2.

The matrix penalty is n * lam. The optional intercept is never penalized.
"""
from dataclasses import dataclass
from typing import Optional
import numpy as np
from scipy import linalg


@dataclass
class RidgeFit:
    coef: np.ndarray
    intercept: float
    edf: float
    rank: int
    condition: float

    def predict(self, X: np.ndarray) -> np.ndarray:
        return np.asarray(X) @ self.coef + self.intercept


def _design(X, y, intercept):
    X, y = np.asarray(X, dtype=float), np.asarray(y, dtype=float)
    if X.ndim != 2 or y.shape != (len(X),) or not len(X):
        raise ValueError("Expected a nonempty n by p matrix and n-vector")
    if not (np.isfinite(X).all() and np.isfinite(y).all()):
        raise ValueError("Nonfinite training data")
    xm = X.mean(0) if intercept else np.zeros(X.shape[1])
    ym = y.mean() if intercept else 0.0
    return X - xm, y - ym, xm, ym


def ridge_path(X, y, lambdas, intercept=False):
    """One thin SVD for a complete prespecified penalty path.

    Rank truncation affects only the zero-penalty solution. Positive-penalty
    filters use every singular value; EDF follows the same rule.
    """
    A, b, xm, ym = _design(X, y, intercept)
    U, s, Vt = linalg.svd(A, full_matrices=False, check_finite=False)
    tol = np.finfo(float).eps * max(A.shape) * (s[0] if len(s) else 0)
    keep = s > tol
    rank = int(keep.sum())
    condition = float(s[0] / s[-1]) if len(s) and s[-1] > tol else float("inf")
    out = []
    for lam in lambdas:
        if not np.isfinite(lam) or lam < 0:
            raise ValueError("lambda must be finite and nonnegative")
        if lam == 0:
            filt = np.divide(1, s, out=np.zeros_like(s), where=keep)
            edf = rank
        else:
            filt = s / (s*s + len(A)*lam)
            edf = float(np.sum(s*s / (s*s + len(A)*lam)))
        coef = Vt.T @ (filt * (U.T @ b))
        if not np.isfinite(coef).all():
            raise FloatingPointError("Nonfinite ridge solution")
        out.append(RidgeFit(coef, float(ym-xm@coef), float(edf+int(intercept)), rank, condition))
    return out


def fit_ridge(X, y, lam=0.0, intercept=False, method="auto") -> RidgeFit:
    """SVD minimum norm at zero; Cholesky primal/dual at positive penalty.

    auto uses SVD so rank and condition diagnostics remain accurate. Explicit
    primal/dual modes exercise lower-dimensional solves, with an SVD spectrum
    for diagnostics. No p by p matrix is created in dual mode.
    """
    if method not in {"auto", "svd", "primal", "dual"}:
        raise ValueError("Unknown solver")
    fit = ridge_path(X, y, [lam], intercept)[0]
    if lam == 0 or method in {"auto", "svd"}:
        return fit
    A, b, xm, ym = _design(X, y, intercept)
    penalty = len(A)*lam
    if method == "primal":
        gram = A.T @ A
        gram.flat[::len(gram)+1] += penalty
        coef = linalg.cho_solve(linalg.cho_factor(gram), A.T@b)
    else:
        gram = A @ A.T
        gram.flat[::len(gram)+1] += penalty
        coef = A.T @ linalg.cho_solve(linalg.cho_factor(gram), b)
    if not np.isfinite(coef).all():
        raise FloatingPointError("Nonfinite Cholesky solution")
    return RidgeFit(coef, float(ym-xm@coef), fit.edf, fit.rank, fit.condition)
