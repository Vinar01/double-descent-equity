#!/usr/bin/env python3
"""Deterministic solver benchmark; optionally profile the small historical run.

This measures the public estimator APIs, including their spectrum diagnostics.
Explicit positive-penalty fits recompute an SVD before their Cholesky solve;
their timings are not a comparison of bare factorization algorithms.
"""
import argparse
import contextlib
import hashlib
import json
import os
import platform
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def git_value(*arguments):
    result = subprocess.run(["git", *arguments], capture_output=True, text=True,
                            check=False)
    return result.stdout.strip() if result.returncode == 0 else None


def strict_json(value):
    """Keep JSON standards-compliant when a centered design is singular."""
    if isinstance(value, dict):
        return {str(k): strict_json(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [strict_json(v) for v in value]
    if isinstance(value, float) and not __import__("math").isfinite(value):
        return None
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="artifacts/benchmark.json")
    parser.add_argument("--repeats", type=int, default=5)
    parser.add_argument("--threads", type=int, default=1)
    parser.add_argument("--profile-small", action="store_true")
    args = parser.parse_args()
    if args.repeats < 1 or args.threads < 1:
        parser.error("repeats and threads must be positive")
    # Set before importing numerical libraries; threadpoolctl also controls
    # already loaded runtimes when it is installed.
    thread_names = ["OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                    "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"]
    for name in thread_names:
        os.environ[name] = str(args.threads)
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
    import numpy as np
    import scipy
    from dd_equity.numerics import fit_ridge, ridge_path
    try:
        import threadpoolctl
        controller = threadpoolctl.threadpool_limits(limits=args.threads)
        thread_info = threadpoolctl.threadpool_info
        threadpool_version = threadpoolctl.__version__
    except ImportError:
        controller = contextlib.nullcontext()
        thread_info = lambda: []
        threadpool_version = None

    def timed(call):
        durations = []
        for _ in range(args.repeats):
            start = time.perf_counter()
            result = call()
            durations.append(time.perf_counter() - start)
        return result, {"seconds": durations,
                        "median_seconds": float(np.median(durations)),
                        "minimum_seconds": min(durations),
                        "maximum_seconds": max(durations)}

    penalties = [0.0, 0.001, 1.0, 1000.0, 1e9]
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    result = {"created_utc": datetime.now(timezone.utc).isoformat(),
              "seed": 81023, "repeats": args.repeats, "warmups": 1,
              "mean_loss_penalties": penalties,
              "timing_scope": "public estimator APIs; explicit fits include thin-SVD diagnostics",
              "shapes": [[12, 12000], [60, 600], [120, 600], [120, 15]],
              "python": sys.version, "numpy": np.__version__,
              "scipy": scipy.__version__, "threadpoolctl": threadpool_version,
              "platform": platform.platform(), "machine": platform.machine(),
              "logical_cpus": os.cpu_count(),
              "requested_threads": args.threads,
              "thread_environment": {name: os.environ[name] for name in thread_names},
              "git_commit": git_value("rev-parse", "HEAD"),
              "git_status_porcelain": git_value("status", "--porcelain"),
              "script_sha256": digest(__file__),
              "numerics_sha256": digest("src/dd_equity/numerics.py"),
              "numpy_configuration": np.show_config(mode="dicts"), "cases": []}

    with controller:
        result["threadpools"] = thread_info()
        for n, p in result["shapes"]:
            rng = np.random.default_rng(result["seed"] + n * 100000 + p)
            X = rng.normal(size=(n, p))
            y = rng.normal(size=n)
            test = rng.normal(size=(32, p))
            method = "primal" if p <= n else "dual"
            for intercept in [False, True]:
                path_call = lambda: ridge_path(X, y, penalties, intercept)
                explicit_call = lambda: [fit_ridge(X, y, z, intercept, method)
                                         for z in penalties[1:]]
                # Warm each workload once; startup/import time is excluded.
                path_call()
                explicit_call()
                path, path_time = timed(path_call)
                explicit, explicit_time = timed(explicit_call)
                checks = []
                for z, reference, actual in zip(penalties[1:], path[1:], explicit):
                    expected_prediction = reference.predict(test)
                    prediction = actual.predict(test)
                    delta = float(np.max(np.abs(prediction - expected_prediction)))
                    relative = delta / max(1.0, float(np.max(np.abs(expected_prediction))))
                    edf_delta = abs(reference.edf - actual.edf)
                    if not np.isfinite(prediction).all() or relative > 1e-8 or edf_delta > 1e-10:
                        raise AssertionError("Numerical solver agreement check failed")
                    checks.append({"z": z, "max_prediction_abs_difference": delta,
                                   "scaled_prediction_difference": relative,
                                   "edf_svd": reference.edf, "edf_explicit": actual.edf,
                                   "edf_abs_difference": edf_delta})
                residual = float(np.mean((path[0].predict(X)-y)**2))
                case = {"n": n, "p": p, "intercept": intercept,
                        "explicit_method": method,
                        "svd_full_five_penalty_path": path_time,
                        "explicit_four_positive_penalty_fits": explicit_time,
                        "checks": checks, "ridgeless_train_mse": residual,
                        "ridgeless_edf": path[0].edf,
                        "design_rank": path[0].rank,
                        "condition": path[0].condition,
                        "thin_svd_retained_dimension": min(n, p),
                        "cholesky_matrix_dimension": min(n, p),
                        "forbidden_large_p_squared_matrix_allocated": False}
                result["cases"].append(case)
                print(f"N={n} P={p} intercept={intercept} SVD-path="
                      f"{path_time['median_seconds']:.6f}s {method}-4fits="
                      f"{explicit_time['median_seconds']:.6f}s maxdiff="
                      f"{max(v['max_prediction_abs_difference'] for v in checks):.3g}",
                      flush=True)

        if args.profile_small:
            import cProfile
            import io
            import pstats
            from dd_equity.financial import run
            source = Path("configs/reproduction_small.json")
            config = json.loads(source.read_text())
            # Preserve the already executed historical artifacts.
            config["name"] = "benchmark_profile_small"
            config["output"] = "artifacts/benchmark_profile_small"
            profiler = cProfile.Profile()
            start = time.perf_counter()
            profiler.runcall(run, config)
            elapsed = time.perf_counter()-start
            profile_file = output.with_name("benchmark_profile.prof")
            profiler.dump_stats(str(profile_file))
            stream = io.StringIO()
            stats = pstats.Stats(profiler, stream=stream).sort_stats("cumulative")
            stats.print_stats(30)
            text_file = output.with_name("benchmark_profile.txt")
            text_file.write_text(stream.getvalue())
            rows = []
            for (filename, line, function), (primitive, calls, own, cumulative, _) in stats.stats.items():
                rows.append({"file": filename, "line": line, "function": function,
                             "primitive_calls": primitive, "calls": calls,
                             "own_seconds": own, "cumulative_seconds": cumulative})
            rows.sort(key=lambda row: row["cumulative_seconds"], reverse=True)
            result["profile"] = {"source_config": str(source),
                                 "source_config_sha256": digest(source),
                                 "effective_config": config, "elapsed_seconds": elapsed,
                                 "stats_text": str(text_file), "stats_binary": str(profile_file),
                                 "top_cumulative_functions": rows[:30]}
            print(f"Small historical profile: {elapsed:.3f}s; {text_file}", flush=True)

    result["max_prediction_abs_difference"] = max(
        check["max_prediction_abs_difference"] for case in result["cases"]
        for check in case["checks"])
    result["checks_passed"] = True
    output.write_text(json.dumps(strict_json(result), indent=2, allow_nan=False)+"\n")
    print(output, flush=True)


if __name__ == "__main__":
    main()
