# Independent implementation audit

Audit date: 18 November 2026. The source/data reviewer independently inspected `data.py`, `features.py`, `numerics.py`, `financial.py`, `evaluation.py`, and `scripts/analyze_financial.py`. Tests were written independently in `tests/test_core.py`; the reviewer made no concurrent changes to those implementation modules.

Executed command:

```sh
PYTHONPATH=src MPLCONFIGDIR=artifacts/mpl OPENBLAS_NUM_THREADS=1 python3 -m pytest -q
```

Result at the reviewed snapshot: **16 passed in 1.16 seconds**. This is evidence for the contracts below, not evidence that the financial findings of a paper have been reproduced.

## Mathematical checks

- Positive-penalty primal Cholesky, dual Cholesky, and thin-SVD predictions agree in both underparameterized and overparameterized designs, with and without intercepts. Independently evaluated first-order conditions verify that the matrix penalty is `N*lambda` for mean-SSE loss.
- Minimum-norm interpolation matches an independent pseudoinverse, fits a full-row-rank training system, and is orthogonal to an explicit null-space perturbation that preserves interpolation while increasing coefficient norm.
- A deliberately rank-deficient design verifies rank truncation and intercept accounting. The total EDF equals the trace of the fitted-value operator reconstructed by fitting every response basis vector. It never exceeds N in the centered ridgeless case and approaches one under extreme shrinkage with an intercept.
- Adding a constant to every feature and shifting the response leaves intercept-model predictions equivariant. This detects accidental penalization or omission of the intercept.
- Paired RFF normalization gives unit kernel diagonal, nested feature prefixes use fixed weights, and adding future observations leaves prior point representations invariant within numerical tolerance.

## Chronology and forecasting checks

- A constructed monthly workbook checks the target as `raw_return / sqrt(mean(previous12 raw_returns²))`. The current target is excluded from its volatility denominator.
- Generic predictors are shifted once against the subsequent target. Inflation with `inflation_lag=1` is shifted one additional month before this generic shift. Stored feature dates precede target dates.
- Changing future predictor and return observations leaves every earlier complete aligned row unchanged. Expanding normalization is therefore causal in this prefix test.
- Rolling, expanding, and fixed training windows contain only earlier observations. The financial runner's full forecasts, including validation-selected settings, remain unchanged before a future mutation.
- Historical-average forecasts equal the mean of the exact current training targets. The fake-data runner also verifies unique model rows and strict `train_last<date` output chronology.

## Performance and inference checks

- Unit conversions verify that the paper-style standardized forecast product corresponds to raw asset weight `f/sigma`. The practical mean-variance rule uses `f/(3*sigma)` and clips exposure to `[-1,2]`.
- Turnover is absolute monthly target-weight change, starting from cash; cost is charged once at the first trade and on later changes. The analysis computes this complete chronological path before slicing subperiods, so it does not invent another entry cost at the start of the holdout.
- Raw-market economic performance uses one unit of the asset, with its actual raw return. The standardized market product remains a separate paper-scale diagnostic. This correction was communicated during review and is covered by the analysis test.
- Historical-average SSE R² differs from the variance-error diagnostic when forecasts are biased. A constant biased error example verifies that the latter can look perfect while true forecast SSE remains positive.
- The analysis averages random-feature forecasts before constructing ensemble Sharpe, and separately reports average individual-seed Sharpe. A two-draw example verifies they are numerically distinct and each is calculated from the intended return series.
- Moving-block indices remain in bounds and preserve consecutive observations inside each block. A constant paired loss differential produces an exact constant bootstrap interval, checking that model and benchmark use the same sampled dates.

## Limits and open interpretation issues

These tests do not establish stationarity, point-in-time data availability, valid familywise inference over a large model grid, or realistic trading execution. Current data are a revised official 2025 snapshot; a historical cutoff does not turn them into a real-time vintage. Return volatility scaling is causal, but source publication dates require additional assumptions. The tested fixed feature map is not a fully trained neural network.

The project's validation tail uses more than one held-out observation in its current implementation, whereas Paper B's driver uses one. This is a methodological variant and must be disclosed rather than called an exact reproduction. Initialization and numerical safeguards also differ from source implementations. See [source_audit.md](source_audit.md) and [paper_b_notes.md](paper_b_notes.md).

The practical cost model is a transparent target-weight turnover approximation. It does not model asset-price drift between rebalances, nonlinear impact, borrow costs, margin constraints, or risk-free carry in an excess-return wealth diagnostic. Unclipped paper-scale returns may imply large exposure and should not be presented as a funded account's feasible wealth path.

The suite tests representative and deliberately rank-deficient systems, not every possible invalid configuration. During review the author was advised to reject negative/noninteger inflation lags, to make the configured holdout date explicit in period labels, and to report market-only and market-plus-historical-average alpha separately from a three-control exploratory regression. Any later source changes require rerunning the suite and updating the final execution record.

One initial test used bit-for-bit equality for a fixed RFF map evaluated with different batch sizes. The observed discrepancy was approximately `4e-16`, consistent with floating-point matrix multiplication order; it was changed to an absolute tolerance of `1e-14`. No estimator was altered to accommodate a failing result.
