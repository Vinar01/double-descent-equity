# Executed numerical benchmark and profile

Executed 18 November 2026 with `python3 scripts/benchmark.py --profile-small`. The complete measured repetitions, numerical differences, software/BLAS metadata, code hashes, git state and effective profile configuration are in [benchmark.json](../artifacts/benchmark.json). These are timings on one machine, not a universal speedup claim. No main historical experiment was rerun or overwritten.

## Workloads and numerical agreement

Each deterministic Gaussian design uses seed derived from base 81023, a random response, and 32 independent test rows. The four shapes are (N,P)=(12,12000),(60,600),(120,600),(120,15). Both intercept settings are evaluated. Every workload receives one unmeasured warm-up and five measured repeats; medians below exclude imports and data construction.

The SVD workload is one complete path for mean-loss penalties `[0,0.001,1,1000,1e9]`. The explicit workload is four calls to `fit_ridge` at the four **positive** penalties, using dual Cholesky for P>N and primal Cholesky otherwise. The explicit API computes a thin SVD for rank/condition/EDF diagnostics before its Cholesky solve. Thus these are different public API workloads: **the table does not compare a bare SVD against a bare Cholesky factorization**, and the complete-path advantage includes reuse of one SVD across penalties.

| N | P | Intercept | SVD path median (ms) | Four explicit fits median (ms) | Explicit method |
|---:|---:|:---:|---:|---:|---|
| 12 | 12000 | No | 4.825 | 19.047 | Dual |
| 12 | 12000 | Yes | 4.330 | 19.717 | Dual |
| 60 | 600 | No | 2.332 | 10.961 | Dual |
| 60 | 600 | Yes | 2.331 | 11.446 | Dual |
| 120 | 600 | No | 6.951 | 31.553 | Dual |
| 120 | 600 | Yes | 6.915 | 31.571 | Dual |
| 120 | 15 | No | 0.108 | 0.447 | Primal |
| 120 | 15 | Yes | 0.137 | 0.514 | Primal |

Maximum absolute difference between explicit and SVD test predictions over all shapes, intercept settings and positive penalties was **2.6090e-15**. All predictions were finite; scaled differences passed the prespecified 1e-8 check. EDF differences were zero because both APIs deliberately use the same singular-value formula for their diagnostics; this agreement is not a separate independent validation of that formula. Estimator tests separately check EDF against the smoother trace.

The three wide designs interpolated at zero penalty, with training MSE between 2.68e-30 and 7.90e-30. Centering reduced slope rank by one, while the unpenalized intercept restored total EDF to N. The N=120,P=15 design had rank 15 and total zero-penalty EDF 15 without an intercept or 16 with one; it did not interpolate an arbitrary response. At z=1e9, the N=12,P=12000 total EDF with intercept was 1.000011, and the corresponding no-intercept EDF was 1.2022e-5. These values refer to these raw Gaussian designs, not the historical feature-standardized data.

## Memory and algorithmic scope

`ridge_path` calls SciPy `svd(..., full_matrices=False)`. It retains min(N,P) singular values and thin singular-vector factors, including their numerically small values for positive-penalty filtering. At z=0, a tolerance selects numerical rank. For P≫N it does not form P-by-P covariance or inverse matrices. Explicit dual Cholesky forms an N-by-N Gram matrix; primal Cholesky is used here only when P≤N, giving a P-by-P matrix no larger than the sample dimension. There is no explicit inverse in either implementation.

The N=12,P=12000 input matrix contains 144,000 float64 values, or 1,152,000 bytes. A hypothetical dense 12000-by-12000 float64 matrix alone would require 1,152,000,000 bytes; it is not allocated by these workloads. This arithmetic is not a measured peak-RSS claim: SVD workspaces, array copies and outputs also occupy memory, and the benchmark does not measure peak resident memory. Its JSON flag about avoiding large P² allocation records the inspected algorithm, not runtime allocation instrumentation.

## Small chronological financial profile

`--profile-small` runs the existing `reproduction_small.json` settings into a separate `artifacts/benchmark_profile_small` directory. It preserves the main small/medium/large results. It includes both RF seeds, both intercept choices, windows 12/60, four RF dimensions, fixed penalties, inner temporal selection, workbook parsing and compressed output. It does not run the later statistical-analysis stage.

Measured outer elapsed time was **1.347 seconds**. The profile recorded 2,380,665 function calls; top cumulative entries include:

| Function/work | Calls | Cumulative seconds |
|---|---:|---:|
| `ridge_path` | 2592 | 0.445 |
| Workbook loading/transformation | 1 | 0.322 |
| Chronological `select_penalty` | 1296 | 0.285 |
| SciPy SVD | 2592 | 0.243 |
| CSV output | 2 | 0.238 |

Cumulative entries are nested and cannot be added: inner selection calls the same ridge path, and workbook parsing/output include library calls. At this short output horizon, workbook loading and serialization are substantial, while repeated decompositions are the primary fitted-model work. This does not establish their percentage of runtime in the full paper-style 1,000-seed experiment. The profile includes cProfile overhead, so its duration should not be treated as an uninstrumented throughput estimate. Full top 30 output is in [benchmark_profile.txt](../artifacts/benchmark_profile.txt); a binary pstats file is also saved locally.

## Execution environment and limits

Measured platform: macOS 15.4.1, arm64, 10 logical CPUs; Python 3.9.6; NumPy 2.0.2; SciPy 1.13.1; threadpoolctl 3.6.0. SciPy's reported OpenBLAS 0.3.27 runtime used **one thread** under threadpoolctl and matching thread environment settings. Exact build information is embedded in the JSON. NumPy's configuration may describe a different linked numerical backend; the runtime list is therefore recorded rather than assuming every kernel uses the same BLAS implementation.

The estimator tests and this benchmark check numerical agreement and finiteness. They do not establish superiority under arbitrary condition numbers, hardware, thermal state or thread counts. A reproducible next optimization experiment would compare cached spectrum diagnostics versus pure dual solves at the same outputs, followed by full-path equivalence checks. It should not remove rank/EDF diagnostics merely to report a favorable timing.

To reproduce:

```bash
python3 scripts/benchmark.py --repeats 5 --threads 1 --profile-small
```

`threadpoolctl` is optional for running the script; if unavailable, environment settings are still requested before imports, and the missing runtime inspection is recorded. Install it explicitly to match this measured thread-control setup. Use a fresh output path to preserve this run when benchmarking another environment. JSON nonfinite condition diagnostics are represented as `null`; a null condition here means numerical singularity, not a failed solver.
