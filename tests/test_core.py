"""Independent mathematical identities and causal forecasting contracts."""
import numpy as np
import pandas as pd
import pytest

from dd_equity.data import PREDICTORS, load_goyal, training_indices
from dd_equity.evaluation import block_indices, metrics, paired_bootstrap, strategy
from dd_equity.features import rff, train_scale
from dd_equity.numerics import fit_ridge


@pytest.mark.parametrize("shape", [(19, 5), (7, 23)])
@pytest.mark.parametrize("intercept", [False, True])
def test_positive_ridge_normal_equations_and_solver_equivalence(shape, intercept):
    rng = np.random.default_rng(21)
    X, y = rng.normal(size=shape), rng.normal(size=shape[0]) + 2
    lam = 0.17
    fits = [fit_ridge(X, y, lam, intercept, method) for method in ("svd", "primal", "dual")]
    for fit in fits:
        residual = y-fit.predict(X)
        # First-order conditions independently fix the loss normalization.
        np.testing.assert_allclose(X.T@residual, len(y)*lam*fit.coef, atol=2e-12)
        if intercept:
            assert abs(residual.mean()) < 1e-13
        np.testing.assert_allclose(fit.predict(X), fits[0].predict(X), atol=2e-12)
        assert fit.edf == pytest.approx(fits[0].edf)


def test_minimum_norm_interpolator_is_orthogonal_to_null_space():
    rng = np.random.default_rng(9)
    X, y = rng.normal(size=(8, 19)), rng.normal(size=8)
    fit = fit_ridge(X, y)
    np.testing.assert_allclose(fit.predict(X), y, atol=2e-13)
    np.testing.assert_allclose(fit.coef, np.linalg.pinv(X)@y, atol=2e-13)
    null_direction = np.linalg.svd(X, full_matrices=True)[2][-1]
    assert abs(null_direction@fit.coef) < 1e-13
    np.testing.assert_allclose(X@(fit.coef+null_direction), y, atol=2e-13)
    assert np.linalg.norm(fit.coef+null_direction) > np.linalg.norm(fit.coef)


def test_rank_deficient_intercept_edf_and_shift_equivariance():
    rng = np.random.default_rng(13)
    core = rng.normal(size=(9, 3))
    X = np.c_[core, core[:, 1], np.ones(9), np.zeros(9)]
    y = 5 + core@np.array([1., -2., .4])
    fit = fit_ridge(X, y, intercept=True)
    assert fit.rank == 3
    assert fit.edf == 4
    np.testing.assert_allclose(fit.predict(X), y, atol=1e-12)
    shrunk = fit_ridge(X, y, lam=1e15, intercept=True)
    assert shrunk.edf == pytest.approx(1., abs=1e-12)
    np.testing.assert_allclose(shrunk.predict(X), np.full(9, y.mean()), atol=1e-12)
    shifted = fit_ridge(X+7, y+12, lam=.3, intercept=True)
    original = fit_ridge(X, y, lam=.3, intercept=True)
    np.testing.assert_allclose(shifted.predict(X+7), original.predict(X)+12, atol=1e-12)


def test_edf_is_actual_smoother_trace_including_intercept():
    rng = np.random.default_rng(42)
    X = rng.normal(size=(8, 13))
    H = np.column_stack([fit_ridge(X, col, .1, True).predict(X) for col in np.eye(8)])
    fit = fit_ridge(X, np.arange(8.), .1, True)
    assert fit.edf == pytest.approx(np.trace(H), abs=1e-12)
    assert fit_ridge(X, np.arange(8.), 0, True).edf <= len(X)
    assert fit_ridge(X, np.arange(8.), 10, True).edf < fit.edf


def test_fixed_feature_map_kernel_diagonal_and_subset_consistency():
    rng = np.random.default_rng(50)
    X, W = rng.normal(size=(6, 3)), rng.normal(size=(10, 3))
    full = rff(X, 20, weights=W, normalized=False)
    np.testing.assert_array_equal(full[:, :8], rff(X, 8, weights=W, normalized=False))
    normalized = rff(X, 20, weights=W)
    np.testing.assert_allclose(np.sum(normalized**2, axis=1), 1, atol=3e-16)
    # Fixed weights make a point's representation independent of future points.
    np.testing.assert_allclose(full[:3], rff(X[:3], 20, weights=W, normalized=False), rtol=0, atol=1e-14)
    with pytest.raises(ValueError):
        rff(X, 7)


def test_scaling_uses_training_only_and_handles_constants():
    X = np.array([[1., 2.], [2., 2.], [4., 2.]])
    A, B = train_scale(X, np.array([[1e8, 2.]]), center=True)
    np.testing.assert_allclose(A.mean(0), 0, atol=1e-15)
    assert A[:, 0].std(ddof=1) == pytest.approx(1.)
    np.testing.assert_array_equal(A[:, 1], 0)
    assert B[0, 0] > 1e7
    uncentered, _ = train_scale(X, X[-1:], center=False)
    np.testing.assert_array_equal(uncentered[:, 1], 2)


def _workbook_rows():
    dates = pd.date_range("1926-01-31", periods=90, freq="ME")
    u = np.arange(len(dates), dtype=float)
    return pd.DataFrame({"yyyymm":dates.strftime("%Y%m").astype(int),
        "Index":100+u+.01*u**2, "D12":4+.02*u, "E12":6+.03*u,
        "b/m":.5+.001*u, "tbl":.02+.0001*u, "AAA":.04+.0001*u,
        "BAA":.05+.0002*u, "lty":.03+.00015*u, "ntis":.001+.0001*u,
        "Rfree":.001+0*u, "infl":.002+.00001*u, "ltr":.003+.00003*u,
        "corpr":.004+.00007*u, "svar":.001+.00002*u,
        "CRSP_SPvw":.01+.003*np.sin(u)+.0001*u})


def test_data_alignment_prior_rms_and_future_mutation_invariance(monkeypatch):
    raw = _workbook_rows()
    monkeypatch.setattr(pd, "read_excel", lambda *a, **k: raw.copy())
    first = load_goyal("unused", inflation_lag=1, end="1940-01-01")
    date = first.index[5]
    ix = np.flatnonzero(raw.yyyymm.to_numpy() == int(date.strftime("%Y%m")))[0]
    returns = (raw.CRSP_SPvw-raw.Rfree).to_numpy()
    expected_sigma = np.sqrt(np.mean(returns[ix-12:ix]**2))
    assert first.loc[date, "sigma"] == pytest.approx(expected_sigma)
    assert first.loc[date, "target"] == pytest.approx(returns[ix]/expected_sigma)
    assert first.loc[date, "feature_date"] == date-pd.offsets.MonthEnd(1)
    # Inflation has an additional reporting lag, then general one-month target lag.
    origin_ix = ix-1
    # Derive the expanding scale using the actual retained 1927-origin rows.
    hist_scale = raw.infl.shift(1).iloc[12:origin_ix+1].std(ddof=1)
    assert first.loc[date, "infl"] == pytest.approx(raw.infl.iloc[ix-2]/hist_scale)
    # Changing future observations must not alter any earlier aligned row.
    changed = raw.copy()
    changed.loc[ix+1:, changed.columns != "yyyymm"] *= 5
    monkeypatch.setattr(pd, "read_excel", lambda *a, **k: changed.copy())
    second = load_goyal("unused", inflation_lag=1, end="1940-01-01")
    pd.testing.assert_frame_equal(first.loc[:date], second.loc[:date])


def test_training_windows_are_strictly_before_target():
    np.testing.assert_array_equal(training_indices(20, 5, "rolling"), np.arange(15, 20))
    np.testing.assert_array_equal(training_indices(20, 5, "expanding"), np.arange(20))
    np.testing.assert_array_equal(training_indices(20, 5, "fixed"), np.arange(5))
    with pytest.raises(ValueError):
        training_indices(4, 5)


def test_strategy_raw_units_turnover_cost_and_clipping():
    f = np.array([.04, -.02, .05])
    r, sigma = np.array([.03, -.01, .02]), np.array([.02, .04, .01])
    w, gross, net, turnover = strategy(f, r, sigma, cost_bps=10)
    np.testing.assert_allclose(w, [2., -.5, 5.])
    np.testing.assert_allclose(gross, f*(r/sigma))
    np.testing.assert_allclose(turnover, [2., 2.5, 5.5])
    np.testing.assert_allclose(net, gross-.001*turnover)
    practical_w, _, _, _ = strategy(f*100, r, sigma, practical=True)
    np.testing.assert_array_equal(practical_w, [2., -1., 2.])
    # Raw market buy-and-hold corresponds to forecast=sigma, not forecast=one.
    market_w, market_gross, _, _ = strategy(sigma, r, sigma)
    np.testing.assert_array_equal(market_w, 1.)
    np.testing.assert_allclose(market_gross, r)


def test_prediction_metrics_use_historical_mean_sse_and_distinguish_bias():
    y, f, mean = np.array([1., 3., 2., 4.]), np.array([2., 4., 3., 5.]), np.full(4, 2.)
    out = metrics(y, f, mean)
    assert out["mse"] == 1.
    assert out["r2_ha"] == pytest.approx(1-4/6)
    assert out["r2_paper_variance"] == 1.
    assert out["forecast_bias"] == 1.


def test_moving_block_bootstrap_preserves_paired_loss_contract():
    n, block = 19, 4
    ix = block_indices(n, block, np.random.default_rng(8))
    assert len(ix) == n and ix.min() >= 0 and ix.max() < n
    for start in range(0, n, block):
        np.testing.assert_array_equal(np.diff(ix[start:start+block]), 1)
    y = np.arange(n, dtype=float)
    # Exact constant paired improvement stays constant for every block draw.
    result = paired_bootstrap(y, y, y+2, repetitions=29, block=block, seed=19)
    assert result["loss_improvement"] == 4
    assert result["loss_ci_low"] == 4
    assert result["loss_ci_high"] == 4
    assert result == paired_bootstrap(y, y, y+2, repetitions=29, block=block, seed=19)


def test_financial_runner_prefix_causality_and_benchmark_matching(monkeypatch, tmp_path):
    import dd_equity.financial as financial
    rng = np.random.default_rng(17)
    n = 17
    dates = pd.date_range("2000-01-31", periods=n, freq="ME")
    frame = pd.DataFrame(rng.normal(size=(n, len(PREDICTORS))), index=dates, columns=PREDICTORS)
    frame["target"] = rng.normal(size=n)
    frame["sigma"] = .02
    frame["raw_return"] = frame.target*.02
    frame["feature_date"] = dates-pd.offsets.MonthEnd(1)
    monkeypatch.setattr(financial, "load_goyal", lambda *a, **k: frame.copy())
    source = tmp_path/"input.txt"
    source.write_text("test provenance input")
    cfg = {"output":str(tmp_path/"first"), "data":str(source), "end":"2002-01-01",
        "seeds":[1, 2], "lambdas":[0., .1, 1e9], "features":[2, 12],
        "bandwidth":2., "windows":[6], "intercepts":[False, True],
        "holdout_start":"2001-01-01", "validation":True}
    first = financial.run(cfg)
    before = dates[11]
    for date in first.date.unique():
        t = dates.get_loc(pd.Timestamp(date))
        ha = first[(first.date == date) & (first.model == "ha")]
        assert len(ha) == 1
        assert ha.forecast.iloc[0] == pytest.approx(frame.target.iloc[t-6:t].mean())
    assert (first.train_last < first.date).all()
    frame.loc[dates[12]:, PREDICTORS+["target", "raw_return"]] *= 100
    cfg["output"] = str(tmp_path/"second")
    second = financial.run(cfg)
    keys = ["date", "model", "p", "seed", "intercept", "penalty"]
    a = first.loc[first.date <= str(before.date())].sort_values(keys).reset_index(drop=True)
    b = second.loc[second.date <= str(before.date())].sort_values(keys).reset_index(drop=True)
    pd.testing.assert_frame_equal(a, b)


def test_analysis_ensemble_aggregation_and_raw_market_cost_path(tmp_path):
    import importlib.util
    import json
    from pathlib import Path
    from dd_equity.evaluation import sharpe
    script = Path(__file__).resolve().parents[1]/"scripts"/"analyze_financial.py"
    if not script.exists():
        pytest.skip("Financial analysis script has not been authored yet")
    spec = importlib.util.spec_from_file_location("audit_financial_analysis", script)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    rng = np.random.default_rng(71)
    n = 48
    dates = pd.date_range("2000-01-31", periods=n, freq="ME")
    y = rng.normal(.1, .8, n)
    sigma = .02+.001*np.arange(n)
    ha = .1+.05*np.sin(np.arange(n)/3)
    first = ha + .25*rng.normal(size=n)
    second = ha - .25*rng.normal(size=n)
    rows = []
    for model, seed, p, forecast in [("rff", 1, 12, first), ("rff", 2, 12, second),
                                     ("ha", -1, 0, ha), ("market", -1, 0, np.ones(n))]:
        for i, date in enumerate(dates):
            rows.append({"window":12, "model":model, "p":p, "seed":seed,
                "intercept":True, "penalty":"cv" if model=="rff" else "baseline",
                "date":str(date.date()), "y":y[i], "raw_return":y[i]*sigma[i],
                "sigma":sigma[i], "ha":ha[i], "forecast":forecast[i],
                "edf":2., "train_mse":.1, "coef_norm":1., "n_train":12,
                "selected_lambda":1.})
    pd.DataFrame(rows).to_csv(tmp_path/"forecasts.csv.gz", index=False)
    cfg = {"holdout_start":"2001-01-01", "block":6, "bootstrap_reps":19, "features":[12]}
    (tmp_path/"manifest.json").write_text(json.dumps({"config":cfg}))
    result = module.analyze(tmp_path)
    selected = result[(result.period=="all") & (result.cost_bps==10)]
    rff_row = selected[selected.model=="rff"].iloc[0]
    avg = (first+second)/2
    assert rff_row.paper_sharpe_ensemble == pytest.approx(sharpe(avg*y))
    assert rff_row.paper_mean_seed_sharpe_all_period == pytest.approx((sharpe(first*y)+sharpe(second*y))/2)
    assert abs(rff_row.paper_sharpe_ensemble-rff_row.paper_mean_seed_sharpe_all_period) > 1e-4
    market = selected[selected.model=="market"].iloc[0]
    raw = y*sigma
    expected_net = raw.copy()
    expected_net[0] -= .001
    assert market.annual_mean_excess == pytest.approx(12*expected_net.mean())
    assert market.monthly_turnover == pytest.approx(1/n)
    # A subperiod retains the actual chronological position and does not invent
    # another market entry cost at its first observation.
    late = result[(result.period=="holdout2001") & (result.cost_bps==10) & (result.model=="market")].iloc[0]
    assert late.annual_mean_excess == pytest.approx(12*raw[12:].mean())
    assert late.monthly_turnover == 0
