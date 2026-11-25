# Double Descent Equity: complete work and findings handover

**Prepared:** 18 November 2026  
**Project:** Double Descent and Benign Overfitting in Equity Return Prediction: When Does Model Complexity Create Genuine Predictive Value?  
**Purpose of this document:** explain the project from beginning to end: what was investigated, what was built, what actually ran, what the results mean, where the evidence is stored, and what remains unfinished.

This is a detailed handover for the implemented project. It does not introduce a new experiment or change the saved results. Numerical statements below are drawn from existing result files, manifests and validation records. Links point to the supporting files in this repository.

## Contents

1. [What has been achieved](#1-what-has-been-achieved)
2. [The research question and four separate concepts](#2-the-research-question-and-four-separate-concepts)
3. [The three competing explanations](#3-the-three-competing-explanations)
4. [Research papers, reference code and licensing](#4-research-papers-reference-code-and-licensing)
5. [The dataset and its limitations](#5-the-dataset-and-its-limitations)
6. [Mathematics and numerical implementation](#6-mathematics-and-numerical-implementation)
7. [How chronological forecasting works](#7-how-chronological-forecasting-works)
8. [What experiments actually ran](#8-what-experiments-actually-ran)
9. [Synthetic experiment results: A1–A7](#9-synthetic-experiment-results-a1a7)
10. [Historical paper reproduction](#10-historical-paper-reproduction)
11. [Historical benchmark comparisons](#11-historical-benchmark-comparisons)
12. [Intercept and centering findings](#12-intercept-and-centering-findings)
13. [Nominal complexity, EDF and matched-EDF experiments](#13-nominal-complexity-edf-and-matched-edf-experiments)
14. [Aggregation across random-feature draws](#14-aggregation-across-random-feature-draws)
15. [Economic evaluation and transaction costs](#15-economic-evaluation-and-transaction-costs)
16. [Uncertainty and statistical interpretation](#16-uncertainty-and-statistical-interpretation)
17. [Robustness and the later historical extension](#17-robustness-and-the-later-historical-extension)
18. [Predictor-block placebo findings](#18-predictor-block-placebo-findings)
19. [Conclusions about H1, H2 and H3](#19-conclusions-about-h1-h2-and-h3)
20. [Testing, corrections and numerical verification](#20-testing-corrections-and-numerical-verification)
21. [Computational performance and scalability](#21-computational-performance-and-scalability)
22. [Code, artifacts and deliverables](#22-code-artifacts-and-deliverables)
23. [Presentation, viva, interview and resume preparation](#23-presentation-viva-interview-and-resume-preparation)
24. [Reproduction instructions and provenance](#24-reproduction-instructions-and-provenance)
25. [What is incomplete and how to finish it](#25-what-is-incomplete-and-how-to-finish-it)
26. [What can responsibly be claimed](#26-what-can-responsibly-be-claimed)

## 1. What has been achieved

The initially empty workspace became a modular Python research repository with mathematical explanations, independently implemented estimators, automated tests, synthetic experiments, historical forecasting experiments, economic evaluation, uncertainty analysis and research deliverables.

The executed work includes:

- Minimum-norm/ridgeless regression, ridge regression, intercept handling and effective degrees of freedom.
- Fixed Gaussian random Fourier features, with explicit feature normalization and penalty conventions.
- Seven controlled synthetic experiment families, covering interpolation, shrinkage, covariance geometry, signal alignment, zero signal, nonlinear signal and nonstationarity.
- A chronological historical market-timing study using the official Goyal predictor workbook.
- Rolling windows of 12, 60 and 120 months, simple benchmarks, repeated feature draws and chronological penalty selection.
- A separate experiment reaching 12,000 random features.
- Intercept/centering interventions and experiments that hold training EDF fixed while varying feature count.
- Alternative forecast aggregation, transaction costs, subperiod/regime summaries, bandwidth and information-set sensitivity, and a 2021–2025 extension.
- A historical-prefix predictor-block placebo experiment.
- A 23-section research report, a visually checked 22-page PDF, a course presentation outline, 50 viva questions, interview notes and verified resume evidence.

The saved test record contains **31 passing tests**. An additional check independently refitted **16 historical predictions**, including validation-selected penalties, and found maximum absolute forecast discrepancy **6.0241e-13**, below the specified **1e-10** tolerance.

The most useful overall result is conditional: **additional nonlinear capacity can improve prediction when the underlying DGP contains suitable nonlinear signal; a declining post-interpolation risk curve or a large feature count alone does not establish incremental financial value.** Historical conclusions depend on the benchmark, intercept, shrinkage, aggregation, exposure rule and uncertainty calculation.

The project is substantial, but it is **not fully complete against every original acceptance criterion**. The latest full Buncic paper could not be accessed, exact historical-vintage replication was not achieved, and the full paper-scale Monte Carlo sweeps were not executed or resource-validated. These limitations are retained explicitly rather than hidden behind a completion claim.

## 2. The research question and four separate concepts

The question is whether moving beyond the interpolation threshold improves out-of-sample equity-return prediction, and whether any improvement adds economic value beyond credible simple forecasts.

The application is **monthly aggregate US market-return prediction and market timing**. It is not a stock-selection or cross-sectional long–short alpha study.

Four concepts are kept separate:

| Concept | Meaning | What would be insufficient evidence? |
|---|---|---|
| Double descent | Test risk can decrease, rise near interpolation, and decrease again as fitted dimension increases | A second descent does not show that the largest model beats a smaller model or a financial benchmark |
| Benign overfitting | An estimator fits noisy training observations yet has small excess prediction risk under suitable conditions | Interpolation plus a declining curve does not prove risk consistency or convergence to the noise floor |
| Effective complexity | The amount of response-fitting flexibility after accounting for shrinkage and design geometry | Counting 12,000 features does not establish 12,000 effective fitted degrees of freedom |
| Economic value | A forecast produces useful investment outcomes relative to relevant alternatives under declared exposure/cost rules | Positive gross Sharpe, positive R² or a favorable training fit does not by itself establish incremental alpha |

The project therefore measures training loss, test loss, prediction benchmarks, EDF, forecast behavior and strategy performance separately.

## 3. The three competing explanations

**H1: genuine approximation gains.** More random features can approximate predictive nonlinear structure that simple linear models miss. The controlled nonlinear experiment supplies a positive example of this mechanism.

**H2: interpolation recovery without incremental alpha.** A model can recover from the interpolation peak, or shrink toward a simple forecast, without adding economically meaningful information. The zero-signal simulations and strong-shrinkage historical results illustrate why this is possible.

**H3: specification and evaluation effects.** Apparent gains can depend on mean restrictions, regularization, noisy benchmarks, aggregation, volatility scaling and researcher selection. Paired intercept/centering comparisons, matched EDF, alternative aggregation and benchmark comparisons examine these mechanisms.

These explanations are not mutually exclusive. Different DGPs or historical specifications can support different parts of them. The project does not force the evidence into a single universal verdict.

## 4. Research papers, reference code and licensing

### Paper A: Kelly, Malamud and Zhou

The full Journal of Finance article and the older NBER version with its appendix were obtained and reviewed. Its core task is aggregate return forecasting using rich nonlinear transformations of a fixed predictor information set.

The review identified the original predictor set, paired sine/cosine random features, rolling windows, volatility standardization, training-window feature scaling, mean-loss penalty convention and performance aggregation. It also distinguished the original empirical variance-error R² from a historical-average-relative MSE score.

The final publisher supplement was not fully accessible. An apparent code mirror was inspected, with its provenance limitations documented. Inspection was used to understand conventions; external implementation code was not copied into the project.

### Paper B: Guo, Huang, Li and Yu

The full arXiv v1 text and appendices were read. Its official repository was inspected at a pinned commit. The review focused on the intercept, the historical-average benchmark, ridgeless versus ridge behavior, EDF and the zero-slope null.

The audit also recorded issues that must not be silently repeated: rank qualifications for EDF, an apparent nonzero-signal risk-formula inconsistency, the limits of compact-penalty CV asymptotics, code/manuscript differences in costs, and a missing function called by the public bootstrap driver.

### Paper C: Buncic

The supplied Aalto full-paper URL returned **404**, and the current SSRN full text returned **403** during the source audit. Author-linked October 2025 slides and indexed earlier extracts were available. They supported a partial review of intercept restrictions and performance aggregation.

The latest full-paper review is therefore **incomplete**. The project does not claim to have read or exactly reproduced inaccessible revised material.

### Third-party reproduction repository

The requested third-party repository was inspected for code conventions, provenance and its MIT license. It was not assumed to be official author code, and its reported findings were not adopted as independent evidence. The implementation here was written independently.

The source audit distinguishes software licensing from dataset and paper rights. Raw data and external source downloads are kept locally and excluded from Git where redistribution permission was not established.

Evidence: [literature review](docs/literature_review.md), [paper comparison](docs/paper_comparison.md), [Paper B notes](docs/paper_b_notes.md), [source audit](docs/source_audit.md).

## 5. The dataset and its limitations

### What was acquired

The official Goyal updated original equity-premium predictor workbook through 2025 was downloaded and inspected. The monthly sheet contains **1,860 rows and 18 columns**, spanning **January 1871–December 2025**. Early coverage does not imply that all predictors are available over that entire period.

The audited file is `data/raw/PredictorData2025.xlsx`, with SHA-256:

```text
8d210b779442a5a9206702060aac67c1de4283186c0f167ebdb4488d149be872
```

The main historical study truncates outcomes at December 2020. After the declared preprocessing burn-in, its aligned dataset contains **1,092 monthly target rows, January 1930–December 2020**. Rolling estimation begins later, depending on the training window.

The extension includes data through December 2025 and evaluates only January 2021–December 2025.

### The target and 15 inputs

The raw target is the monthly CRSP value-weighted market return including dividends, less the workbook's monthly risk-free return. The Treasury-bill predictor yield is not substituted for the monthly risk-free return.

| Input | Construction or interpretation |
|---|---|
| `dfy` | BAA minus AAA corporate yield |
| `infl` | Inflation, with an explicitly configured additional reporting lag |
| `svar` | Stock-market variance measure |
| `de` | Log dividends minus log earnings |
| `lty` | Long-term government yield |
| `tms` | Long-term yield minus Treasury-bill yield |
| `tbl` | Treasury-bill yield |
| `dfr` | Corporate bond return minus long-term government bond return |
| `dp` | Log dividends minus log current index level |
| `dy` | Log dividends minus log previous index level |
| `ltr` | Long-term government bond return |
| `ep` | Log earnings minus log index level |
| `bm` | Book-to-market |
| `ntis` | Net equity expansion |
| `lag_return` | The last observed excess market return |

### Preprocessing and availability

Low-dimensional predictors are divided by expanding historical sample standard deviations, requiring at least 36 observations. The original-style specification does not globally demean them.

Each target return is divided by the square root of the previous 12 raw excess returns' mean squared value. The current realized target is excluded from this volatility denominator. This is an uncentered RMS scale, not a centered short-window standard deviation.

The generic predictor-to-target shift ensures that a feature observation precedes its target return. The main reproduction uses no additional inflation reporting lag beyond this generic alignment. A separate stricter-lag variant and the 2021–2025 extension add another month for inflation.

The workbook is revised historical data. Chronological code does **not** turn it into a true real-time vintage. Publication delays and revisions can still matter for earnings, dividends and other series. The official source also changes some yield/bond-return data providers from 2022, which qualifies interpretation of the later extension.

Comparisons with Paper B's archived data found historical differences, including book-to-market, net issuance, variance and some target returns. Truncating a current workbook at 2020 therefore does not exactly recover that older dataset.

Evidence: [dataset manifest](data/metadata/goyal_2025_manifest.json), [vintage comparison](data/metadata/b_vintage_comparison.json), [data implementation](src/dd_equity/data.py).

## 6. Mathematics and numerical implementation

### Bias and variance

The documentation derives expected squared prediction error as squared bias plus estimator variance plus irreducible noise, with the conditioning and averaging explicitly stated. Double descent does not contradict this identity; it contradicts an overly simple assumption that variance must increase monotonically with nominal dimension.

### Minimum-norm interpolation

For a full-row-rank design with more features than observations, infinitely many coefficient vectors can fit the responses. The minimum-norm solution is

$$
\hat\beta=X^\dagger y=X^\top(XX^\top)^{-1}y.
$$

The derivation uses the orthogonality of row space and null space. Adding a nonzero null-space component preserves fitted training values but increases coefficient norm. At arbitrary rank, the pseudoinverse remains the minimum-norm least-squares solution, but exact interpolation requires the response to lie in the design's column space.

### Ridge and the penalty convention

The implemented objective is

$$
\frac{1}{N}\|y-a\mathbf{1}-X\beta\|^2+\lambda\|\beta\|^2.
$$

The matrix penalty is therefore **N times lambda**. This matters when comparing results across papers, libraries and sample sizes. The intercept, when present, is unpenalized.

The code supports a thin-SVD penalty path, minimum-norm solutions at zero penalty, and explicit primal and dual Cholesky formulations at positive penalties. It does not explicitly form an inverse to fit the models. Wide problems avoid allocating a feature-by-feature matrix.

### Effective degrees of freedom

For singular values of the relevant design, the ridge slope EDF is

$$
\sum_j\frac{s_j^2}{s_j^2+N\lambda}.
$$

An unpenalized intercept adds one degree of freedom. In a centered ridgeless problem, total EDF is rank plus one and cannot exceed N. The documentation corrects the misleading unrestricted claim that it must always become P+1.

EDF is a useful conditional smoother diagnostic. It does not fully account for hyperparameter search, leverage geometry, feature selection or every aspect of generalization.

### Random Fourier features

Fixed Gaussian projections are passed through sine and cosine functions. The output coefficients are then fitted by linear regression. Feature count is the actual number of fitted sine/cosine columns.

The synthetic kernel-style map can use unit-diagonal normalization. The historical map follows the original-style unnormalized pairs followed by training-window column standardization. These conventions are recorded because feature scaling changes the effective ridge penalty.

This is related to a two-layer network with fixed hidden weights. It is not an arbitrary neural network trained end to end.

The theoretical documentation also covers covariance spectra, signal alignment, effective ranks, implicit regularization, finite Gaussian risk identities and temporal dependence. Assumptions are retained rather than presented as universally valid descriptions of financial time series.

Evidence: [theoretical foundations](docs/theoretical_foundations.md), [numerical estimators](src/dd_equity/numerics.py), [feature maps](src/dd_equity/features.py).

## 7. How chronological forecasting works

Each historical row names a target month and stores the preceding feature date. At a forecast origin, the model trains only on already realized responses and their aligned earlier predictors. Its test feature vector is used to predict the subsequent outcome.

For each rolling window:

1. Select the preceding N training pairs.
2. Recompute RFF column scales from those training observations only.
3. Fit each declared penalty/intercept specification.
4. Predict the next target without using its realized return.
5. Save the forecast, training dates, penalty, EDF and other diagnostics.
6. Convert the forecast into the declared strategy exposure using volatility already known at the origin.

For chronological penalty selection, the last part of the current training window is held out internally. The code fits on the earlier subsection, evaluates penalties on that validation tail, selects a penalty, and refits on the entire outer training window. Inner preprocessing is recomputed from the inner training subsection.

This is a last-third-style chronological validation tail, with small-window safeguards. It differs from Paper B's one-observation validation implementation. The model is not selected by maximizing Sharpe on the entire final evaluation history.

Rolling, expanding and fixed training-window modes are implemented. The fixed-window robustness experiment deliberately retains the original training segment to stress stale estimation.

The historical analysis is retrospective. The named 2001–2020 segment and 2021–2025 extension are chronological evaluation segments, not prospective blind live tests.

Evidence: [forecasting implementation](src/dd_equity/financial.py), [reproduction protocol](docs/reproduction_protocol.md), [implementation audit](docs/implementation_audit.md).

## 8. What experiments actually ran

| Experiment | Executed settings or output | Why it was run |
|---|---|---|
| Small synthetic run | Smoke configuration, including a corrected metadata rerun | Check the experimental pipeline and preserve the initial issue |
| Medium synthetic A1–A7 | 16,912 seed-level result rows; 65,536 individual temporal forecasts | Establish mechanisms under known truth |
| Main historical sweep | 1,100,988 forecast rows, including baselines and repeated algorithm configurations | Reproduce the core methodology and compare specifications |
| Large-P historical study | 70,200 forecast rows; N12 and P12/1,200/12,000 | Reach extreme nominal complexity and compare a published point |
| Centering study | 77,760 forecast rows | Separate mean handling from other changes |
| Matched-EDF study | 103,680 forecast rows | Vary feature count while controlling training EDF |
| Predictor-block placebo | 123,984 per-seed forecasts; 20 donor histories; 492 target months | Examine whether similar behavior occurs after breaking actual alignment |
| Historical robustness | Inflation delay, bandwidth1/4, lag-return removal, expanding/fixed windows | Test sensitivity to information and protocol choices |
| 2021–2025 extension | 21,060 forecast rows; 60 target months per evaluated model | Examine a separate later period with stricter inflation timing |
| Numerical benchmark/profile | Four design shapes, both intercept settings, five timing repeats | Verify solver agreement and measure actual computational costs |

Forecast-row counts are **not independent financial sample sizes**. The same target month appears across many models, penalties and random-feature seeds. It would be incorrect to treat the million-row main output as a million independent observations.

The main historical configuration uses:

- N in **12, 60, 120** months.
- P in **2, 12, 24, 60, 120, 240, 600**.
- Lambda in **0, .001, .1, 1, 10, 1,000, 1e9**, plus chronological selection over that grid.
- Seeds **11, 29, 47** and bandwidth multiplier **2**.
- Both no-intercept and unpenalized-intercept specifications.

The full candidate configurations were supplied but were not executed. Their existence is not counted as experimental evidence.

## 9. Synthetic experiment results: A1–A7

### A1 — Full double descent in a fixed nested DGP

The ambient Gaussian design has 256 dimensions. The first 16 coordinates carry signal, normalized to predictive variance one. Fitted dimensions use prefixes of this same information set, so the initial descent reflects recovering omitted signal rather than changing the truth at every P.

For N64, noise variance .25 and ridgeless fitting:

| P | Mean test MSE | Median test MSE |
|---:|---:|---:|
| 4 | .662102 | .655017 |
| 16 | .330151 | .329092 |
| 32 | .483905 | .460958 |
| 63 | 9.541966 | 7.544000 |
| 64 | 3035.055898 | 15.031020 |
| 65 | 22.232251 | 7.860846 |
| 128 | 1.038184 | 1.058491 |
| 256 | 1.100449 | 1.107608 |

This establishes the descent–peak–descent pattern in the implemented experiment. It also establishes that the largest model is not automatically best: P16 is much better than the large ridgeless models here.

The enormous mean at P64 is especially important. Under the stated finite Gaussian model with nonzero noise, expected risk is infinite at P=N−1, N and N+1. A finite Monte Carlo average at those points does not estimate a finite population mean. The project retains medians, quartiles and explicit divergence flags rather than interpreting the realized mean as a stable estimate.

![Executed double descent](reports/figures/double_descent.png)

### A2 — Ridge reduces the interpolation peak

Using the same N=P=64 data and noise variance .25:

| Lambda | Mean test MSE | Median test MSE | Mean EDF |
|---:|---:|---:|---:|
| 0 | 3035.055898 | 15.031020 | 64.000000 |
| .001 | 3.749218 | 3.405318 | 61.904218 |
| .01 | 1.487980 | 1.548003 | 57.786327 |
| .1 | .735803 | .732288 | 46.687742 |
| 1 | .757774 | .750001 | 24.535553 |

Regularization suppresses amplification through small singular directions. Stronger regularization is not always better: the loss increases from lambda .1 to 1 in this cell. A displayed grid minimum is not a test-set-selected deployment rule.

### A3 — Covariance geometry changes the answer

Matched correctly specified DGPs were generated with flat, slowly decaying and rapidly decaying spectra. These matched DGPs vary with P and are distinct from the fixed nested A1 experiment.

At N64/P128, with signal in high-variance directions:

| Spectrum | Ridgeless mean MSE | Ridge mean MSE, lambda .1 |
|---|---:|---:|
| Flat | 1.017489 | .957772 |
| Slow decay | .556850 | .416541 |
| Rapid decay | 2.883667 | .316909 |

Rapid decay helps regularized head-signal estimation in this setting but makes ridgeless noise fitting worse. A correlated-feature variant applies an orthogonal rotation and gives the same predictions to numerical precision. This checks rotation invariance; it is not an independent additional statistical sample.

### A4 — Signal alignment matters

The signal was moved from the leading eigendirections into low-variance eigendirections while holding predictive signal variance fixed.

At N64/P128:

| Spectrum/alignment | Ridgeless mean MSE | Ridge mean MSE, lambda .1 |
|---|---:|---:|
| Slow/high | .556850 | .416541 |
| Slow/low | 1.385085 | 1.167910 |
| Rapid/high | 2.883667 | .316909 |
| Rapid/low | 13.858818 | 1.463058 |

Low-variance signal is harder to recover here. Holding its predictive variance fixed requires larger coefficient norm, which is recorded. Neither an eigenvalue-decay plot nor a statement that a design is anisotropic is enough to establish favorable generalization.

### A5 — Zero-signal shrinkage can look successful

Responses were generated independently of predictors, so the true conditional mean is zero.

At N64/P256, no-intercept ridgeless mean test MSE is 1.309833. With lambda1000 it falls to .988833, very close to the realized oracle zero-forecast loss .988856. Its clean excess risk remains positive, about .000004.

This is not signal discovery. It is shrinkage toward the correct zero forecast. The tiny noisy-test-bank difference below the oracle's realized loss does not violate oracle optimality in expectation.

With an intercept, strong shrinkage approaches the estimated training mean. That forecast retains mean-estimation noise; its observed MSE is about 1.002237 in the same cell.

### A6 — A positive nonlinear-capacity result

Five Gaussian inputs generate a fixed nonlinear conditional mean containing a sine term, a quadratic term and an interaction. Noise variance is .25 and N64. All compared models include an unpenalized intercept.

At the same prespecified lambda .01:

| Model | Mean test MSE |
|---|---:|
| Linear ridge | 1.743147 |
| RFF P32 | 1.743337 |
| RFF P64 | 1.555340 |
| RFF P128 | 1.383860 |
| RFF P256 | 1.292180 |

The P256 RFF-minus-linear difference is **−.450966**, with a paired training-draw 95% interval **[−.505110, −.396823]**, conditional on the shared independent test bank. This is a controlled positive result: a richer representation helps when nonlinear signal exists.

The qualification matters. The fixed test bank has 2,048 observations and 20 training draws are used; this interval does not integrate uncertainty over a newly sampled test bank. The result is not financial-market evidence. Different penalty values produce different gains, and ridgeless RFF remains unstable near interpolation.

### A7 — Nonstationarity damages otherwise favorable learning

Eight generated histories contain 192 observation pairs each. Rolling windows of 64 forecast the subsequent 128 targets. Alternatives include a coefficient sign break, gradual signal rotation and a volatility shift.

For P16/lambda .1:

| Regime | Mean chronological OOS MSE | Monte Carlo SE across histories |
|---|---:|---:|
| Stationary | .335873 | .012385 |
| Coefficient break | 1.133600 | .039111 |
| Gradual rotation | .602294 | .019894 |
| Volatility shift | 2.131490 | .120346 |

The volatility experiment also changes irreducible noise. Its full loss increase must not be attributed entirely to estimator failure. The saved clean risk and oracle losses allow that distinction.

### Bias–variance identity check

Predictions on a common clean test bank were decomposed into squared bias and variance across training/algorithm draws. Using variance divisor S gives an exact finite-ensemble identity. The maximum numerical residual is **2.273737e-13**.

This validates the decomposition in the implementation. It does not prove an asymptotic theorem or establish a financial generalization bound.

Evidence for all seven families: [synthetic findings](docs/synthetic_results.md), [raw results](artifacts/synthetic_medium/raw.csv), [aggregated results](artifacts/synthetic_medium/summary.csv), [bias/variance decomposition](artifacts/synthetic_medium/bias_variance.csv), [paired nonlinear comparison](reports/tables/nonlinear_paired.csv).

## 10. Historical paper reproduction

The most direct published comparison is Paper A's Journal of Finance Table I, Panel A, page495: N12, P12,000, lambda1000, no intercept, with an ensemble of 1,000 feature draws in the paper.

The independently executed counterpart uses three draws and 1,080 monthly targets from January1931–December2020.

| Metric | Published rounded value | Independent three-draw result | Difference from printed value |
|---|---:|---:|---:|
| Variance-error R² | .6000% | .6129% | +.0129 percentage points |
| Paper-scale gross ensemble Sharpe | .470000 | .471082 | +.001082 |

This is a close point comparison and useful evidence that the methodology was implemented meaningfully. It is **not exact replication**: the published values are rounded, original unrounded differences are unknown, data vintages differ, random generators differ and draw counts are much smaller here.

The same independently fitted model has **5.2613% HA-relative SSE R²**. That is not a contradiction with its .6129% variance score: the denominators and treatment of bias are different.

At10bps under the practical exposure rule, the net-Sharpe advantage over HA is approximately **.0341**, with paired interval **[−.1629, .2303]**. Thus the positive forecast-loss comparison against a noisy short-window historical mean does not by itself establish an economic advantage.

Evidence: [published comparison table](reports/tables/published_comparison.csv), [large-P output](artifacts/historical_large_p/summary.csv), [reproduction results](docs/reproduction_results.md).

## 11. Historical benchmark comparisons

The benchmarks include the same-window historical average, an expanding historical average, original-input linear models, regularized linear models, and declared market/momentum rules. An intercept-only fit estimates the training mean, so it has the same forecast as the corresponding HA benchmark.

### Validation-selected P600 RFF models

The following rows use an unpenalized intercept and the practical10bps rule. R² is relative to the same-window HA forecast.

| N | OOS period | Months | HA-relative R² | RFF net Sharpe | HA net Sharpe | Sharpe difference 95% interval |
|---:|---|---:|---:|---:|---:|---|
| 12 | 1931–2020 | 1,080 | −.4245% | .449463 | .407014 | [−.003291, .108745] |
| 60 | 1935–2020 | 1,032 | .2744% | .408592 | .426113 | [−.117377, .070369] |
| 120 | 1940–2020 | 972 | .1039% | .547693 | .579636 | [−.133090, .055877] |

The intervals include zero. These selected illustrations do not establish a robust positive economic increment. They also do not prove that every tested model has no useful signal.

For N120/P600, loss improvement is .001231, with a paired interval [−.014255, .014731]. A small positive point estimate is not the same as a well-resolved forecasting advantage.

### Favorable configurations are preserved

It would be misleading to show only the P600 result and conclude that all complexity is useless.

For example, over1940–2020, the P24 validation-selected intercept model has HA-relative R² **.5060%** and practical net Sharpe **.636486**, versus HA **.579636**. Its Sharpe-difference interval **[−.019682, .139446]** includes zero. Its benchmark-adjusted net-alpha HAC t-statistic is approximately **2.16** in the specified regression.

The validation-selected original-input linear model at N120 has practical net Sharpe **.667086**, versus HA **.579636**. Its paired Sharpe-difference interval **[−.032306, .211656]** also includes zero, while the specified net-alpha regression has a favorable pointwise HAC t-statistic.

Those statistics refer to different estimands and methods. A favorable alpha regression and a Sharpe-difference interval spanning zero are not logically inconsistent. Neither establishes a family-wide discovery after a large research search. All such configurations remain in the saved output.

### Common-date comparisons and expanding HA

Window-specific full samples start in different years. To reduce this confound, a separate table compares all three windows over the common **1940–2020** period of **972 months**.

The expanding-mean benchmark is also important. In that common period, P600/N12 RFF R² is approximately **−6.153% relative to expanding HA**, versus **−.561% relative to rolling12 HA**. The benchmark choice materially changes the numerical interpretation.

The expanding HA is not universally best either. For example, rolling120 HA is competitive on these dates. The point is to compare credible alternatives on matching observations rather than assume a single short-window mean is a definitive baseline.

Evidence: [main summaries](artifacts/historical_medium/summary.csv), [key result table](reports/tables/key_historical_results.csv), [common-date table](reports/tables/common_period.csv).

## 12. Intercept and centering findings

Six mean treatments were evaluated on identical feature draws and dates:

1. No intercept.
2. An unpenalized intercept.
3. Center both training features and responses, fit slopes, and restore the mean correctly.
4. Center features only.
5. Center responses without restoring the mean.
6. Add a constant that is penalized with the other coefficients.

The response-only/no-restoration specification is an intentionally incomplete mean-treatment diagnostic, not a recommended forecasting procedure.

The maximum forecast discrepancy between the unpenalized-intercept model and correctly centered/restored fitting is **8.3267e-16**. This confirms the expected algebraic equivalence numerically.

For N12/P240/lambda1000 over1931–2020:

| Treatment | HA-relative R² | Total mean EDF | Paper-scale ensemble Sharpe |
|---|---:|---:|---:|
| No intercept | 3.8494% | .268606 | .319634 |
| Unpenalized intercept | .0501% | 1.215222 | .431405 |
| Correct centering and restoration | .0501% | 1.215222 | .431405 |
| Features-only centering | 3.5389% | .215222 | .165140 |
| Penalized constant | 3.8566% | .269505 | .324351 |

Mean treatment changes forecast bias and exposure, so its effect on MSE can differ from its effect on Sharpe. The result does not support a rule that adding an intercept must improve every metric in every finite sample.

A penalized constant is not the same estimator as an unpenalized intercept. Strongly shrinking slopes with an unpenalized intercept approaches the training mean; shrinking every coefficient can instead approach zero.

Evidence: [centering output](artifacts/centering/summary.csv), [equivalence check](artifacts/centering/equivalence.json), [centering figure](reports/figures/centering_choices.png).

## 13. Nominal complexity, EDF and matched-EDF experiments

### Strong-shrinkage convergence

For the historical N12/P12,000 model with an unpenalized intercept and lambda1e9, mean total EDF is approximately **1.000011**. HA-relative R² is about **1.60e-8 in raw R² units**, and its practical net Sharpe differs from HA only at a tiny numerical scale.

This is an observed version of the strong-shrinkage limit. It is not evidence of 12,000 effectively fitted response directions. It is also not a formal statistical equivalence test.

### Holding EDF fixed

The matched-EDF experiment chooses the penalty from the current training design's singular values alone. It targets total EDF values1.5,3,6 and9 while varying P12,60,240 and600. It does not use test outcomes to choose those penalties.

Across **103,680 forecasts**, the maximum absolute difference from the requested EDF target was **7.2831e-13**.

At target EDF3:

| P | No-intercept HA-relative R² | Intercept HA-relative R² | Intercept paper-scale Sharpe |
|---:|---:|---:|---:|
| 12 | 3.8075% | −.4714% | .440786 |
| 60 | 4.6981% | −.0070% | .440386 |
| 240 | 5.1240% | .3229% | .447759 |
| 600 | 4.9115% | .2695% | .443693 |

Some improvements remain after matching EDF, but they are not monotone through the largest P. Equal EDF does not equate approximation bias, feature geometry or all aspects of statistical capacity.

The project therefore establishes two separate facts: shrinkage can dramatically reduce effective complexity, and EDF alone is not a complete explanation of every difference between representations.

Evidence: [EDF-controlled output](artifacts/edf_matched/summary.csv), [matched-EDF figure](reports/figures/edf_matched.png), [effective-complexity figure](reports/figures/effective_complexity.png).

## 14. Aggregation across random-feature draws

Two quantities were explicitly separated:

- Compute a strategy and its Sharpe for each feature draw, then average the Sharpe ratios.
- Average forecasts across feature draws, construct the ensemble strategy, then calculate its Sharpe.

They are generally different because Sharpe is a ratio and ensemble covariance matters.

For N120/P600, intercept and chronological penalty selection, full-period mean individual-draw paper-scale Sharpe is **.484807**. The ensemble paper-scale Sharpe is **.564777**.

This is a real aggregation effect, but it is not additional market history. Three algorithm draws still share one realized sequence of returns. It would be incorrect to count the draws as three independent economic samples.

Evidence: [individual-draw metrics](artifacts/historical_medium/seed_metrics.csv), [ensemble summaries](artifacts/historical_medium/summary.csv), [aggregation figure](reports/figures/intercept_aggregation.png).

## 15. Economic evaluation and transaction costs

### Two distinct performance conventions

The paper-style diagnostic multiplies a standardized-return forecast by the standardized realized return. Its Sharpe is reported as a gross standardized strategy statistic.

The separate practical sensitivity rule converts the standardized forecast into a raw-market exposure:

$$
w_t=\operatorname{clip}\left(\frac{\hat f_t}{3\hat\sigma_t},-1,2\right).
$$

The volatility scale is known before the target return. Gross excess return is the chosen exposure times the subsequent raw excess market return. Costs are basis points times the absolute change in target exposure. Entry begins from cash and is charged.

The market benchmark holds one unit in the raw asset for practical comparisons. It is not silently substituted by a volatility-managed market position.

### Measured cost sensitivity

For the N120/P600 validation-selected intercept model over1940–2020:

| Cost per unit turnover | RFF net Sharpe | HA net Sharpe |
|---:|---:|---:|
| 0bps | .572444 | .583611 |
| 10bps | .547693 | .579636 |
| 25bps | .510502 | .573671 |

RFF mean monthly target-weight turnover is about **.414337**, versus **.064600** for HA. At10bps, annualized mean cost drag is about **.4972 percentage points** for RFF versus **.0775 percentage points** for HA.

The more active model is therefore more exposed to the assumed trading cost. Gross and net results are not interchangeable.

### What the backtest omits

The cost rule is a transparent target-weight turnover approximation. It omits market impact, asset-price drift between rebalances, borrow costs, financing/margin mechanics and capacity constraints. Compounded excess-only wealth/drawdown diagnostics omit cash carry and are not the total wealth path of a funded account.

Positive Sharpe can also come from persistent market exposure or mean-return estimation. It must not automatically be described as incremental predictive alpha.

Evidence: [economic implementation](src/dd_equity/evaluation.py), [strategy analysis](scripts/analyze_financial.py), [benchmark figure](reports/figures/financial_benchmarks.png), [wealth/drawdown diagnostics](reports/figures/equity_drawdown.png).

## 16. Uncertainty and statistical interpretation

Three different uncertainties were kept distinct:

| Uncertainty | How it was examined | Principal qualification |
|---|---|---|
| Synthetic training/algorithm randomness | Repeated training datasets, seed-level dispersion, MCSE and a paired nonlinear comparison | Conditional on a common finite test bank; some near-threshold moments do not exist |
| Historical sampling uncertainty | Paired moving-block resampling over time; main block12 and499 resamples; sensitivity at6/12/24 | Relies on dependence/stability approximations and does not fully refit every model within each resample |
| Placebo donor variability | Twenty historical-prefix donor histories | Descriptive distribution, not an exact randomization test |

HAC regressions also assess alpha relative to the declared market and managed-benchmark controls. Market-only, market-plus-HA and additional momentum-control variants are distinguished in the output. HAC lag4 is used in the declared analysis.

Intervals and tests are **marginal and exploratory**. They do not provide simultaneous error control over every P, penalty, window, seed treatment and robustness choice tried. Favorable individual results are retained, but they are not automatically discoveries after that search.

An interval including zero does not prove the effects are exactly zero. An interval excluding zero for one configuration does not prove universal model superiority. Alpha, mean loss improvement and Sharpe difference are different estimands, so their inferences need not agree.

For noncontiguous volatility-regime subsets, reported performance is descriptive; they are not treated as an ordinary contiguous time history for block-bootstrap inference.

## 17. Robustness and the later historical extension

### Bandwidth, inflation delay and the input information set

For N12/P600, intercept, chronological selection and1931–2020:

| Variant | HA-relative R² | Practical net Sharpe at10bps | Sharpe minus HA |
|---|---:|---:|---:|
| Main bandwidth2 | −.4245% | .449463 | .042449 |
| Bandwidth1 | −7.1725% | .324110 | −.082904 |
| Bandwidth4 | −.2892% | .403183 | −.003831 |
| Additional inflation lag | −1.0332% | .410821 | .003807 |
| Remove lagged return | −2.1078% | .392012 | −.015002 |

These comparisons show sensitivity to representation and information timing. Removing lagged return changes the information set as well as input dimension; the result is not a clean causal identification of momentum exposure.

### Expanding versus stale fixed estimation

Over1980–2020, a P24 intercept/CV expanding-window experiment gives R² about **−.0282%** and net Sharpe **.532123**. A fixed-window experiment gives R² **−2.5532%** and net Sharpe **−.202267**.

The fixed estimator retains the initial120 observations from1930–1939. This deliberately stresses stale estimation. The modes also have different training sizes and HA benchmarks, so this is not a pure feature-count comparison.

### Subperiods and volatility regimes

Outputs report pre1975, post1975, a named2001–2020 segment, and high/low volatility descriptions. Volatility is compared with a prior expanding median for classification. Overlapping historical subsets are not independent new replications.

### The 2021–2025 extension

This evaluates60 monthly outcomes, uses an additional inflation reporting lag and reports results separately from the original-period reproduction.

For P600, intercept and chronological selection:

| N | HA-relative R² | RFF net Sharpe at10bps | HA net Sharpe |
|---:|---:|---:|---:|
| 12 | −.8946% | .546597 | .607874 |
| 60 | −2.6719% | .377151 | .641787 |
| 120 | −3.6394% | .578619 | .714326 |

The tested P600 models do not beat matched HA forecast loss in these point estimates. The short sample, overlapping dependence, source changes from2022 and retrospective nature prevent a broad conclusion about every future market or model.

Evidence: [robustness table](reports/tables/robustness_results.csv), [later-period output](artifacts/holdout2021/summary.csv), [regime figure](reports/figures/regime_robustness.png), [later-period figure](reports/figures/holdout_comparison.png).

## 18. Predictor-block placebo findings

The placebo holds current response-training windows fixed and replaces aligned predictors with earlier contiguous historical blocks. The donor block and its next test feature are constrained to end before the current response-training interval begins.

It uses N12/P240, three feature draws,20 donor histories and492 target months from1980–2020. This preserves local ordering within each donor block while breaking the actual predictor/return alignment. It is an algorithmic diagnostic, not an investable live rule.

| Intercept | Penalty rule | Aligned R² | Donor R²5–95% range | Aligned gross Sharpe | Donor Sharpe5–95% range |
|---|---|---:|---|---:|---|
| No | Fixed1000 | 3.6603% | [3.3658%,3.6765%] | .4098 | [−.0049,.3169] |
| No | Chronological selection | 2.8012% | [−.4515%,3.6988%] | .1540 | [−.0714,.3159] |
| Yes | Fixed1000 | .0356% | [−.0881%,.0595%] | .3985 | [.3925,.4010] |
| Yes | Chronological selection | −.7391% | [−6.5735%,−.5947%] | .4065 | [.2874,.4503] |

All four aligned R² values lie inside their respective descriptive donor ranges. Similar forecast-score behavior can therefore occur without actual temporal alignment in this diagnostic. Beating the noisy rolling12 mean does not alone identify predictive nonlinear structure.

The no-intercept fixed-penalty gross Sharpe exceeds the donor95th percentile. That favorable contrast is preserved rather than suppressed. However,20 donors provide a coarse range, donor regimes differ, and cross-origin dependence/exchangeability are not established. No formal randomization p-value or alpha rejection is claimed.

The fixed-penalty intercept forecast correlates about **.999908** with HA and has mean total EDF about **1.2153**, matching the strong-shrinkage mechanism.

Evidence: [placebo protocol and results](docs/placebo_protocol.md), [all draw metrics](artifacts/placebo/draw_metrics.csv), [donor quantiles](artifacts/placebo/null_quantiles.csv), [placebo figure](reports/figures/placebo_comparison.png).

## 19. Conclusions about H1, H2 and H3

### H1: conditional positive evidence

The nonlinear DGP supplies a clear example in which more suitable nonlinear features improve prediction relative to linear ridge. Some historical specifications also have favorable point estimates or pointwise inference. The project does not dismiss those results.

What is not established is that increasing P generally uncovers stable incremental equity-return signal, or that the largest tested financial model is a validated best model.

### H2: recovery and shrinkage can occur without signal discovery

The zero-signal simulation improves dramatically under shrinkage even though the predictors contain no information. The historical12,000-feature strong-ridge intercept model behaves almost like HA. These results show why post-interpolation improvement and stable large-model behavior can coexist with limited incremental information.

Finite experiments do not establish asymptotic risk-consistent benign overfitting for financial data. That stronger conclusion needs assumptions and limiting arguments not supplied by a finite Sharpe curve.

### H3: specification and evaluation are consequential

Changing intercept treatment, restoring means differently, averaging forecasts rather than metrics, changing a noisy baseline, or imposing practical costs changes the interpretation. These are measured mechanisms in this implementation, not merely hypothetical concerns.

They do not prove that every favorable historical result is an artifact. The defensible conclusion is that the mechanism and benchmark must be identified before attributing an improvement to complexity itself.

## 20. Testing, corrections and numerical verification

### Automated tests

The final saved run reports **31 passed in3.49seconds**. It covers:

- Pseudoinverse correctness and the minimum-norm property.
- Ridge first-order conditions and N-times-lambda scaling.
- Primal/dual/SVD agreement, intercept behavior, EDF trace/rank and rank deficiency.
- Fixed-feature reproducibility and normalization.
- Predictor/target timing, trailing-volatility timing and future-mutation invariance.
- Training-window boundaries and chronological inner selection.
- Strategy units, exposure, turnover, costs and aggregation.
- Synthetic known-DGP mechanisms and decomposition checks.
- Placebo donor chronology, retained null categories and real-counterpart agreement.
- Training-design EDF matching.
- Suppression of meaningless roundoff alpha significance for exactly spanned returns.

An earlier16-test audit log is retained; it is not the final test count.

### Independent historical refits

Sixteen selected saved forecasts were refitted, covering fixed-penalty and validation-selected models, both intercept choices, different windows and dates. Maximum absolute discrepancy was6.0241e-13, below1e-10 tolerance.

### Corrections that were made and preserved

1. An early data-loading smoke failure exposed a pandas date-Series alignment issue. The feature-date assignment was corrected before the main historical study.
2. The initial small synthetic run incorrectly attached a ridgeless divergence diagnostic to some positive-ridge rows. The original is retained in a known-issue directory. Corrected rerun losses were unchanged; the medium run already used the corrected logic.
3. The practical market benchmark was made explicit as one raw-market unit, separate from the standardized market diagnostic.
4. Turnover is calculated on the full chronological path before selecting subperiod or regime rows, avoiding artificial re-entry trades or jumps between nonadjacent observations.
5. Exactly spanned benchmark regressions can produce tiny numerical residuals and meaningless large t-statistics. The analysis now reports zero unexplained alpha and no t-statistic for this degenerate case. The historical analyses were regenerated; an earlier smoke analysis is marked as superseded for inference.
6. Expanding-window summaries now distinguish nominal P/window from actual time-varying P/N and use actual training sizes for EDF/N.
7. Plot/render checks corrected a missing noise-curve label match, improved visibility around extreme financial losses and checked consistent mathematical typography in the PDF.

The integrity audit verifies input, analysis-script and evaluation-code hashes for nine current historical analyses. These checks support reproducibility; they do not prove data availability assumptions or stationarity.

Evidence: [final tests](artifacts/final_tests.txt), [refit checks](artifacts/reproduction_checks.json), [analysis integrity](artifacts/final_integrity_checks.json), [known early smoke issue](artifacts/historical_small/KNOWN_ISSUE.md).

## 21. Computational performance and scalability

The numerical study ran on ARM macOS with10 logical CPUs. Numerical experiments used Python3.9.6, NumPy2.0.2 and SciPy1.13.1, with one-thread settings for the measured workload. The PDF export used a separate available Python3.12 environment with ReportLab4.4.9.

The main historical run took approximately **206seconds for its fitting loop** and **230.7seconds including the recorded export/manifest work**. This does not include every subsequent statistical-analysis or report-generation step. The large-P run's recorded elapsed time is about37.4seconds.

The deterministic solver benchmark used four shapes, including N12/P12,000, both intercept settings and five measured repetitions. Maximum absolute prediction difference between explicit and SVD APIs was **2.609e-15**. Median complete-SVD-path times ranged from about **.108ms to6.951ms** across the measured shapes/specifications.

Those API timings are not a bare SVD-versus-bare-Cholesky speed contest. Explicit fits also calculate SVD diagnostics; a path reuses one decomposition across penalties. The documented profile separates these details.

The N12/P12,000 input contains144,000float64 values, about1.15MB. A dense12,000-by-12,000 float64 matrix alone would require about1.15GB. The implemented thin-SVD/dual approaches avoid that large feature-space allocation. These are matrix-size calculations, not measured peak resident memory.

**Full-scale limitation:** the current historical runner and analysis retain forecast tables in memory. The unexecuted1,000-draw full candidate grid may exceed ordinary laptop RAM/disk capacity. Chunked draw persistence and streaming/grouped analysis need implementation/validation before that scale is treated as a reliable production workflow. Small/medium execution does not validate full-scale resource use.

Evidence: [benchmark data](artifacts/benchmark.json), [computational profile](docs/computational_profile.md).

## 22. Code, artifacts and deliverables

### Main implementation

| File | Responsibility |
|---|---|
| [numerics.py](src/dd_equity/numerics.py) | Ridge paths, minimum norm, primal/dual fits, rank/condition and EDF |
| [features.py](src/dd_equity/features.py) | Fixed paired RFF maps and training-only scaling |
| [data.py](src/dd_equity/data.py) | Workbook schema, predictor construction, target scaling and chronological indices |
| [financial.py](src/dd_equity/financial.py) | Walk-forward historical forecasts and inner chronological selection |
| [synthetic.py](src/dd_equity/synthetic.py) | Known-DGP experiments A1–A7 |
| [evaluation.py](src/dd_equity/evaluation.py) | Forecast metrics, strategy returns, costs, blocks, Sharpe and HAC alpha |
| [provenance.py](src/dd_equity/provenance.py) | Configurations, environment records and checksums |

### Commands and experiment launchers

The [scripts directory](scripts/) contains data acquisition, synthetic and financial runners, analysis, placebo, centering, EDF matching, benchmarking, evidence-table extraction, saved-result checks, figure generation and report export. [run_all.py](scripts/run_all.py) coordinates the declared scales; [configs](configs/) holds the saved settings.

### Result storage

| Location | Contents |
|---|---|
| [artifacts/synthetic_medium](artifacts/synthetic_medium/) | Per-seed results, aggregated results, bias/variance, temporal predictions and manifest |
| [artifacts/historical_medium](artifacts/historical_medium/) | Full-grid aggregate summaries, seed metrics, inference sensitivity and manifests |
| [artifacts/historical_large_p](artifacts/historical_large_p/) | 12,000-feature study summaries and provenance |
| [artifacts/centering](artifacts/centering/) | Mean-treatment results and equivalence check |
| [artifacts/edf_matched](artifacts/edf_matched/) | EDF-controlled results and matching precision |
| [artifacts/placebo](artifacts/placebo/) | Every draw-level metric, donor quantiles and checks |
| [artifacts/holdout2021](artifacts/holdout2021/) | Later extension summaries and inference |
| `artifacts/robustness_*` | Separate robustness-run outputs |
| [reports/tables](reports/tables/) | Published comparison, paired nonlinear result, common-period and key/robustness tables |
| [reports/figures](reports/figures/) | Generated PNG/PDF figures, including mechanisms and benchmark comparisons |

Observation-level financial files and original source downloads are preserved locally but ignored by Git because redistribution rights were not established. Aggregate result tables, independent code and generated research deliverables are tracked. Synthetic observations do not have the same source-data restriction.

### Written deliverables

- [README](README.md): public-facing project explanation and execution commands.
- [Research report source](reports/research_report.md):23 sections and verified tables.
- [Research report PDF](output/pdf/research_report.pdf):22 pages, visually reviewed after Poppler rendering.
- [Theoretical foundations](docs/theoretical_foundations.md): assumptions, derivations and explanations.
- [Literature comparison](docs/paper_comparison.md) and [source audit](docs/source_audit.md).
- [Reproduction protocol](docs/reproduction_protocol.md), [reproduction results](docs/reproduction_results.md) and [results index](docs/results.md).
- [Synthetic findings](docs/synthetic_results.md) and [placebo findings](docs/placebo_protocol.md).
- [Acceptance audit](docs/acceptance_audit.md), [limitations](docs/limitations.md), [implementation audit](docs/implementation_audit.md) and [computational profile](docs/computational_profile.md).
- Course, viva, interview and resume documents described below.

The PDF QA record checks the final source/export hashes and records visual review of all22 pages. Eighty unique equations were rendered, covering87 display/inline occurrences. See [report QA](artifacts/report_qa.json).

## 23. Presentation, viva, interview and resume preparation

### Computational Learning Theory presentation

The [course presentation](docs/course_presentation.md) is a15-slide outline for approximately14minutes. It includes mathematical explanations, intuitive and graduate-level notes, likely instructor questions and links to actual figures/results.

It is a presentation outline, not a completed PowerPoint or Google Slides deck. Its distinction between theory, synthetic evidence and financial evidence is deliberate.

### Viva preparation

The [viva document](docs/viva_questions.md) provides50 questions and answers. Topics include minimum norm, interpolation, spectra, signal alignment, regularization, effective complexity, time-series dependence, benchmark choice, aggregation, positive Sharpe versus alpha and interpretation of this project's results.

### Quant interview preparation

The [interview notes](docs/interview_notes.md) connect the project to weak financial signals, overfitting, chronological evaluation, calibration, costs, reproducibility and research judgment. They use the measured project findings rather than assume complexity wins or fails universally.

### Resume evidence

The [resume ledger](docs/resume_evidence.md) contains50-,100- and200-word project descriptions; a contribution map; eight verified result entries; six bullet candidates across ML/theory, quant and balanced styles; and links from claims to code, configs, artifacts, plots, statistics and report sections.

These are candidate claims that the user should understand and defend. They do not claim authorship of the source papers, publication of this research, production deployment or institutional-quality stock-selection alpha.

## 24. Reproduction instructions and provenance

### Small verification workflow

From the repository root, following the dependency instructions in the README:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[test,report]'
export PYTHONPATH=src
export MPLCONFIGDIR=artifacts/mpl
export OPENBLAS_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1
python scripts/download_data.py
python -m pytest -q
python scripts/run_all.py --scale small
```

The downloader checks the audited bytes or logical monthly-table hash and does not silently treat revised observations as the original snapshot. Source access and future dataset changes can affect exact reproduction.

### Recreate the medium research workflow

```bash
python scripts/run_all.py --scale medium
python scripts/check_saved_results.py
python scripts/render_equations.py
python scripts/generate_report.py
```

The report exporter requires the declared report dependencies and suitable DejaVu fonts. The executed environment used available numerical and PDF runtimes separately; installation commands describe the intended reproducible setup, not a claim that every operating system/environment was tested.

Rerunning stable output paths can overwrite local artifacts. Preserve an existing snapshot or change output directories before running a new research variation. Do not launch the full candidate grid assuming its resource use has already been validated.

### How provenance was recorded

Runs retain configurations, seeds, periods, data hashes, source hashes, package versions, Git revision/dirty state and output checksums. A run's Git hash alone is insufficient if it records a dirty working tree; use the corresponding source hashes too.

The four implementation/evidence commits recorded before this handover were:

| Commit | Purpose |
|---|---|
| `d405c2e` | Record the research protocol before implementation |
| `cebdec7` | Implement audited estimators, chronological forecasts and synthetic research pipeline |
| `f272e10` | Complete mechanism studies, uncertainty analysis and research documentation |
| `13090c0` | Archive executed evidence, figures and verified report |

The project was saved locally. No remote repository creation, public upload or deployment is claimed.

## 25. What is incomplete and how to finish it

| Incomplete item | Why it matters | Concrete next work |
|---|---|---|
| Latest full Paper C review | The original requirement asked for all three complete papers | Obtain lawful accessible full text, review revised methods/appendices and update the comparison and protocol |
| Exact historical-vintage numerical replication | Revised observations and different random streams can change results | Acquire the relevant archived data/code versions, reconcile transformations and align evaluation details |
| Full paper-scale draw/grid reproduction | Three draws do not reproduce100/1,000-draw uncertainty or complete curves | Implement/validate batching and streaming, then run the agreed full grids and retain every draw |
| Full-scale resource validation | The present table-retention approach can exhaust laptop resources | Measure memory/disk costs and validate chunked persistence/grouped analysis before a large launch |
| Verbatim Paper B bootstrap reproduction | A called function is absent from the pinned public driver | Resolve the author-code version/missing function and reconcile bootstrap/CV settings before claiming exact recovery |
| Real-time historical availability | Revised data plus chronological splitting is not a vintage database | Obtain release-vintage data and implement variable-specific publication lags/revision rules |
| Prospective validation | Retrospective tests do not establish live stability | Freeze a specification and evaluate genuinely future observations under an explicit protocol |
| Cross-sectional stock extension | Current experiments are aggregate market timing | Acquire appropriate point-in-time stock-level characteristics/returns and handle universe/delisting issues before extending |
| End-to-end neural networks and additional markets | These optional experiments were not needed to establish the core mechanisms | Pursue only after the essential replication and resource issues are resolved |

There is no claim that all20 original acceptance criteria have been satisfied. The source-access condition remains incomplete, and several replication/scale goals remain explicitly limited. The [acceptance audit](docs/acceptance_audit.md) gives the detailed criterion-by-criterion status.

## 26. What can responsibly be claimed

The project now supports the following statements:

1. Ridge, minimum-norm regression, intercept handling and EDF were independently implemented and numerically tested.
2. The implementation reproduces a controlled double-descent pattern while showing that the larger interpolating models need not be the best models.
3. Covariance geometry, signal alignment, noise, regularization and nonstationarity materially affect the result in known DGPs.
4. A controlled nonlinear example shows a meaningful predictive benefit from a richer representation.
5. A reduced aggregate-return methodological reproduction generated a headline published-point comparison from new computation.
6. Historical nominal complexity and effective complexity can differ dramatically under shrinkage.
7. Mean handling, aggregation, benchmark choice, costs and historical periods materially affect financial interpretation.
8. The available historical evidence is conditional, includes favorable and unfavorable configurations, and does not establish a universal complexity benefit or a universal absence of predictability.
9. Code, data/source provenance, saved results, figures, uncertainty and limitations are documented well enough to inspect and defend the implemented study.

What it does **not** support is a claim of exact full-paper replication, a complete latest-three-paper review, published original research, a proven production alpha, a stock-level cross-sectional strategy, or asymptotic benign-overfitting consistency in financial markets.

The central contribution is a reproducible separation of **the mechanism**, **the prediction result**, **the effective capacity**, and **the economic interpretation**. The repository gives concrete evidence for each, while preserving what is still uncertain or unfinished.
