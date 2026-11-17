# Reproduction and reassessment protocol

Protocol recorded 18 November 2026. The estimators implement the literature's core mathematics; executed reduced runs are **methodological reproductions**, not exact recovery of published numbers. The [source audit](source_audit.md), [literature review](literature_review.md) and [paper B notes](paper_b_notes.md) record primary text, code, licenses and blockers. In particular, Buncic's latest full paper has not been obtained; its original claims are tested using the available methodological description, without asserting a complete latest-version replication.

## Data, vintage and chronology

Use the official Goyal **PredictorData2025.xlsx** monthly sheet, with URL, retrieval time and SHA-256 recorded in `data/metadata/goyal_2025_manifest.json`. The historical core truncates targets at December 2020. This is a current historical vintage truncated to the paper's end date, not the original 2020 vintage, and does not reconstruct real-time revisions. Never redistribute its locally downloaded observations under the project's software license.

The parser verifies schema, unique increasing consecutive month-end dates and complete-case continuity. It constructs the 14 documented GW inputs and the most recent excess return from inspected fields. The target is `CRSP_SPvw - Rfree`, not the dividend-excluded field and not the annualized bill yield. The exact market universe represented by `CRSP_SPvw` must be described as the inspected GW field; the paper's general description of a CRSP value-weighted index does not establish equivalence to a broader CRSP universe. Differences from the author `GYdata.mat` vintage are recorded in `data/metadata/b_vintage_comparison.json`.

At origin \(t\), information \(G_t\) predicts \(r_{t+1}\). Saved rows are named by their **target month**, so a row labeled \(u\) contains \(G_{u-1}\), the target \(r_u\), and a separate `feature_date`. All outer training target dates precede the test date. The last observed market excess return is included in \(G_t\); the row shift provides the one-period forecast lag, so this input is not shifted a second time by accident.

Before row alignment, each raw predictor is divided by its expanding sample standard deviation (ddof=1), beginning January 1927, with at least 36 observations and without subtracting the mean. At each origin the scale can include that origin's known predictor. The target transformation is

\[
\sigma_{u-1}=\sqrt{\frac1{12}\sum_{j=1}^{12}r_{u-j}^2},
\qquad y_u=r_u/\sigma_{u-1}.
\]

This uses only past returns, not realized volatility from the target month. The initial predictor burn-in gives usable aligned targets around January 1930. Exact first/last target dates and counts come from each manifest, not from an assumed count.

The medium and full configurations use `inflation_lag=0`, matching the source's forecast-origin dating. The small check uses `inflation_lag=1`, an additional publication-delay sensitivity. Neither convention reconstructs full vintage information. Omission of inflation and a documented release-lag variant should accompany any claim of real-time feasibility.

## Estimators and feature construction

Use a fixed maximal Gaussian direction matrix per seed and nested paired features for every candidate. Bandwidth is 2; a pair is \(\sin(2\omega'G),\cos(2\omega'G)\) with \(\omega\sim N(0,I_{15})\). Our columns are interleaved pairs, giving true prefix nesting. Original MATLAB generates cosine and sine blocks separately for each candidate; column order is immaterial to ridge, while identical random-number streams across NumPy and MATLAB are not assumed. The public mirror floors odd nominal counts to complete pairs; our grid contains even actual counts and records P directly.

Each outer window's features are divided by their **training** sample standard deviations. Test features use those same divisors. Degenerate standard deviations are replaced by one below a declared numerical threshold; no full-sample centering/scaling is used. B's `1e-6` added feature-scale offset is not copied, so equality near constant features is not asserted. The global \(\sqrt{2/P}\) kernel normalization cancels when followed by exact per-column standardization; the historical implementation uses the unnormalized paired map explicitly.

The implemented objective is

\[
\min_{a,\beta}\frac1N\|y-a\mathbf1-X\beta\|^2+z\|\beta\|^2.
\]

Configuration field `lambdas` denotes **z in this mean-loss objective**, while the matrix normal equations use \(Nz\). The field name is not permission to reinterpret these numbers as unnormalized SSE penalties. The no-intercept fit sets \(a=0\). The intercept fit centers X and y within training data, fits slopes, and restores \(a=\bar y-\bar X'\hat\beta\); the intercept is never penalized.

Thin SVD provides the entire ridge path and the exact zero-penalty pseudoinverse solution with a documented rank tolerance. Positive penalties filter every singular value; zero-penalty inversion discards only numerically null directions. Primal and dual Cholesky formulations are available and tested for equivalence. No explicit matrix inverse or 12,000-by-12,000 inverse is needed. Rank deficiency is expected in the original linear information set because `de=dp-ep` and `tms=lty-tbl`.

For singular values \(s_j\), save

\[
\mathrm{EDF}_{slopes}=\sum_j\frac{s_j^2}{s_j^2+Nz},
\qquad\mathrm{EDF}_{total}=\mathrm{EDF}_{slopes}+\mathbf1_{intercept}.
\]

At z=0 use numerical rank; centered total EDF cannot exceed N. Save train MSE, coefficient norm, design condition diagnostic, actual P and N along with predictions. A tiny positive z is not labeled exact ridgeless fitting.

## Outer and inner forecast evaluation

Outer windows are rolling 12,60,120 months, with test forecasts at every subsequent available month; `training_indices` also supports expanding and fixed-training modes. Each training row is strictly earlier than the evaluated target. The configuration records a final evaluation split beginning January 2001; because the study design is created after those data exist, this is a **retrospective holdout**, not a prospective untouched sample.

Validation takes a chronological tail **inside** each outer training window. The implemented tail has `max(2, floor(N/3))` observations, with at least four observations left for fitting. Candidate feature divisors are fitted on the inner training prefix. Select the minimum mean validation squared loss, break exact ties toward stronger shrinkage, and refit using all N outer observations. This differs from B's one-observation final holdout and 100-point logarithmic penalty grid, so the implementation is an independent temporal-tuning reassessment. The complete test period is never used to select each date's penalty.

The principal benchmark is the mean of the same N standardized training targets. Also report an expanding historical average, intercept-only equivalence, original-input linear ridge with/without intercept, a constant standardized-market exposure, and documented time-series trend proxies. `momentum=sign(trailing mean standardized return)` and the recency-weighted standardized-return proxy are precisely these implemented proxies; they are not automatically identical to a published cumulative-raw-return momentum rule.

Window comparisons should report both each window's original available sample and their common date intersection. An observed difference across N also changes sample estimation noise, regime adaptation and nominal P/N; it does not isolate a pure intervention on feature count.

## Configuration tiers and known departures

| Tier | Windows | Actual RF dimensions | Draws | Penalties | Interpretation |
|---|---|---|---|---|---|
| `reproduction_small.json` | 12,60 | 2,12,24,120 | seeds 11,29 | 0,0.001,1,1000,1e9 | Short 2018–2020 output for engineering checks; additional inflation delay; bootstrap 99 / block 6 |
| `reproduction_medium.json` | 12,60,120 | 2,12,24,60,120,240,600 | seeds 11,29,47 | 0,0.001,0.1,1,10,1000,1e9 | Historical methodological reproduction and paired ablations; bootstrap 499 / block 12 |
| `reproduction_full.json` | 12,60,120 | Fine even grid through 12,000, denser around interpolation | seeds 1–1000 | 0,0.001,0.01,0.1,1,10,100,1000,1e9 | Computationally expensive future run; its existence does not imply execution |

Every tier includes both intercept choices and chronological validation. The full tier is still not an exact original-paper specification: current vintage, independent random generator, an altered P grid, an expanded penalty set and a different tuning rule remain. Consult saved manifests for the values actually run. Configuration edits after an experiment require a new output directory or a manifest that identifies the rerun; results must not be relabeled retroactively.

## Prediction and economic estimands

Report MSE and mean bias, plus three distinctly named scores:

\[
R^2_{HA}=1-\frac{\sum(y-\hat f)^2}{\sum(y-\hat\mu_{train})^2},\quad
R^2_0=1-\frac{\sum(y-\hat f)^2}{\sum y^2},\quad
R^2_{A,var}=1-\frac{\mathrm{Var}(y-\hat f)}{\mathrm{Var}(y)}.
\]

Keep both per-seed metric averages and metrics of the averaged forecast/strategy; use the latter as the ensemble's deployable path. Repeated seeds share the same returns, so they are not independent financial observations.

The original gross statistic is \(q_u=\hat f_u y_u\), equivalently the raw excess-return exposure \(w_u=\hat f_u/\sigma_{u-1}\). The separate practical rule is

\[
w_u=\mathrm{clip}\!\left(\frac{\hat f_u}{3\sigma_{u-1}},-1,2\right),\quad
q^{net}_u=w_ur_u-\frac{c_{bps}}{10^4}|w_u-w_{u-1}|.
\]

It is an independently specified risk-aversion-3/capped-exposure rule, not the paper's original gross strategy. Charge initial turnover from cash, apply the same rule to the HA benchmark, and evaluate costs at 0, 10, 25 bp. Report the raw buy-and-hold market separately from a constant position in the standardized asset. Mean excess returns annualize by 12 and sample centered volatility by \(\sqrt{12}\). Excess-only compounded wealth/drawdown is labeled a diagnostic, not total funded wealth including the risk-free leg. No financing, shorting, spread/slippage or capacity model is claimed.

## Uncertainty, provenance and acceptance checks

Pair model and HA loss differences on identical months. Use Newey–West lag 4 for loss/alpha regressions; use moving-block resampling with a fixed bootstrap seed for descriptive marginal intervals, main block 12 with 6/24 sensitivity on selected models. A confidence interval excludes no other searched configuration by construction; these are not simultaneous discovery guarantees. Conditional volatility subsets and retrospective subperiods are descriptive. Bootstrap draws of an already predicted path do not propagate all uncertainty from re-estimation, data revision or model selection.

Main alpha controls include standardized market exposure and the HA managed return; add momentum controls as a documented exploratory spanning check. A positive strategy Sharpe is not sufficient to establish incremental alpha. Comparing model-minus-HA Sharpe, loss differences, exposures and controlled alpha provides separate evidence.

Every run saves configuration, source-file hash, data hash, git commit/dirty status, seed list, target dates/counts, elapsed time and forecasts. Analysis writes its own input/script hashes and bootstrap settings. The evidence tables must cite these artifacts. Required numerical and leakage tests cover ridge normalizations, pseudoinverse/minimum norm, primal–dual equality, rank-deficient designs, total EDF and intercept behavior; alignment, chronological training/scaling; reproducible seeds; and cost/turnover mechanics. A milestone passes only after executed outputs, tests, numerical inspection and limitations are recorded.

From the repository root, after installing the pinned environment, the core commands are:

```bash
.venv/bin/python scripts/run_financial.py --config configs/reproduction_small.json
.venv/bin/python scripts/analyze_financial.py artifacts/historical_small
.venv/bin/python scripts/run_financial.py --config configs/reproduction_medium.json
.venv/bin/python scripts/analyze_financial.py artifacts/historical_medium
```

Read the current README for installation, synthetic runs, reporting and the exact validation command. Never infer that the full tier ran merely because a launcher exists.
