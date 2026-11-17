# Historical predictor-block placebo

This original exploratory experiment checks whether matching current returns to their aligned economic predictors behaves differently from matching the same return-training window to a much earlier predictor block. It complements the original aligned-data experiment; it is neither a trading strategy nor an exact randomization test.

The prespecified configuration is `configs/placebo.json`: January 1980–December 2020 target dates, rolling N=12 response windows, P=240 random Fourier features, bandwidth 2, fixed RF seeds 11/29/47, both intercept specifications, fixed mean-SSE penalty 1000, and validation selection from `0,.001,.1,1,10,1000,1e9`. The validation tail and deterministic penalty tie rule use the same implementation as the main medium experiment. Twenty distinct null seeds 101–120 define separate donor paths. The raw source is the same inspected official Goyal 2025 snapshot, cut off at 2020, with additional inflation lag zero to match the main source-alignment specification. This does not establish publication-date availability.

For target index t and window N, the real model trains on feature/response rows `t−N,...,t−1` and forecasts with feature row t. In a null draw, choose an integer b uniformly from `0,...,t−2N−1`, train the selected model on predictor rows `b,...,b+N−1` paired with the unchanged current response rows `t−N,...,t−1`, and predict using predictor row `b+N`. Thus the donor test feature satisfies `b+N < t−N`: the complete donor block plus test feature strictly precedes the current response-training window. Donor paths are shared across RF seeds and intercept/penalty specifications to make comparisons paired. They are redrawn independently at successive forecast origins within each null seed.

Low-dimensional predictors retain their original causal expanding normalization from `load_goyal`; fixed hidden weights do not use return labels. Each real/donor training block recomputes RFF column scaling; each inner validation fit recomputes it from its training subsection. The intercept is unpenalized and recovered by training-window centering. No donor return labels replace the current chronological response labels. The mean of those same N current targets supplies the historical-average benchmark in all cases.

Forecasts are averaged across the three RF seeds within each draw, date, intercept specification, and penalty rule. Per-draw results report target MSE, historical-average SSE R², standardized gross paper Sharpe, forecast correlation with the historical average, and complexity diagnostics. Null 5th/50th/95th percentiles and the observed aligned-model statistic are reported separately. No rank-based p-value or significance claim is calculated. Time observations, not RF seeds, define the economic sample.

The null preserves local predictor ordering within each donor block and deliberately excludes recent training predictors. It changes the predictor regime, historical normalization distribution, and alignment of predictive signals; dependencies across successive sampled blocks are not preserved. Residual persistence or nonstationarity can make the observed model look better or worse without identifying nonlinear alpha. A draw's donor sequence can also encode information about historical states; this is an algorithmic diagnostic, not an exchangeability argument. Twenty null draws give only a coarse descriptive range.

Reproduce with:

```sh
PYTHONPATH=src MPLCONFIGDIR=artifacts/mpl OPENBLAS_NUM_THREADS=1 python3 scripts/run_placebo.py --self-test
PYTHONPATH=src MPLCONFIGDIR=artifacts/mpl OPENBLAS_NUM_THREADS=1 python3 scripts/run_placebo.py
```

The runner checks donor bounds, donor contiguity/next-feature alignment, seed reproducibility, prefix invariance of donor sampling, forecast invariance under future predictor mutation, equal target-date coverage, and equal RF-seed coverage. `artifacts/placebo/self_tests.json` records these checks. Raw per-seed forecast paths, ensemble paths, and donor paths are retained locally and ignored by version control. `draw_metrics.csv`, `null_quantiles.csv`, and `manifest.json` retain all draw-level metrics, exact settings, data/source hashes, and execution information. This protocol is written before inspecting the run's results.

## Executed results and audit

The run completed on 18 November 2026 (Asia/Kolkata), in 31.55 seconds with BLAS limited to one thread. It produced 123,984 per-seed forecasts, 9,840 donor selections, 84 model/draw metric rows, and 492 common target months from January 1980 through December 2020. All seven embedded contract checks passed. Every donor next-feature row strictly precedes the current response-training window; the minimum observed separation is one row. An independent comparison of all 5,904 observed-counterpart forecast rows with the main medium experiment found maximum absolute forecast difference `4.95e-12`, consistent with the main file's 12-significant-digit CSV precision. Recorded artifact and source hashes were verified.

The table reports newly executed results. R² values are percentages relative to the same rolling historical-average forecast. Brackets are descriptive 5th–95th percentiles across 20 null draws, not confidence intervals or significance thresholds. Sharpe is the annualized standardized gross paper strategy diagnostic before transaction costs.

| Intercept | Penalty rule | Aligned R² (%) | Null R² 5th–95th (%) | Aligned gross Sharpe | Null gross Sharpe 5th–95th |
|---|---|---:|---:|---:|---:|
| No | Fixed 1000 | 3.6603 | [3.3658, 3.6765] | 0.4098 | [−0.0049, 0.3169] |
| No | Validation selected | 2.8012 | [−0.4515, 3.6988] | 0.1540 | [−0.0714, 0.3159] |
| Yes | Fixed 1000 | 0.0356 | [−0.0881, 0.0595] | 0.3985 | [0.3925, 0.4010] |
| Yes | Validation selected | −0.7391 | [−6.5735, −0.5947] | 0.4065 | [0.2874, 0.4503] |

All four aligned forecast R² values fall inside their respective descriptive null ranges. Thus the experiment does not isolate an aligned-predictor forecast advantage using this loss metric. The positive R² without an intercept is also obtained after removing the actual temporal alignment, so it cannot by itself demonstrate that these predictors contain useful nonlinear forecasting information. The comparison is against a noisy 12-month historical mean; shrinkage toward a smaller forecast can improve this benchmark loss without recovering a predictive relationship.

The no-intercept fixed-penalty strategy's aligned gross Sharpe exceeds the 95th percentile of the 20 null draws. This is a specific observed contrast, not a formal rejection of a zero-signal hypothesis: the descriptive distribution is coarse, the model choices are part of a broader experiment grid, and donor regimes differ from current regimes. It motivates further checks rather than establishing alpha. The other three aligned gross Sharpe values fall inside their null ranges.

The intercept model with fixed penalty is almost identical to the historical-average forecast: aligned forecast correlation is 0.999908 and mean total EDF is 1.2153. Its aligned gross Sharpe 0.3985 is close to the same-date historical-average managed Sharpe 0.3967; null draws produce similarly close behavior. This is the expected strong-shrinkage/intercept mechanism. The validation-selected intercept model has mean total EDF 5.7599, but its R² remains negative relative to the historical average. This illustrates why greater effective complexity, forecast loss, and strategy Sharpe require separate interpretation.

Per-draw paths are preserved, including unfavorable draws. To load them with pandas, use `pd.read_csv(path, keep_default_na=False)`: the literal category `kind="null"` otherwise matches pandas' default missing-value vocabulary. The in-memory evaluation used the explicit category correctly; CSV-derived quantiles were independently recomputed from all 80 null model/draw rows in `tests/test_placebo.py`.

No performance rerun was needed after the audit. The additional pytest checks cover strict donor exclusion, insufficient-prefix rejection, deterministic prefix behavior, retained artifact chronology, null-quantile recomputation, and matching the real counterpart to the main run. These results remain exploratory and apply to this revised-data snapshot, restricted 1980–2020 evaluation sample, and specified N/P/penalty choices.
