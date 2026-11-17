# Limitations and unresolved research work

The executed project supplies independent estimators, controlled synthetic mechanisms and a reduced historical market-timing reassessment. It does not resolve the entire complexity literature or establish a deployable new alpha. Positive gross statistics, interpolation recovery, small EDF and failure to reject a benchmark comparison are different findings. The [acceptance audit](acceptance_audit.md) states which deliverables are complete, partial or pending.

## Primary-source access and version matching

Paper A's full journal article and an older NBER working-paper appendix were obtained. The publisher's exact final journal Internet Appendix and replication archive returned HTTP 403. A public apparent archive mirror was inspected, but its identity has not been authenticated against the inaccessible original. It has no standalone software license; its code/data are not repackaged. The NBER appendix is not mislabeled the final journal supplement.

Paper B's full text/appendices and pinned author code were inspected. Code/manuscript differences include slope-only versus total EDF, numerical regularization safeguards, feature-grid floor rounding, costs in table scripts and tuning details. A public bootstrap driver refers to a function absent from its pinned tree; no successful unmodified reproduction of that driver is claimed. Mathematical formula/rank cautions are documented in [paper B notes](paper_b_notes.md).

Paper C's supplied Aalto PDF returns 404. The author now links a March 2026 SSRN revision whose full-text download returns 403. The author's complete October 2025 slide deck and accessible August 2025 extracts support the intercept/aggregation comparison, but **the latest full paper has not been read**. Its revised simulations, full grids and all appendices/code links remain unverified. Obtain a lawful accessible copy, record version/hash, read it fully, inspect its supplements and revisit the comparison before claiming a complete three-paper audit or exact C replication. Access limitations are technical observations, not claims that the paper does not exist.

External source licenses differ from this repository's own software license. The journal article states CC BY-NC-ND; C's SSRN record states all rights reserved. No explicit general financial-data redistribution license was found. Local source/data files are therefore ignored and cited, not relicensed or published with the project's implementation.

## Historical vintage, field identity and information availability

The source is the inspected official Goyal 2025 workbook. Truncating it to December 2020 does not recreate the original historical vintage. Direct comparison with B's `GYdata.mat` found changed book-to-market and return observations. Small numerical reproduction discrepancies can therefore have data causes; results must not be forced to match a published figure. A future official export can also change; check the recorded SHA-256 before treating a fresh download as the same dataset.

The target is constructed from the actual workbook's `CRSP_SPvw-Rfree` fields. The paper's broader description of a CRSP value-weighted index does not establish that every CRSP universe or market series is interchangeable. Dividend-included versus excluded returns, simple versus log returns, predictor yields versus monthly risk-free returns and ratio/log transformations remain material choices. The project documents its actual field construction rather than silently substituting a different target.

Array chronology is tested: predictors originate before the subsequent target; volatility denominators exclude the target; scaling uses only prior/current available predictor history; inner validation refits preprocessing. That establishes a no-future-array-use contract, **not complete real-time availability**. Revised earnings, dividend and accounting inputs may not have been available in exactly their current historical form. Official monthly inflation is released after month end; the main source-alignment convention uses the origin month's value, while additional-lag robustness and the 2021–25 extension add one month. A full point-in-time panel of predictor vintages and releases is unavailable.

The official source states that from 2022 `lty` uses FRED and `ltr/corpr` use Bloomberg indices. These source changes overlap the 2021–25 extension and may alter feature distributions independently of model quality. They require source-specific splicing/vintage work before strong interpretations of post 2020 changes. Adding an inflation lag does not remove every revision or source-break issue.

## Reduced grids, seeds and finite rolling windows

The principal historical run uses three RF seeds 11/29/47 and P through 600, with windows 12/60/120. A separate rollingN=12 ablation reaches P=12,000 using the same three seeds and selected penalties. These are meaningful executed methodological reproductions, but do not match A's 1,000 or B's 100 feature realizations, complete nominal grids, original random-number streams or exact historical sample vintage. The full-scale configuration is unexecuted; its file is not evidence of completed research.

Three seeds only crudely characterize algorithmic Monte Carlo variability, particularly at low P. Averaging them can change performance relative to one draw; more seeds improve ensemble precision but do not create independent market observations. All seeds share the same realized return sequence. Per-seed Sharpe averages and ensemble Sharpe are separate estimands, each reported explicitly.

The implemented temporal validation tail has more than one held-out observation inside each outer window; B's driver uses only the latest observation and a finer logarithmic penalty grid. The independent variant is disclosed. Small N makes selected penalties noisy, and changing N simultaneously changes estimation variance, regime adaptation, nominal P/N, effective rank and the eligible historical sample. Windows have different earliest OOS dates. Common-sample comparisons are needed before attributing a cross-window difference solely to complexity.

Fixed and expanding windows, bandwidth and predictor ablations are restricted original sensitivity checks, not exhaustive parameter exploration. A changed result under one ablation is a diagnosis of specification dependence, not identification of the economic data-generating mechanism. The executed matched-EDF study controls the training smoother trace using design-only penalty selection, but this also does not match the entire spectral filter, fitted function class or signal alignment. Its small favorable marginal contrasts remain exploratory alongside the other searched settings.

## Prediction targets and portfolio realism

The original-style target is excess return divided by its previous 12-month RMS. A forecast product with that standardized target embeds a time-varying volatility exposure. It is **not automatically a raw funded-account return**. Its equivalent raw excess-return weight is forecast/sigma. The separate practical rule divides by an additional risk-aversion parameter 3, clips weights to [−1,2], and charges declared basis-point turnover costs. It is an independent portfolio specification, not the original paper's strategy.

The practical rule does not model risk-free cash carry, financing spreads, borrow costs, margin calls, nonlinear impact, spread/slippage or trading capacity. Its turnover is change in target weights and does not fully adjust holdings for asset-price drift between rebalances. Excess-only compounded wealth and drawdown omit the funded cash leg; they are diagnostics, not claims about a realizable account balance. Gross-paper, capped-gross and capped-net Sharpe cannot be interchanged.

Historical-average, linear ridge, market and trend controls are relevant but not exhaustive trading benchmarks. The implemented standardized-return trend proxies are not automatically identical to the exact cumulative-raw-return momentum definitions in other papers. A controlled regression's alpha depends on the chosen exposures; positive alpha is neither proof of causal signal nor independence from every investable strategy.

Forecast MSE and Sharpe measure different things. Positive common scaling leaves gross Sharpe unchanged but changes calibration and potentially practical costs/caps. A near-zero-no-intercept forecast can have a nonzero scale-invariant gross Sharpe while contributing negligible unscaled capital returns. An intercept model under extreme shrinkage can reproduce HA almost exactly; nominal parameter count then substantially overstates fitted response sensitivity. None of these observations alone demonstrates or disproves new nonlinear information.

## Inference, multiplicity and the short recent extension

Historical intervals resample already constructed matched OOS loss/return paths using moving blocks; HAC uses a prespecified lag length. These address local dependence only under additional stationarity/moment approximations. Blocks 6/12/24 and descriptive subperiods assess some sensitivity, but do not establish that a century of changing markets forms one stable population.

The bootstrap does not rerun every rolling estimator, feature draw and tuning search inside every resampled history. It therefore omits parts of estimation, algorithmic, model-selection and vintage uncertainty. The marginal 95% intervals do not control familywise error or false discoveries across all examined penalties, features, seeds, windows, costs, periods and robustness variants. No maximum-statistic, Reality Check or full multiple-testing correction is claimed. A displayed selected contrast is exploratory, including gross alpha t-statistics near conventional cutoffs. Failure to reject a difference is not proof of equivalence or absence of predictability.

Volatility subsets are discontinuous descriptive collections of months. They are not independent replications or a new investable strategy switching among subsets after observing outcomes. Full chronological costs/turnover must be computed before slicing periods. Formal contiguous-series inference is suppressed for those regime subsets; their point estimates still require cautious interpretation.

The 2021–2025 extension contains only 60 monthly targets and includes source changes and unusual market regimes. Its confidence intervals are low-resolution evidence, sensitive to block length and individual episodes. The dataset and study design existed when this project was built, so “holdout” means a retrospective date split, **not a prospective untouched test**. Even strictly chronological per-date tuning does not eliminate retrospective researcher selection of models, narrative or sample periods. A frozen future evaluation is required for stronger deployment evidence.

The predictor-block placebo has 20 null draws and deliberately selects earlier donor blocks. It preserves local predictor order within blocks while breaking current alignment; it also changes regimes, scaling distributions and cross-origin dependence. Its quantiles are descriptive and its exchangeability/stationarity assumptions are not established. It is not an exact randomization test, a formal zero-signal p-value or an investable forecasting method.

## Mathematical and synthetic scope

Classical bias–variance accounting remains valid under its conditional mean/independence/moment conditions; a second descent does not violate it. The isotropic minimum-norm risk formula and A's spectral results are conditional theorems. Independent-time designs, moment bounds, proportional asymptotics, bounded/convergent spectra, random coefficient assumptions and A's mixing/cross-block trace conditions are not automatically satisfied by persistent predictors, volatility clustering or changing markets.

The synthetic study executes finite N/P grids, 20 training draws for A1–A6 and eight temporal histories for A7. It does not prove consistency as N,P tend to infinity. A common finite test bank is shared across training draws, so MCSE conditions on that bank and omits its sampling uncertainty. Matched-spectrum/alignment experiments change the DGP across P; the nested A1 experiment alone holds the ambient DGP fixed while revealing progressively more features. Orthogonally rotated correlated designs are invariance checks, not independent new evidence.

Near Gaussian ridgeless interpolation, expected risk can be infinite at P=N−1,N,N+1; farther nearby even variance can fail when the mean exists. A finite sample mean and standard error there are unstable descriptive quantities, not precise finite-moment population estimates. Medians and IQRs are therefore emphasized. Numerical pseudoinverse tolerance defines which directions count as rank; floating-point interpolation and mathematical exactness must not be conflated. The initial small-run divergence-flag error and its corrected rerun are preserved rather than erased.

Ridge EDF is the trace of a smoother **conditional on the design and fixed penalty**. It includes the unpenalized intercept correctly, but does not capture full hyperparameter-search complexity, choice of representation or out-of-sample signal geometry. Ridgeless EDF can equal N for many different P even as their risks differ. Low EDF is neither a generalization bound nor proof that a model uses no nonlinear information.

The fixed Gaussian sine/cosine model is a random-feature approximation and a fixed-hidden-layer network. It is not an arbitrary deep network trained end to end. No stock-level cross-sectional research, universe construction, neutralization, delisting treatment or security-level trading result is claimed. Such extensions are separate optional studies.

## Computational and reproducibility scope

Thin SVD and explicit dual methods avoid huge feature-space inverses. Executed benchmark timings reflect a particular ARM macOS machine, versions, thread setting and API workload. Explicit Cholesky calls include SVD diagnostics, so their relative timing is not a universal algorithmic speed comparison. No measured peak-memory or full-grid runtime guarantee is claimed.

Run manifests record Git state and source hashes; a dirty working-tree run cannot be reconstructed from its commit hash alone. A later final commit does not retroactively change what was executed. Raw data and large forecast files are retained locally and ignored to respect rights and repository size; a public user must download an authorized matching snapshot and rerun configurations. The final report/README/evidence ledger must preserve these limits rather than upgrade a reduced result into exact replication or a resume claim of profitable alpha.

## Full-scale computation remains unvalidated

The unexecuted full candidate configuration is not a resource-validated production launcher. The current historical runner and analysis retain forecast tables in memory. The much larger 1,000-draw grid can exceed ordinary laptop RAM and disk capacity; chunked draw persistence and streaming/grouped analysis need validation before that scale. Reported performance benchmarks apply to the executed small/medium workloads only.
