# Resume evidence and defensible project language

This document separates completed implementation and executed evidence from unfinished work. The project is an independent methodological reproduction and original robustness study of **aggregate US market returns**, not stock-level cross-sectional alpha research. The original papers are cited research, not the candidate's publications. Full access to the latest Paper C text, exact historical-vintage replication, and the full publication-scale grid remain incomplete. Three RF seeds in the historical experiments do not reproduce a paper's much larger Monte Carlo study.

Descriptions and bullets below are candidates for use only after the candidate can explain the code, assumptions, and limitations. They claim no live trading record, discovered production alpha, original theorem, publication, or universal resolution of the literature.

## A. Project descriptions

### 50 words

Investigated when overparameterized random feature models improve equity return forecasts. Built numerically stable ridge and minimum norm estimators, synthetic mechanism experiments, and chronological US market backtests. Compared intercept choices, effective complexity, historical averages, trading costs, and predictor block placebos; preserved uncertainty, provenance, and limitations instead of asserting universal predictive alpha.

### 100 words

Built an independent research pipeline connecting double descent theory with aggregate US equity return prediction. Implemented minimum norm interpolation, ridge regression, fixed random Fourier features, unpenalized intercepts, and effective degrees of freedom using stable numerical methods. Independently executed synthetic covariance, signal, noise, nonlinear, and nonstationary experiments alongside chronological Goyal predictor backtests. Compared historical averages, regularized linear models, forecast ensembles, transaction costs, and historical predictor block placebos. Results show that nominal feature count, forecast accuracy, and economic performance answer different questions. Some configurations improve loss, while confidence intervals, intercept treatment, and recent sample behavior prevent a universal complexity or alpha claim.

### 200 words

This independent research project asks when model complexity beyond interpolation produces useful equity return forecasts rather than merely attractive risk curves. I implemented stable minimum norm and ridge estimators, paired random Fourier features, unpenalized intercepts, and singular value based effective degrees of freedom. Controlled synthetic experiments vary signal strength, covariance spectra, signal alignment, nonlinear structure, and changing regimes. Historical experiments use official Goyal aggregate market predictors with causal scaling, rolling estimation, training only validation, and repeated feature seeds. They compare historical average forecasts, regularized linear models, intercept specifications, forecast aggregation, and explicit exposure and transaction cost rules. A separate historical predictor block placebo preserves local predictor ordering while disrupting contemporaneous alignment, and a strict inflation lag extension evaluates 2021 through 2025. The evidence is conditional: forecast loss can improve without a clear net Sharpe improvement, and heavily shrunk intercept models closely track the historical average. Some individual statistical contrasts are positive; the project preserves these alongside failures and avoids blanket conclusions. Every reported metric links to configuration, data checksum, executed output, and uncertainty analysis. The study is a methodological reproduction and original robustness investigation, with incomplete access to the latest critique and an unexecuted full publication scale grid explicitly documented.

Word counts use whitespace-separated words and exclude the headings.

## B. Technical contribution map

| Category | Completed contribution | Evidence and boundary |
|---|---|---|
| Estimators | OLS/minimum-norm least squares, ridge paths, unpenalized intercept recovery, linear and paired RFF regressions, historical-average forecasts | [numerics.py](../src/dd_equity/numerics.py), [financial.py](../src/dd_equity/financial.py). These are implementations of established methods. |
| Numerical methods | Thin SVD, singular-value rank tolerance, primal/dual Cholesky paths, spectral EDF including the intercept | [core tests](../tests/test_core.py) independently verify normal equations, null-space minimum norm, primal/dual agreement, and smoother trace. Actual financial paths use thin SVD; a tested dual backend is not claimed to be the backend of every reported run. |
| Time-series construction | Subsequent-month targets, prior-return RMS scaling, causal expanding predictor scaling, rolling/fixed/expanding windows, chronological inner validation | [data.py](../src/dd_equity/data.py), [financial.py](../src/dd_equity/financial.py), [data manifest](../data/metadata/goyal_2025_manifest.json). Causal code does not establish point-in-time source-data availability. |
| Methodological reproduction | Executed aggregate-return RFF experiments with original predictor information, short rolling windows, large nominal dimension, intercept/penalty comparisons, and ensemble/individual-seed statistics | [medium](../configs/reproduction_medium.json), [large P](../configs/reproduction_large_p.json), and their executed manifests. This is not exact numerical reproduction of all three papers. |
| Original mechanism experiments | Known-DGP A1–A7 experiments for interpolation, regularization, covariance spectra, signal alignment, zero signal, nonlinear signals, and structural changes | [synthetic.py](../src/dd_equity/synthetic.py), [synthetic configuration](../configs/synthetic_medium.json), [seed-level results](../artifacts/synthetic_medium/raw.csv). The mechanisms are not claimed as novel mathematical discoveries. |
| Original financial robustness | Predictor-block placebos with strict historical exclusion; publication-lag, bandwidth, predictor-set, window-mode, and recent-sample variants | [placebo runner](../scripts/run_placebo.py), [placebo protocol](placebo_protocol.md), configurations and retained artifacts. Retrospective variants do not create a prospectively untouched test. |
| Statistical/economic evaluation | Paired moving-block loss/Sharpe uncertainty, HAC alpha controls, forecast aggregation, clipped raw-asset exposure, turnover and cost sensitivity | [evaluation.py](../src/dd_equity/evaluation.py), [analysis script](../scripts/analyze_financial.py). Intervals are marginal and exploratory; no familywise discovery claim. |
| Project-specific findings | Conditional forecast gains can coexist with uncertain economic gains; strong-shrinkage intercept models approach the historical average; nonlinear synthetic signal can favor RFFs | Evidence E2–E8 below. These are findings of this project, not established universal facts or claims of priority. |

## C. Verified result ledger

All financial rows use the inspected official `PredictorData2025.xlsx`, SHA-256 `8d210b779442a5a9206702060aac67c1de4283186c0f167ebdb4488d149be872`. This is a revised snapshot through 2025. Targets are monthly `CRSP_SPvw−Rfree`, divided by the prior 12-month RMS for the forecasting exercise. Historical model rows average forecasts from RF seeds 11, 29, and 47 before evaluation. Lambda denotes **mean-SSE** regularization; the matrix penalty is `N*lambda`.

Financial loss improvement is `MSE(HA)−MSE(model)`, so positive favors the model. R² values below are percentages and use historical-average SSE. Financial 95% intervals use 499 paired moving-block resamples, block length 12 months, seed 1701. They are marginal intervals, not corrections for the complete model search. Practical net Sharpe uses `clip(f/(3*sigma),−1,2)` and 10 bps per unit target-weight turnover, matched to the HA strategy. Paper gross Sharpe instead uses the standardized product `f*y`; the two are not interchangeable.

| ID | Dataset, dates and model | Baseline and measured result | Uncertainty | Supporting artifact and exact row selection | Command |
|---|---|---|---|---|---|
| E1 | Synthetic A1, `nested_signal_noise_0.25`, N=64; 20 training seeds, fixed 2,048-point test set; minimum-norm fit | Median test MSE decreases from 15.031020 at P=64 to 1.107608 at P=256: difference −13.923412. Training interpolation occurs in both cases. | IQRs are [9.030843,257.866575] and [1.083445,1.124832], respectively; these are **not** confidence intervals. The theoretical mean risk diverges at the interpolation boundary, so a mean/normal CI is inappropriate there. | [synthetic summary](../artifacts/synthetic_medium/summary.csv): `experiment=A1, scenario=nested_signal_noise_0.25, n=64, lam=0, p∈{64,256}`; [raw](../artifacts/synthetic_medium/raw.csv) and [manifest](../artifacts/synthetic_medium/manifest.json) | C1 |
| E2 | Synthetic A6, five Gaussian inputs with fixed sine/quadratic/interaction signal, N=64, P=256 RFF, lambda=.01, intercept; 20 matched seeds | Same-lambda linear predictor baseline: mean test MSE 1.743147 versus RFF 1.292180; RFF minus linear difference −0.450966 | Paired training-seed Student t 95% interval [−0.505110,−0.396823], conditional on the shared fixed test set; this does not measure test-population uncertainty or financial performance. | [raw](../artifacts/synthetic_medium/raw.csv): `experiment=A6,lam=.01`, compare `scenario=nonlinear_rff,p=256` with `nonlinear_linear_baseline,p=5`, joined by seed. [summary](../artifacts/synthetic_medium/summary.csv). Derivation command below. | C1 + C7 |
| E3 | Goyal, Jan 1931–Dec 2020, 1,080 targets; N=12, P=600, no intercept, validation-selected lambda | HA baseline MSE 1.262605; model MSE 1.204073, R² 4.635803%; loss improvement .058532. Practical net Sharpe .406343 versus HA .407014: difference −.000671. | Loss improvement CI [.020092,.100361]; net-Sharpe difference CI [−.196886,.225894] | [medium summary](../artifacts/historical_medium/summary.csv): `window=12,model=rff,p=600,intercept=False,penalty=cv,period=all,cost_bps=10`; [manifest](../artifacts/historical_medium/manifest.json), [analysis provenance](../artifacts/historical_medium/analysis_manifest.json) | C2 |
| E4 | Same sample and N/P as E3, with intercept, fixed lambda=1000 | HA baseline; model R² .093375%, mean total EDF 1.521852 despite 600 features, forecast correlation with HA .999528. Practical net-Sharpe difference .001996. | Loss improvement .001179, CI [−.000028,.002640]; net-Sharpe difference CI [−.003672,.008069]. EDF/correlation are descriptive, not uncertainty intervals. | Same [medium summary](../artifacts/historical_medium/summary.csv), `intercept=True,penalty=1000`, otherwise E3 filters | C2 |
| E5 | Goyal, Jan 1931–Dec 2020, 1,080 targets; N=12, P=12,000, no intercept, fixed lambda=1000 | HA baseline; R² 5.261327%, loss improvement .066430. Practical net Sharpe .441080 versus HA .407014: difference .034066. Mean EDF 6.067482, versus 12,000 nominal features. | Loss improvement CI [.035016,.105077]; net-Sharpe difference CI [−.162940,.230272]. This fixed specification is part of the explored grid, not a validated discovery. | [large-P summary](../artifacts/historical_large_p/summary.csv): `model=rff,p=12000,intercept=False,penalty=1000,period=all,cost_bps=10`; [manifest](../artifacts/historical_large_p/manifest.json) | C3 |
| E6 | Same large-P sample, N=12 and P=12,000, intercept included | At lambda=1000, R² .134563%, loss improvement .001699. At lambda=1e9, total EDF 1.000011, R² approximately zero, and net Sharpe matches HA to within 3e-8. | Lambda=1000 loss improvement CI [−.009837,.013527]. Lambda=1e9 net-Sharpe difference −2.54e-8, CI [−1.23e-7,7.68e-8]; tiny numerical differences do not imply an economic edge. No paired CI for the intercept contrast itself is claimed. | Same [large-P summary](../artifacts/historical_large_p/summary.csv), `intercept=True,penalty∈{1000,1000000000}` | C3 |
| E7 | Goyal, Jan 2021–Dec 2025 retrospective extension, 60 targets; additional inflation publication lag=1, N=12, P=600, intercept, validation-selected lambda | Same-window HA baseline; R² −.894645%, loss improvement −.008776. Practical net Sharpe .546597 versus HA .607874: difference −.061277. | Loss improvement CI [−.069446,.046536]; net-Sharpe difference CI [−.630691,.269552]. This short revised-data extension is not a prospectively frozen real-time evaluation. | [extension summary](../artifacts/holdout2021/summary.csv): `window=12,model=rff,p=600,intercept=True,penalty=cv,period=all,cost_bps=10`; [manifest](../artifacts/holdout2021/manifest.json) | C4 |
| E8 | Goyal, Jan 1980–Dec 2020, 492 targets; N=12, P=240, fixed lambda=1000; 20 historical-prefix donor draws | With intercept: observed R² .035640%, versus null median −.001392%; observed gross paper Sharpe .398529 versus HA .396680. Without intercept: observed R² 3.660277% and gross paper Sharpe .409752. | Descriptive null R² 5th–95th ranges: intercept [−.088130,.059465]%, no intercept [3.365821,3.676485]%. No-intercept gross Sharpe exceeds its null 95th percentile .316918; **no p-value or formal significance claim** follows. | [all draw metrics](../artifacts/placebo/draw_metrics.csv), [null quantiles](../artifacts/placebo/null_quantiles.csv): fixed rule, both intercept values; [manifest](../artifacts/placebo/manifest.json), [protocol](placebo_protocol.md) | C5 |

E3 and E5 demonstrate why a forecast gain is not the same statement as an established net-Sharpe gain. They do not prove that no configuration contains alpha. For example, the medium P=600/N=12 CV paper-scale regressions have pointwise HA-controlled HAC alpha t-statistics 2.3332 without an intercept and 2.1972 with one. Those positive contrasts remain in the artifacts; they are not adjusted for the broader search, and they use a different economic scale from practical net returns. Do not replace this evidence with a blanket “all alpha disappears” statement. Do not use the numerical significance of a benchmark regressed on itself as evidence.

### Reproduction commands

Run from the repository root after acquiring the official workbook using [download_data.py](../scripts/download_data.py). These commands reproduce experiments; re-running them overwrites the named artifact directory, so preserve the recorded snapshots first if comparing software versions.

```sh
# C1: synthetic mechanisms
PYTHONPATH=src MPLCONFIGDIR=artifacts/mpl OPENBLAS_NUM_THREADS=1 python3 scripts/run_synthetic.py --config configs/synthetic_medium.json --output artifacts/synthetic_medium

# C2: main historical study and its statistical/economic summaries
PYTHONPATH=src MPLCONFIGDIR=artifacts/mpl OPENBLAS_NUM_THREADS=1 python3 scripts/run_financial.py --config configs/reproduction_medium.json
PYTHONPATH=src MPLCONFIGDIR=artifacts/mpl OPENBLAS_NUM_THREADS=1 python3 scripts/analyze_financial.py artifacts/historical_medium

# C3: large nominal dimension
PYTHONPATH=src MPLCONFIGDIR=artifacts/mpl OPENBLAS_NUM_THREADS=1 python3 scripts/run_financial.py --config configs/reproduction_large_p.json
PYTHONPATH=src MPLCONFIGDIR=artifacts/mpl OPENBLAS_NUM_THREADS=1 python3 scripts/analyze_financial.py artifacts/historical_large_p

# C4: strict-lag recent extension
PYTHONPATH=src MPLCONFIGDIR=artifacts/mpl OPENBLAS_NUM_THREADS=1 python3 scripts/run_financial.py --config configs/holdout2021.json
PYTHONPATH=src MPLCONFIGDIR=artifacts/mpl OPENBLAS_NUM_THREADS=1 python3 scripts/analyze_financial.py artifacts/holdout2021

# C5: original historical predictor-block placebo
PYTHONPATH=src MPLCONFIGDIR=artifacts/mpl OPENBLAS_NUM_THREADS=1 python3 scripts/run_placebo.py --config configs/placebo.json

# C6: generated synthetic/main financial figures
PYTHONPATH=src MPLCONFIGDIR=artifacts/mpl OPENBLAS_NUM_THREADS=1 python3 scripts/make_figures.py --synthetic artifacts/synthetic_medium --financial artifacts/historical_medium
```

C7 independently recomputes the E2 paired interval from executed seed-level outputs; it does not run another DGP:

```python
import numpy as np
import pandas as pd
from scipy.stats import t

r = pd.read_csv("artifacts/synthetic_medium/raw.csv", low_memory=False)
a = r[(r.experiment == "A6") & (r.scenario == "nonlinear_rff") & (r.p == 256) & (r.lam == .01)]
b = r[(r.experiment == "A6") & (r.scenario == "nonlinear_linear_baseline") & (r.lam == .01)]
paired = a.merge(b, on="seed", suffixes=("_rff", "_linear"), validate="one_to_one")
delta = paired.test_mse_rff - paired.test_mse_linear
print(delta.mean(), t.interval(.95, len(delta)-1, loc=delta.mean(), scale=delta.std(ddof=1)/np.sqrt(len(delta))))
```

Run C7 with the pinned Python environment, for example by pasting it into `python3` from the repository root. A6 uses the shared test seed `901177+1000`; its seed-level uncertainty is conditional on that fixed test sample.

## D. Resume bullet candidates

### Emphasizing ML theory

- **M1:** Implemented and numerically verified minimum-norm interpolation, primal/dual ridge, and intercept-aware effective degrees of freedom; executed controlled experiments spanning covariance spectra, signal alignment, noise, nonlinear structure, and changing regimes.
- **M2:** Demonstrated synthetic double descent and distinguished nominal dimension from effective complexity, including a 12,000-feature equity model shrinking to approximately one degree of freedom under strong regularization.

### Emphasizing quantitative research

- **Q1:** Built chronological aggregate US equity return experiments with matched historical-average and linear benchmarks, training-only validation, turnover costs, HAC inference, and paired block uncertainty; evaluated historical and 2021–2025 extension samples.
- **Q2:** Measured a conditional 5.26% HA-relative forecast R² for a fixed 12,000-feature specification while its net-Sharpe advantage remained uncertain; investigated intercept treatment, benchmark choice, and historical predictor-block placebos.

### Balanced pair suitable for a Trexquant application

- **T1:** Researched double descent in aggregate equity return prediction; implemented stable random-feature ridge and minimum-norm models through 12,000 features, with causal walk-forward evaluation, intercept ablations, and matched simple benchmarks.
- **T2:** Separated forecast improvements from economic performance using effective degrees of freedom, transaction costs, HAC controls, and paired block uncertainty; preserved counterexamples and predictor-block placebos to qualify claims about complexity.

The balanced pair is the recommended concise entry. Discuss the nonlinear synthetic positive result as evidence that the study tests both success and failure conditions, rather than presupposing an anti-complexity conclusion. If space allows only one numerical result, attach the uncertainty and specification behind Q2; do not write “generated alpha” or “improved Sharpe” without qualification.

## E. Strongest conditional research finding

**A nominal complexity gain can be real for one forecast metric without establishing an economic gain, and its interpretation changes with the intercept and shrinkage.** In the fixed P=12,000/N=12/lambda=1000 no-intercept specification, historical-average-relative R² is 5.2613%, but the practical net-Sharpe difference is only .0341 with marginal 95% interval [−.1629,.2303]. Including the intercept changes R² to .1346%, and extreme shrinkage makes the same nominally large intercept model behave like the historical mean. This finding is conditional on the snapshot, sample, feature seeds, and evaluation rule; it coexists with the positive nonlinear synthetic result E2 and does not resolve the entire empirical literature.

## F. Research defensibility: claim-to-evidence links

| Claim | Source code and experiment | Executed result | Figure | Statistical support | Research-report section |
|---|---|---|---|---|---|
| M1: correct estimators and controlled mechanisms | [numerics](../src/dd_equity/numerics.py), [synthetic DGPs](../src/dd_equity/synthetic.py), [configuration](../configs/synthetic_medium.json), [tests](../tests/test_core.py) | E1/E2; [synthetic raw results](../artifacts/synthetic_medium/raw.csv) | [double descent](../reports/figures/double_descent.png), [covariance spectra](../reports/figures/covariance_spectra.png), [signal alignment](../reports/figures/signal_alignment.png) | Monte Carlo summaries and E2 paired seed interval; rank/normal-equation/trace tests | [§13 Synthetic results](../reports/research_report.md#13-synthetic-results-controlled-mechanisms-a1a7), [§16 Generalization analysis](../reports/research_report.md#16-generalization-analysis) |
| M2: interpolation and effective complexity differ | [ridge paths](../src/dd_equity/numerics.py), [large-P config](../configs/reproduction_large_p.json) | E1/E6; [large-P summary](../artifacts/historical_large_p/summary.csv) | [effective complexity](../reports/figures/effective_complexity.png), [large-P comparison](../reports/figures/large_p_comparison.png) | EDF is calculated from the smoother spectrum and verified by independent trace tests; E6 describes tiny Sharpe differences for that specification, not a formal equivalence test | [§9 Ridge regularization and effective complexity](../reports/research_report.md#9-ridge-and-effective-complexity), [§15 Methodological re-evaluation](../reports/research_report.md#15-intercept-centering-aggregation-and-matched-edf) |
| Q1: causal and economically matched evaluation | [data](../src/dd_equity/data.py), [financial runner](../src/dd_equity/financial.py), [economic/statistical analysis](../scripts/analyze_financial.py), [extension config](../configs/holdout2021.json) | E3/E4/E7; [extension summary](../artifacts/holdout2021/summary.csv) | [financial benchmarks](../reports/figures/financial_benchmarks.png), [regime robustness](../reports/figures/regime_robustness.png) | Paired block intervals, HAC regressions, prefix-mutation and raw-market/cost continuity tests | [§11 Dataset construction](../reports/research_report.md#11-dataset-construction-and-dating), [§12 Experimental design](../reports/research_report.md#12-experimental-design-and-reproducibility), [§18 Statistical significance](../reports/research_report.md#18-statistical-uncertainty-and-selection) |
| Q2: positive forecast result with uncertain economic gain | [large-P config](../configs/reproduction_large_p.json), [analysis](../scripts/analyze_financial.py) | E5/E6; exact summary filters above | [large-P comparison](../reports/figures/large_p_comparison.png), [intercept and aggregation](../reports/figures/intercept_aggregation.png) | Loss CI [.035016,.105077] and net-Sharpe-difference CI [−.162940,.230272], marginal exploratory comparisons | [§14 Original paper reproduction](../reports/research_report.md#14-original-study-methodological-reproduction), [§17 Economic interpretation](../reports/research_report.md#17-prediction-loss-and-economic-interpretation), [§20 Original research findings](../reports/research_report.md#20-original-findings-and-competing-hypotheses) |
| T1: defensible research pipeline | [source audit](source_audit.md), [features](../src/dd_equity/features.py), [financial](../src/dd_equity/financial.py), [large-P manifest](../artifacts/historical_large_p/manifest.json) | E1–E7; methodological reproduction explicitly bounded | [ridge comparison](../reports/figures/ridge_comparison.png), [financial R²](../reports/figures/financial_r2.png), [large-P comparison](../reports/figures/large_p_comparison.png) | Tests plus per-run configuration/data/source provenance; no exact-publication replication assertion | [§10 Conflicting financial research findings](../reports/research_report.md#10-why-the-financial-literature-can-disagree), [§14 Original paper reproduction](../reports/research_report.md#14-original-study-methodological-reproduction) |
| T2: original diagnostics and calibrated conclusions | [placebo runner](../scripts/run_placebo.py), [donor tests](../tests/test_placebo.py), [placebo protocol](placebo_protocol.md), [evaluation](../src/dd_equity/evaluation.py) | E3–E8, including positive pointwise contrasts and unfavorable results | [intercept and aggregation](../reports/figures/intercept_aggregation.png), [economic paths](../reports/figures/equity_drawdown.png), [regularization heatmap](../reports/figures/regularization_heatmap.png) | All null draw metrics retained; descriptive quantiles explicitly differ from CIs/p-values; paired economic intervals and HAC controls | [§18 Statistical significance](../reports/research_report.md#18-statistical-uncertainty-and-selection), [§19 Robustness and ablations](../reports/research_report.md#19-robustness-placebo-and-later-period-evidence), [§20 Original research findings](../reports/research_report.md#20-original-findings-and-competing-hypotheses), [§21 Limitations](../reports/research_report.md#21-limitations-and-incomplete-work) |

The exact numerical claim lives in the CSV row and manifest, not in a visually read coordinate. Main figures with P≤600 illustrate the corresponding medium experiment; they are not evidence for an unplotted P=12,000 point. The dedicated large-P figure and E5/E6 table provide that trace. Keep source/analysis hashes beside any exported resume evidence snapshot, because the run manifests record both a Git commit and a dirty working-tree flag.
