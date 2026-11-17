#!/usr/bin/env python3
"""Original historical-prefix predictor-block placebo, with explicit limitations.

Training responses remain the current trailing returns. A null draw replaces
the aligned predictors with an earlier contiguous block and its next feature,
strictly before the current response-training window. This exploratory null
does not define a tradeable forecast or an exact randomization p-value.
"""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import time

import numpy as np
import pandas as pd

from dd_equity.data import PREDICTORS, load_goyal
from dd_equity.evaluation import metrics, sharpe
from dd_equity.features import rff, train_scale
from dd_equity.financial import select_penalty
from dd_equity.numerics import ridge_path
from dd_equity.provenance import sha256, write_manifest


def donor_starts(target_indices, window, seed):
    """Return b with b+N < t-N, so donor test row predates y-training."""
    if not isinstance(window, int) or isinstance(window, bool) or window < 5:
        raise ValueError("window must be an integer at least five")
    target_indices = np.asarray(target_indices)
    if target_indices.ndim != 1 or not np.issubdtype(target_indices.dtype, np.integer):
        raise ValueError("target_indices must be an integer vector")
    if np.any(target_indices <= 2*window):
        raise ValueError("Insufficient historical prefix for an excluded donor block")
    rng = np.random.default_rng(seed)
    # rng high is exclusive; maximum b is t-2N-1, not t-2N.
    starts = np.array([rng.integers(0, int(t)-2*window) for t in target_indices])
    assert np.all(starts >= 0)
    assert np.all(starts+window < target_indices-window)
    return starts


def fitted_forecasts(training_features, test_feature, targets, config, intercept):
    """Refit local transforms; CV uses only the current response training set."""
    A, B = train_scale(training_features, test_feature)
    fits = ridge_path(A, targets, config["lambdas"], intercept)
    fixed = config["lambdas"].index(config["fixed_lambda"])
    selected = select_penalty(training_features, targets, config["lambdas"], intercept)
    answer = []
    for name, j in [("fixed", fixed), ("cv", selected)]:
        fit = fits[j]
        answer.append({"penalty":name, "selected_lambda":config["lambdas"][j],
            "forecast":float(fit.predict(B)[0]), "edf":float(fit.edf),
            "slope_edf":float(fit.edf-int(intercept)), "rank":fit.rank,
            "train_mse":float(np.mean((targets-fit.predict(A))**2)),
            "coef_norm":float(np.linalg.norm(fit.coef))})
    return answer


def self_tests():
    """Boundary, label, fixed-weight, and chronology checks before computation."""
    N = 12
    t = np.array([25, 26, 30, 70, 100])
    a = donor_starts(t, N, 17)
    np.testing.assert_array_equal(a, donor_starts(t, N, 17))
    assert a[0] == 0
    assert np.all(a+N < t-N)
    for target, start in zip(t, a):
        train_y = np.arange(target-N, target)
        train_x = np.arange(start, start+N)
        next_x = start+N
        assert len(train_x) == len(train_y) == N
        assert train_x[-1]+1 == next_x < train_y[0] < target
    np.testing.assert_array_equal(a[:3], donor_starts(t[:3], N, 17))
    try:
        donor_starts(np.array([24]), N, 2)
    except ValueError:
        pass
    else:
        raise AssertionError("Donor boundary accepted unavailable prefix")
    rng = np.random.default_rng(33)
    raw = rng.normal(size=(100, 3))
    weights = rng.normal(size=(12, 3))
    Z = rff(raw, 24, weights=weights, normalized=False)
    changed = raw.copy()
    changed[70:] *= 100
    Zchanged = rff(changed, 24, weights=weights, normalized=False)
    cfg = {"lambdas":[0., .1, 1000.], "fixed_lambda":1000.}
    labels = rng.normal(size=N)
    for intercept in [False, True]:
        original = fitted_forecasts(Z[10:22], Z[22:23], labels, cfg, intercept)
        future_changed = fitted_forecasts(Zchanged[10:22], Zchanged[22:23], labels, cfg, intercept)
        assert original == future_changed
    # A constant current response window must be restored by the intercept,
    # regardless of the unrelated donor predictor block.
    constant = fitted_forecasts(Z[10:22], Z[22:23], np.full(N, 4.13), cfg, True)
    assert all(abs(item["forecast"]-4.13) < 1e-12 for item in constant)
    return {"status":"passed", "contracts":["donor ends strictly before response training",
        "exclusive donor boundary", "donor contiguity and next-feature alignment",
        "same donor under fixed seed", "earlier draws independent of future target list",
        "forecasts unchanged under future predictor mutation",
        "intercept restores current response mean irrespective of donor features"], "test_cases":7}


def evaluate(draws):
    """One ensemble path per null draw; time is the observation unit."""
    keys = ["kind", "draw", "null_seed", "intercept", "penalty", "date"]
    columns = ["y", "ha", "forecast", "edf", "slope_edf", "train_mse", "coef_norm", "selected_lambda"]
    ensemble = draws.groupby(keys, as_index=False, sort=False)[columns].mean()
    records = []
    for key, group in ensemble.groupby(keys[:-1], sort=False):
        group = group.sort_values("date")
        corr = np.corrcoef(group.forecast, group.ha)[0, 1] if group.forecast.std() > 1e-15 else np.nan
        records.append({**dict(zip(keys[:-1], key)), "n":len(group),
            "first_date":group.date.iloc[0], "last_date":group.date.iloc[-1],
            **metrics(group.y, group.forecast, group.ha),
            "gross_paper_sharpe":sharpe(group.forecast*group.y),
            "ha_gross_paper_sharpe":sharpe(group.ha*group.y),
            "forecast_corr_ha":corr, "mean_edf":group.edf.mean(),
            "mean_slope_edf":group.slope_edf.mean(), "mean_train_mse":group.train_mse.mean(),
            "mean_coef_norm":group.coef_norm.mean()})
    metric_rows = pd.DataFrame(records)
    quantiles = []
    metric_names = ["mse", "r2_ha", "gross_paper_sharpe", "forecast_corr_ha", "mean_edf", "mean_train_mse"]
    for (intercept, penalty), group in metric_rows.groupby(["intercept", "penalty"], sort=False):
        null = group[group.kind == "null"]
        observed = group[group.kind == "observed"].iloc[0]
        for name in metric_names:
            vals = null[name].to_numpy()
            q05, q50, q95 = np.quantile(vals, [.05, .5, .95])
            quantiles.append({"intercept":intercept, "penalty":penalty, "metric":name,
                "observed":observed[name], "null_draws":len(null), "null_mean":np.mean(vals),
                "null_q05":q05, "null_q50":q50, "null_q95":q95,
                "interpretation":"exploratory null range; no randomization p-value"})
    return ensemble, metric_rows, pd.DataFrame(quantiles)


def run(config):
    started, tic = datetime.now(timezone.utc).isoformat(), time.perf_counter()
    output = Path(config["output"])
    output.mkdir(parents=True, exist_ok=True)
    # All date-by-date derived source data and donor paths remain local.
    (output/".gitignore").write_text("forecasts.csv.gz\nensemble_forecasts.csv.gz\ndonor_paths.csv.gz\n")
    checks = self_tests()
    (output/"self_tests.json").write_text(json.dumps(checks, indent=2)+"\n")
    if len(set(config["null_seeds"])) != len(config["null_seeds"]):
        raise ValueError("null seeds must be distinct")
    if len(set(config["rf_seeds"])) != len(config["rf_seeds"]):
        raise ValueError("RF seeds must be distinct")
    frame = load_goyal(config["data"], config["inflation_lag"], config["end"])
    X, y = frame[PREDICTORS].to_numpy(), frame.target.to_numpy()
    N, P = config["window"], config["p"]
    target_indices = np.flatnonzero(frame.index >= pd.Timestamp(config["start"]))
    if not len(target_indices):
        raise ValueError("No target months in requested evaluation range")
    donor = {draw:donor_starts(target_indices, N, seed) for draw, seed in enumerate(config["null_seeds"])}
    path_rows = []
    for draw, null_seed in enumerate(config["null_seeds"]):
        for t, b in zip(target_indices, donor[draw]):
            path_rows.append({"draw":draw, "null_seed":null_seed, "date":str(frame.index[t].date()),
                "target_index":int(t), "response_train_first_index":int(t-N),
                "response_train_first":str(frame.index[t-N].date()),
                "response_train_last":str(frame.index[t-1].date()),
                "donor_first_index":int(b), "donor_train_last_index":int(b+N-1),
                "donor_next_index":int(b+N), "donor_first":str(frame.index[b].date()),
                "donor_train_last":str(frame.index[b+N-1].date()),
                "donor_next":str(frame.index[b+N].date()),
                "donor_next_feature_date":str(frame.feature_date.iloc[b+N].date())})
    paths = pd.DataFrame(path_rows)
    assert (paths.donor_next_index < paths.response_train_first_index).all()
    assert (paths.donor_next < paths.response_train_first).all()
    assert (paths.donor_next_feature_date < paths.response_train_first).all()
    paths.to_csv(output/"donor_paths.csv.gz", index=False, compression={"method":"gzip", "mtime":0})
    forecasts = []
    for rf_seed in config["rf_seeds"]:
        # Generate weights once. Full-array transformation is pointwise and
        # uses each row's previously calculated causal normalization.
        W = np.random.default_rng(rf_seed).normal(size=(P//2, X.shape[1]))
        Z = rff(X, P, rf_seed, config["bandwidth"], normalized=False, weights=W)
        for draw in [-1]+list(donor):
            kind = "observed" if draw == -1 else "null"
            null_seed = -1 if draw == -1 else config["null_seeds"][draw]
            for loc, t in enumerate(target_indices):
                targets = y[t-N:t]  # Chronological response labels always fixed.
                b = t-N if draw == -1 else int(donor[draw][loc])
                feature_next = t if draw == -1 else b+N
                if draw != -1 and not feature_next < t-N:
                    raise AssertionError("Donor overlaps response training")
                for intercept in config["intercepts"]:
                    estimates = fitted_forecasts(Z[b:b+N], Z[feature_next:feature_next+1], targets, config, intercept)
                    for estimate in estimates:
                        forecasts.append({"kind":kind, "draw":draw, "null_seed":null_seed,
                            "rf_seed":rf_seed, "intercept":intercept,
                            "date":str(frame.index[t].date()), "window":N, "p":P, "gamma":P/N,
                            "y":y[t], "ha":float(targets.mean()), **estimate})
            print(f"placebo RF seed={rf_seed}, draw={draw}, elapsed={time.perf_counter()-tic:.1f}s", flush=True)
    forecast_frame = pd.DataFrame(forecasts)
    key = ["kind", "draw", "rf_seed", "intercept", "penalty", "date"]
    if forecast_frame.duplicated(key).any() or not np.isfinite(forecast_frame.forecast).all():
        raise AssertionError("Invalid forecast paths")
    # Same target dates and RF draws for every model and null draw.
    assert forecast_frame.groupby(key[:-1]).size().eq(len(target_indices)).all()
    assert forecast_frame.groupby(["kind", "draw", "intercept", "penalty", "date"]).rf_seed.nunique().eq(len(config["rf_seeds"])).all()
    forecast_frame.to_csv(output/"forecasts.csv.gz", index=False, compression={"method":"gzip", "mtime":0})
    ensemble, metric_rows, quantiles = evaluate(forecast_frame)
    ensemble.to_csv(output/"ensemble_forecasts.csv.gz", index=False, compression={"method":"gzip", "mtime":0})
    metric_rows.to_csv(output/"draw_metrics.csv", index=False)
    quantiles.to_csv(output/"null_quantiles.csv", index=False)
    write_manifest(output, config, started, {"data_sha256":sha256(config["data"]),
        "script_sha256":sha256(__file__), "n_target_dates":len(target_indices),
        "first_target":str(frame.index[target_indices[0]].date()),
        "last_target":str(frame.index[target_indices[-1]].date()),
        "null_draws":len(donor), "forecast_rows":len(forecast_frame),
        "elapsed_seconds":time.perf_counter()-tic, "self_tests":checks,
        "donor_invariant":"b+N < t-N; donor test feature strictly precedes response training window",
        "interpretation":"Exploratory historical-prefix local-dependence placebo; not investable and not an exact randomization p-value"})
    return metric_rows, quantiles


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/placebo.json")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        print(json.dumps(self_tests(), indent=2))
    else:
        run(json.loads(Path(args.config).read_text()))
