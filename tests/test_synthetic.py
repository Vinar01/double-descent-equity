"""Mechanism and provenance tests, with no seed-specific superiority assertion."""
import numpy as np
import pytest

from dd_equity.numerics import fit_ridge
from dd_equity.synthetic import (feature_counts, isotropic_expected_excess, covariance_spectrum,
                                signal_coefficient, nonlinear_signal, temporal_coefficients,
                                _Evidence)


def test_exact_isotropic_expectation_and_infinite_moments():
    assert isotropic_expected_excess(64, 32, 1, .25) == pytest.approx(.25*32/31)
    assert isotropic_expected_excess(64, 128, 1, .25) == pytest.approx(.5+.25*64/63)
    assert all(np.isinf(isotropic_expected_excess(64, p, 1, .25)) for p in [63, 64, 65])
    assert isotropic_expected_excess(64, 64, 1, 0) == 0


def test_nested_grid_exposes_threshold():
    assert {63, 64, 65}.issubset(feature_counts(64, [.5, 2]))


def test_signal_alignment_matches_predictive_variance():
    eigenvalues = covariance_spectrum(40, "rapid")
    high = signal_coefficient(eigenvalues, "high", 2.0)
    low = signal_coefficient(eigenvalues, "low", 2.0)
    assert np.dot(high*high, eigenvalues) == pytest.approx(2)
    assert np.dot(low*low, eigenvalues) == pytest.approx(2)
    assert np.linalg.norm(low) > np.linalg.norm(high)


def test_known_noiseless_dgp_recovered_and_interpolates():
    rng = np.random.default_rng(2)
    X = rng.normal(size=(60, 5))
    beta = np.array([1, -2, 0, .5, .7])
    fit = fit_ridge(X, X@beta)
    np.testing.assert_allclose(fit.coef, beta, atol=1e-12)
    over = rng.normal(size=(8, 20))
    y = rng.normal(size=8)
    np.testing.assert_allclose(fit_ridge(over, y).predict(over), y, atol=1e-11)


def test_nonlinear_signal_is_deterministic_and_nonlinear():
    G = np.zeros((3, 5))
    G[:, 0] = [-1, 0, 1]
    first = nonlinear_signal(G)
    np.testing.assert_array_equal(first, nonlinear_signal(G))
    H = G.copy()
    H[1, 1] = 2
    assert nonlinear_signal(H)[1] != first[1]


def test_temporal_regimes_have_declared_breaks():
    b0, s0 = temporal_coefficients(100, 8, "stationary")
    bb, sb = temporal_coefficients(100, 8, "break")
    bd, sd = temporal_coefficients(100, 8, "drift")
    bv, sv = temporal_coefficients(100, 8, "volatility_shift")
    np.testing.assert_allclose(bb[:50], b0[:50])
    np.testing.assert_allclose(bb[50:], -b0[50:])
    np.testing.assert_allclose(np.linalg.norm(bd, axis=1), 1)
    np.testing.assert_allclose(sv[50:], 3*s0[50:])


def test_bias_variance_exact_fixed_bank_identity():
    bank = _Evidence()
    rng = np.random.default_rng(4)
    Xt = rng.normal(size=(100, 5))
    truth = Xt[:, 0]
    for seed in range(4):
        r = np.random.default_rng(seed)
        X = r.normal(size=(12, 5))
        y = X[:, 0]+r.normal(size=12)
        fit = fit_ridge(X, y, .1)
        bank.record("test", "known", seed, 12, 5, .1, False, fit, X, y, Xt, truth, truth, 0)
    report = bank.bias_variance().iloc[0]
    assert report.bias_squared+report.variance == pytest.approx(report.mean_clean_risk, abs=1e-12)
    assert abs(report.decomposition_residual) < 1e-12


def test_zero_signal_population_excess_is_nonnegative():
    # Exact zero-signal independent test-design risk equals ||b||^2 for Sigma=I.
    rng = np.random.default_rng(40)
    X, y = rng.normal(size=(30, 60)), rng.normal(size=30)
    fit = fit_ridge(X, y)
    assert np.dot(fit.coef, fit.coef) > 0
    # Strong shrinkage approaches the known zero conditional mean.
    strong = fit_ridge(X, y, 1e8)
    assert np.linalg.norm(strong.coef) < 1e-7
