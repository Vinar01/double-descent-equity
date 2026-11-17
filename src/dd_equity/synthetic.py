"""Known-DGP experiments A1--A7 with seed-level evidence and fixed test banks.

Static test MSE uses a common independent test bank, so Monte Carlo standard
errors describe training/feature randomness conditional on that bank. Clean
risk is also saved and admits an exact finite-Monte-Carlo bias/variance identity.
"""
from collections import defaultdict
from datetime import datetime, timezone
import json
from pathlib import Path
import time
from typing import Dict, List

import numpy as np
import pandas as pd

from .features import rff
from .numerics import ridge_path
from .provenance import write_manifest


def feature_counts(n: int, ratios) -> List[int]:
    """Always include n-1,n,n+1 to expose the inverse-moment caveat."""
    return sorted({max(1, int(round(n * r))) for r in ratios} | {n-2, n-1, n, n+1, n+2})


def isotropic_expected_excess(n: int, p: int, signal: float, noise: float) -> float:
    """Exact Gaussian-design no-intercept risk, including infinite moments."""
    if abs(p-n) <= 1 and noise > 0:
        return float("inf")
    if p < n:
        return noise * p / (n-p-1) if noise else 0.0
    bias = signal * (1.0-n/p)
    return bias + (noise*n/(p-n-1) if noise else 0.0)


def covariance_spectrum(p: int, kind: str) -> np.ndarray:
    """Unit leading eigenvalue; absolute scale retained rather than normalized."""
    j = np.arange(1, p+1, dtype=float)
    if kind == "flat":
        return np.ones(p)
    if kind in {"slow", "correlated"}:
        return j**-0.6
    if kind == "rapid":
        return np.exp(-np.arange(p)/max(2.0, p/20.0))
    raise ValueError("Unknown covariance spectrum")


def signal_coefficient(eigenvalues: np.ndarray, alignment: str, signal_variance=1.0) -> np.ndarray:
    """Normalize prediction variance, deliberately not Euclidean coefficient norm."""
    p = len(eigenvalues)
    support = min(4, p)
    beta = np.zeros(p)
    if alignment == "high":
        beta[:support] = 1.0
    elif alignment == "low":
        beta[-support:] = 1.0
    else:
        raise ValueError("Unknown signal alignment")
    return beta * np.sqrt(signal_variance / np.dot(beta*beta, eigenvalues))


def nonlinear_signal(G: np.ndarray) -> np.ndarray:
    """A fixed smooth signal, E[f]=0 for independent standard Gaussian inputs."""
    return np.sqrt(2.0)*np.sin(1.5*G[:, 0]) + 0.75*(G[:, 1]**2-1)/np.sqrt(2) + 0.5*G[:, 0]*G[:, 2]


def temporal_coefficients(length: int, dimensions: int, scenario: str):
    """Coefficients at each realized target date; no estimation sees the future."""
    beta = np.zeros((length, dimensions))
    base = np.array([1.0, -0.6, 0.4, 0.2])
    base /= np.linalg.norm(base)
    beta[:, :4] = base
    sigma = np.full(length, 0.5)
    if scenario == "break":
        beta[length//2:, :4] *= -1
    elif scenario == "drift":
        theta = np.linspace(0, np.pi, length)
        beta[:, :4] = np.cos(theta)[:, None]*base
        beta[:, 4:8] = np.sin(theta)[:, None]*base
    elif scenario == "volatility_shift":
        sigma[length//2:] *= 3.0
    elif scenario != "stationary":
        raise ValueError("Unknown temporal scenario")
    return beta, sigma


class _Evidence:
    def __init__(self):
        self.rows = []
        self.predictions = {}

    def record(self, experiment, scenario, seed, n, p, lam, intercept,
               fit, X, y, Xt, yt, ft, noise_variance, extra=None):
        prediction = fit.predict(Xt)
        row = dict(experiment=experiment, scenario=scenario, seed=int(seed), n=int(n),
                   p=int(p), gamma=p/n, lam=float(lam), intercept=bool(intercept),
                   train_mse=float(np.mean((fit.predict(X)-y)**2)),
                   test_mse=float(np.mean((prediction-yt)**2)),
                   excess_risk=float(np.mean((prediction-ft)**2)),
                   coef_norm=float(np.linalg.norm(fit.coef)), edf=float(fit.edf),
                   rank=int(fit.rank), condition=float(fit.condition),
                   oracle_mse=float(np.mean((yt-ft)**2)),
                   baseline_mse=float(np.mean((yt-y.mean())**2)),
                   null_mse=float(np.mean(yt**2)), noise_variance=float(noise_variance),
                   dgp_type="synthetic")
        if extra:
            row.update(extra)
        if not all(np.isfinite(row[k]) for k in ["train_mse", "test_mse", "excess_risk", "coef_norm", "edf"]):
            raise FloatingPointError("Nonfinite synthetic fit or loss")
        self.rows.append(row)
        key = (experiment, scenario, int(n), int(p), float(lam), bool(intercept))
        if key not in self.predictions:
            self.predictions[key] = [0, np.zeros_like(prediction), np.zeros_like(prediction), ft.copy()]
        acc = self.predictions[key]
        if not np.allclose(acc[3], ft, atol=0, rtol=0):
            raise ValueError("Bias/variance requires identical clean test targets across seeds")
        acc[0] += 1
        acc[1] += prediction
        acc[2] += prediction**2

    def bias_variance(self):
        rows = []
        for key, (count, total, squares, truth) in self.predictions.items():
            avg = total/count
            variance = np.maximum(squares/count-avg**2, 0)
            bias = float(np.mean((avg-truth)**2))
            var = float(variance.mean())
            clean_risk = float(np.mean(squares/count - 2*truth*avg + truth**2))
            rows.append(dict(zip(["experiment", "scenario", "n", "p", "lam", "intercept"], key),
                             count=count, test_bank_size=len(truth), bias_squared=bias,
                             variance=var, variance_unbiased=var*count/(count-1) if count > 1 else np.nan,
                             mean_clean_risk=clean_risk, decomposition_residual=clean_risk-bias-var))
        return pd.DataFrame(rows)


def _nested(config, evidence):
    """A1/A2: same ambient DGP and test bank across fitted dimensions and n."""
    nmax = max(config["n_values"])
    counts = {n: feature_counts(n, config["p_ratios"]) for n in config["n_values"]}
    ambient = max(max(ps) for ps in counts.values())
    beta = np.zeros(ambient)
    k = min(config.get("signal_support", 16), ambient)
    beta[:k] = 1.0 / np.arange(1, k+1)**0.5
    beta *= np.sqrt(config.get("signal_variance", 1.0))/np.linalg.norm(beta)
    test_rng = np.random.default_rng(config["test_seed"])
    Xt = test_rng.normal(size=(config["test_size"], ambient))
    ft = Xt @ beta
    for noise in config["noise_variances"]:
        yt = ft + np.sqrt(noise)*test_rng.normal(size=len(ft))
        for seed in config["seeds"]:
            rng = np.random.default_rng(seed)
            X = rng.normal(size=(nmax, ambient))
            y = X @ beta + np.sqrt(noise)*rng.normal(size=nmax)
            for n, ps in counts.items():
                for p in ps:
                    fits = ridge_path(X[:n, :p], y[:n], config["lambdas"], intercept=False)
                    for lam, fit in zip(config["lambdas"], fits):
                        evidence.record("A1" if lam == 0 else "A2", "nested_signal_noise_"+str(noise),
                                        seed, n, p, lam, False, fit, X[:n, :p], y[:n], Xt[:, :p], yt, ft, noise,
                                        dict(ambient_p=ambient, signal_variance=float(beta@beta),
                                             omitted_signal_variance=float(beta[p:]@beta[p:]),
                                             spectrum="flat", alignment="nested_head", theory_moment_diverges=lam==0 and abs(p-n)<=1 and noise>0))


def _spectral(config, evidence):
    """A1 exact reference, A3 spectrum, A4 alignment: explicitly matched DGPs."""
    n = config["spectral_n"]
    ps = sorted(set([max(4, n//2), n-1, n, n+1, 2*n, 4*n]))
    noise = config["spectral_noise_variance"]
    for p in ps:
        for kind in ["flat", "slow", "rapid", "correlated"]:
            eig = covariance_spectrum(p, kind)
            rotation = np.eye(p)
            if kind == "correlated":
                rotation, _ = np.linalg.qr(np.random.default_rng(config["test_seed"]+p).normal(size=(p, p)))
            test_rng = np.random.default_rng(config["test_seed"]+p+500)
            Zt = test_rng.normal(size=(config["test_size"], p))
            Xt = (Zt*np.sqrt(eig)) @ rotation.T
            test_noise = np.sqrt(noise)*test_rng.normal(size=len(Xt))
            for alignment in (["high", "low"] if kind in {"slow", "rapid"} else ["high"]):
                beta_eigen = signal_coefficient(eig, alignment, config["signal_variance"])
                beta = rotation @ beta_eigen
                ft = Xt @ beta
                yt = ft+test_noise
                experiment = "A4" if alignment == "low" else "A3"
                scenario = kind+"_"+alignment+"_matched"
                for seed in config["seeds"]:
                    rng = np.random.default_rng(seed+100000+p)
                    X = (rng.normal(size=(n, p))*np.sqrt(eig)) @ rotation.T
                    y = X @ beta+np.sqrt(noise)*rng.normal(size=n)
                    for lam, fit in zip(config["spectral_lambdas"], ridge_path(X, y, config["spectral_lambdas"], False)):
                        extra = dict(ambient_p=p, spectrum=kind, alignment=alignment,
                                     signal_variance=config["signal_variance"], true_coef_norm=float(np.linalg.norm(beta)),
                                     omitted_signal_variance=0.0, theory_moment_diverges=lam==0 and abs(p-n)<=1 and noise>0)
                        if kind == "flat" and lam == 0:
                            extra["theory_excess_risk"] = isotropic_expected_excess(n, p, config["signal_variance"], noise)
                        evidence.record(experiment, scenario, seed, n, p, lam, False, fit, X, y, Xt, yt, ft, noise, extra)


def _null(config, evidence):
    n = config["spectral_n"]
    ps = [max(4, n//2), n, 2*n, 4*n]
    rngt = np.random.default_rng(config["test_seed"]+900)
    Xt = rngt.normal(size=(config["test_size"], max(ps)))
    ft = np.zeros(len(Xt))
    yt = rngt.normal(size=len(Xt))
    for seed in config["seeds"]:
        rng = np.random.default_rng(seed+200000)
        X = rng.normal(size=(n, max(ps)))
        y = rng.normal(size=n)
        for p in ps:
            for intercept in [False, True]:
                for lam, fit in zip(config["null_lambdas"], ridge_path(X[:, :p], y, config["null_lambdas"], intercept)):
                    evidence.record("A5", "zero_signal", seed, n, p, lam, intercept, fit,
                                    X[:, :p], y, Xt[:, :p], yt, ft, 1.0,
                                    dict(signal_variance=0.0, spectrum="flat", alignment="none", ambient_p=max(ps)))


def _nonlinear(config, evidence):
    n = config["spectral_n"]
    ps = sorted({max(4, 2*int(round(n*r/2))) for r in config["rff_ratios"]})
    rngt = np.random.default_rng(config["test_seed"]+1000)
    Gt = rngt.normal(size=(config["test_size"], 5))
    ft = nonlinear_signal(Gt)
    noise = config["nonlinear_noise_variance"]
    yt = ft+np.sqrt(noise)*rngt.normal(size=len(ft))
    for seed in config["seeds"]:
        rng = np.random.default_rng(seed+300000)
        G = rng.normal(size=(n, 5))
        y = nonlinear_signal(G)+np.sqrt(noise)*rng.normal(size=n)
        for lam, fit in zip(config["nonlinear_lambdas"], ridge_path(G, y, config["nonlinear_lambdas"], True)):
            evidence.record("A6", "nonlinear_linear_baseline", seed, n, 5, lam, True, fit,
                            G, y, Gt, yt, ft, noise, dict(bandwidth=np.nan, normalization="not_applicable"))
        weights = rng.normal(size=(max(ps)//2, 5))
        for p in ps:
            Phi = rff(G, p, seed, config["rff_bandwidth"], True, weights)
            Phit = rff(Gt, p, seed, config["rff_bandwidth"], True, weights)
            for lam, fit in zip(config["nonlinear_lambdas"], ridge_path(Phi, y, config["nonlinear_lambdas"], True)):
                evidence.record("A6", "nonlinear_rff", seed, n, p, lam, True, fit,
                                Phi, y, Phit, yt, ft, noise,
                                dict(bandwidth=config["rff_bandwidth"], normalization="paired_1_over_sqrt_P_over_2",
                                     feature_seed=int(seed+300000), hidden_weights="fixed_prefix_within_seed"))


def _temporal(config, evidence):
    cfg = config["temporal"]
    n, length = cfg["n"], cfg["length"]
    ps = cfg["p_values"]
    dimensions = max(max(ps), 8)
    records = []
    for scenario in ["stationary", "break", "drift", "volatility_shift"]:
        betas, sigmas = temporal_coefficients(length, dimensions, scenario)
        for seed in cfg["seeds"]:
            rng = np.random.default_rng(seed+400000)
            X = rng.normal(size=(length, dimensions))
            truth = np.sum(X*betas, axis=1)
            y = truth+sigmas*rng.normal(size=length)
            for p in ps:
                cells = defaultdict(list)
                for target in range(n, length):
                    train_X, train_y = X[target-n:target, :p], y[target-n:target]
                    fits = ridge_path(train_X, train_y, cfg["lambdas"], False)
                    for lam, fit in zip(cfg["lambdas"], fits):
                        pred = float(fit.predict(X[target:target+1, :p])[0])
                        row = dict(experiment="A7", scenario=scenario, seed=seed, n=n, p=p, gamma=p/n,
                                   lam=lam, forecast_origin=target-1, target_time=target,
                                   training_start=target-n, training_end=target-1,
                                   prediction=pred, target=float(y[target]), truth=float(truth[target]),
                                   noise_sd=float(sigmas[target]), baseline=float(train_y.mean()),
                                   train_mse=float(np.mean((fit.predict(train_X)-train_y)**2)),
                                   coef_norm=float(np.linalg.norm(fit.coef)), rank=fit.rank, edf=fit.edf, condition=fit.condition)
                        records.append(row)
                        cells[lam].append(row)
                for lam, values in cells.items():
                    block = pd.DataFrame(values)
                    evidence.rows.append(dict(experiment="A7", scenario=scenario, seed=seed, n=n, p=p,
                        gamma=p/n, lam=lam, intercept=False, train_mse=float(block.train_mse.mean()),
                        test_mse=float(np.mean((block.prediction-block.target)**2)),
                        excess_risk=float(np.mean((block.prediction-block.truth)**2)),
                        coef_norm=float(block.coef_norm.mean()), rank=float(block["rank"].mean()),
                        edf=float(block.edf.mean()), condition=float(block.condition.max()),
                        oracle_mse=float(np.mean((block.target-block.truth)**2)),
                        baseline_mse=float(np.mean((block.baseline-block.target)**2)),
                        null_mse=float(np.mean(block.target**2)), noise_variance=float(np.mean(block.noise_sd**2)),
                        dgp_type="synthetic_chronological", oos_count=len(block), target_start=n, target_end=length-1))
    return pd.DataFrame(records)


def summarize(raw: pd.DataFrame) -> pd.DataFrame:
    keys = ["experiment", "scenario", "n", "p", "gamma", "lam", "intercept"]
    metrics = ["train_mse", "test_mse", "excess_risk", "coef_norm", "edf", "oracle_mse", "baseline_mse", "null_mse"]
    rows = []
    for key, group in raw.groupby(keys, dropna=False):
        out = dict(zip(keys, key))
        out["count"] = len(group)
        out["theory_moment_diverges"] = bool(group.get("theory_moment_diverges", pd.Series([False])).eq(True).any())
        for metric in metrics:
            values = group[metric].to_numpy()
            out[metric+"_mean"] = float(values.mean())
            out[metric+"_median"] = float(np.median(values))
            out[metric+"_q25"] = float(np.quantile(values, .25))
            out[metric+"_q75"] = float(np.quantile(values, .75))
            # A diagnostic only; not a valid finite-variance SE when moments diverge.
            out[metric+"_mcse"] = float(values.std(ddof=1)/np.sqrt(len(values))) if len(values)>1 else np.nan
        rows.append(out)
    return pd.DataFrame(rows)


def run_synthetic(config: Dict, output) -> pd.DataFrame:
    """Run all seven declared synthetic mechanisms and persist raw evidence."""
    started = datetime.now(timezone.utc).isoformat()
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    evidence = _Evidence()
    timings = {}
    for label, fn in [("A1_A2_nested", _nested), ("A3_A4_spectral", _spectral),
                      ("A5_null", _null), ("A6_nonlinear", _nonlinear)]:
        tick = time.perf_counter()
        fn(config, evidence)
        timings[label] = time.perf_counter()-tick
        print(label+" complete: "+str(len(evidence.rows))+" cumulative static fits", flush=True)
    tick = time.perf_counter()
    temporal = _temporal(config, evidence)
    timings["A7_temporal"] = time.perf_counter()-tick
    raw = pd.DataFrame(evidence.rows)
    if not np.isfinite(raw[["train_mse", "test_mse", "excess_risk", "coef_norm", "edf"]].to_numpy()).all():
        raise FloatingPointError("Nonfinite measured output")
    raw.to_csv(output/"raw.csv", index=False)
    summarize(raw).to_csv(output/"summary.csv", index=False)
    evidence.bias_variance().to_csv(output/"bias_variance.csv", index=False)
    temporal.to_csv(output/"temporal_predictions.csv.gz", index=False, compression="gzip")
    (output/"config.json").write_text(json.dumps(config, indent=2))
    write_manifest(output, config, started, dict(
        experiment_type="synthetic_only", timings_seconds=timings,
        static_test_bank="independent common fixed bank; MCSE conditional on that bank",
        bias_variance="random training data plus random features for A6; finite-ensemble population divisor S",
        normalization="loss / n + lambda ||beta||^2; paired RFF / sqrt(P/2)",
        moment_warning="No finite expected Gaussian noise risk at uncentered P=N-1,N,N+1; sample MCSE there is descriptive only.",
        dgp_notes={
            "A1_A2":"Fixed ambient isotropic DGP, nested observed coordinates; omitted-signal variance saved.",
            "A3_A4":"Matched full-feature DGP per P. Fixed predictive signal variance; coefficient norm changes with alignment. High alignment A3 supplies A4's comparison.",
            "A5":"Independent Gaussian outcomes; true conditional mean zero; explicit intercept and strong shrinkage ablation.",
            "A6":"Five Gaussian inputs; fixed sin/quadratic/interaction signal; output weights fitted; projections fixed per seed and nested across P.",
            "A7":"Rolling chronological one-step prediction of synthetic observations; structural break, rotating coefficients, and noise volatility shift. Not financial evidence."}))
    return raw
