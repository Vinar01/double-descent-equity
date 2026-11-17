# Double Descent and Benign Overfitting in Equity Return Prediction

## When Does Model Complexity Create Genuine Predictive Value?

Independent research report, 18 November 2026. The application is aggregate US market-return prediction and market timing. All project performance numbers below come from executed artifacts; published numbers are explicitly identified. Source code, configurations, saved forecasts and source/data hashes support the results. The full latest Paper C review and full paper-scale feature/seed sweep remain incomplete.

## 1. Abstract

We investigate whether increasing fitted dimension beyond interpolation improves prediction and incremental investment performance. Stable minimum-norm and ridge estimators are derived, tested and evaluated in seven known-data-generating-process experiments and chronological historical forecasts. Synthetic evidence shows initial descent, an interpolation peak and second descent, while smaller correctly specified models can remain superior. Covariance spectrum, signal alignment, shrinkage and nonstationarity materially change performance. A reduced historical reproduction matches two rounded published metrics closely but does not establish exact replication. A 600-feature, 120-month-window validation-selected ensemble produces historical-average-relative R² of 0.001039 over 1940–2020, with paired loss and net-Sharpe intervals spanning zero. A 12,000-feature strong-ridge model with an intercept has effective degrees of freedom approximately one and approaches the historical-average forecast. Matched-EDF, centering, predictor-block placebo and later-period experiments qualify broad complexity claims. The evidence supports conditional approximation benefits and substantial benchmark sensitivity; it does not establish universal financial benign overfitting or a new investable alpha.

## 2. Introduction

An interpolating estimator exactly fits its training responses, including noise. Classical model-selection intuition therefore anticipates poor prediction once fitted dimension approaches sample size. Yet test risk can decline when dimension increases further. This observation challenges a monotonic complexity–variance story, while leaving the bias–variance identity intact.

Financial forecasting is a demanding application because conditional expected returns are difficult to estimate, predictors are persistent, and the historical market premium can generate profitable exposure without incremental forecasting information. Small specification changes can alter both prediction benchmarks and trading risk. A favorable complexity curve is consequently an intermediate observation rather than an economic conclusion.

This study treats theory, controlled simulation and market evidence as different levels of evidence. Theory identifies mechanisms under explicit assumptions. Simulation makes those mechanisms observable when the truth is known. Historical evaluation asks whether they survive credible forecasting and economic comparisons. The resulting contribution is an auditable mechanism study, including negative and uncertain findings, rather than a claim that the largest model should always be used.

## 3. Research question and competing explanations

The central question is: under what conditions does increasing model dimension beyond interpolation improve OOS equity-return prediction, and does that improvement add value beyond properly specified simple benchmarks?

Three explanations are evaluated. H1 attributes gains to nonlinear approximation of genuine conditional-mean structure. H2 permits stable or improving noisy interpolation without economically meaningful incremental predictability. H3 attributes apparent gains to intercept restrictions, shrinkage, benchmark noise, aggregation, exposure or research selection.

These explanations need not be mutually exclusive. A nonlinear DGP can support H1 while a zero-signal simulation supports H2 and a historical comparison exposes H3. We distinguish a declining risk curve, small excess risk, low effective complexity and economic value. A result about one does not logically settle the others.

The historical study is retrospective. Its named holdout periods were evaluated after those returns existed, and its robustness analyses examine many related specifications. Their existence improves transparency but does not create prospective validation.

## 4. Literature and verified source scope

[Kelly, Malamud and Zhou (2024)](https://onlinelibrary.wiley.com/doi/full/10.1111/jofi.13298), Paper A, study nonlinear aggregate-return prediction from a fixed information set. Their conditional theory and experiments motivate a rich random-feature approximation and benefits from additional complexity. Their empirical application uses rolling windows and market timing. The complete journal article and older NBER appendix were reviewed; the final publisher supplement was inaccessible, and an apparent code mirror was inspected without claiming authenticated provenance.

[Guo, Huang, Li and Yu (2026)](https://arxiv.org/html/2608.23761v1), Paper B, distinguish post-interpolation recovery from incremental prediction. Their intercept, historical-average, regularization and EDF comparisons motivate our reassessment. Its complete text, appendices and primary code were inspected.

For [Buncic, Paper C](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5239006), the supplied PDF returned 404 and the newer SSRN full text returned 403. Author-linked October 2025 slides and indexed earlier extracts support a partial intercept/aggregation review; the latest full-paper audit remains incomplete. We do not infer uninspected results or claim complete three-paper replication.

External code was inspected for conventions and rights; no external implementation was copied. The detailed [source audit](../docs/source_audit.md) identifies versions, licenses, hashes and blockers.

## 5. Classical bias–variance decomposition

Let an independent test response satisfy $Y_0=f_*(x)+\varepsilon_0$, conditional on its covariate, with zero-mean finite-variance noise. Training data and algorithm randomness produce $\hat f(x)$. Write $m(x)=E[\hat f(x)]$, averaging over the declared training and algorithm randomness. Adding and subtracting $m(x)$, expanding the square and using zero cross terms yields

$$
E[(Y_0-\hat f(x))^2\mid X_0=x]=[m(x)-f_*(x)]^2+E[(\hat f(x)-m(x))^2]+\sigma^2(x).
$$

The terms are squared bias, estimator variance and irreducible test noise. Averaging over training designs is different from conditioning on a fixed design and averaging only response noise. Our Monte Carlo decomposition declares its randomness explicitly.

The familiar U shape requires additional behavior: approximation bias falls as the class expands while estimation variance rises. Neither monotonicity is part of the identity. In a dependent forecasting problem, the fresh-test formulation requires adaptation to the information filtration; it cannot assume the next return is independent of the observed past.

## 6. Overparameterization, minimum norm and double descent

Consider $y=X\beta_*+\varepsilon$, with $X$ of size $N$ by $P$. Full column rank with $P<N$ gives unique ordinary least squares. Full row rank with $P>N$ permits infinitely many interpolants. The minimum-norm one is

$$
\hat\beta_0=X^\dagger y=X^\top(XX^\top)^{-1}y.
$$

It lies in the row space of $X$. Every other interpolant is $\hat\beta_0+v$ with $v$ in the orthogonal null space, so

$$
\|\hat\beta_0+v\|^2=\|\hat\beta_0\|^2+\|v\|^2.
$$

This proves uniqueness of the minimum-norm choice. For arbitrary rank, the SVD pseudoinverse remains the minimum-norm least-squares solution, but interpolation requires $y$ to lie in the column space. Nominal $P>N$ alone is insufficient.

For Gaussian isotropic design, fixed signal norm squared $\tau^2$, independent homoskedastic noise variance $\sigma^2$, and no intercept, exact expected excess risks are

$$
E[R_{\mathrm{excess}}]=\sigma^2 P/(N-P-1),\qquad P<N-1.
$$

$$
E[R_{\mathrm{excess}}]=\tau^2(1-N/P)+\sigma^2 N/(P-N-1),\qquad P>N+1.
$$

Projection symmetry gives the second formula's bias. The inverse-moment calculation follows from a Gaussian residual squared length with a chi-squared distribution. Its inverse expectation exists only above two residual degrees of freedom. Consequently, with nonzero noise, expected risk is infinite at $P=N-1,N,N+1$, despite finite almost-sure fits. Total outcome MSE additionally contains test noise.

These identities explain a noise-amplification peak and subsequent decline. They do not guarantee indefinite improvement: isotropic signal-projection bias increases beyond interpolation. A correctly specified fixed-SNR family also has an increasing left branch; a full first descent needs decreasing approximation error. [Hastie et al.](https://www.stat.berkeley.edu/~ryantibs/papers/ridgeless.pdf) develop broader proportional-limit results.

![Executed nested synthetic double descent](figures/double_descent.png)

*Figure 1. Newly executed synthetic losses; means near interpolation require the infinite-moment caveat. The figure is not traced from a paper.*

## 7. Benign overfitting and its assumptions

We use “benign overfitting” for noisy interpolation with small excess prediction risk, and “risk-consistent benign overfitting” for the stronger statement that excess risk tends to zero. A second descent alone establishes neither without a reference scale.

For independent test covariates with second-moment matrix $\Sigma$, define $\Pi_X=X^\dagger X$. Under conditionally mean-zero training noise with covariance $\sigma^2I$, conditional excess risk separates into

$$
B_X=\beta_*^\top(I-\Pi_X)\Sigma(I-\Pi_X)\beta_*.
$$

$$
V_X=\sigma^2\operatorname{tr}[\Sigma X^\dagger(X^\dagger)^\top].
$$

Expected excess risk over training noise is $B_X+V_X$. Covariance weights prediction errors, so small coefficient norm alone is not a guarantee.

For eigenvalues $\mu_j$, useful tail ranks are $r_k=(\sum_{j>k}\mu_j)/\mu_{k+1}$ and $R_k=(\sum_{j>k}\mu_j)^2/\sum_{j>k}\mu_j^2$. A specialized sufficient regime has a small signal-bearing head and a sufficiently broad low-importance tail: after normalization and bounded signal/noise scales, $r_0/N\to0$, $k_*/N\to0$, and $N/R_{k_*}\to0$, where $k_*$ is a threshold index. This invokes independent observations, independent sub-Gaussian eigenbasis coordinates, suitable conditional noise and spanning assumptions. It is not a universal equivalence; confidence-dependent bounds also require logarithmic controls. [Bartlett et al.](https://arxiv.org/html/1906.11300v2) state precise conditions.

Random Fourier coordinates share underlying inputs and generally violate that eigenbasis-independence assumption. Persistent, revised and changing financial predictors present additional gaps. We therefore test mechanisms rather than claiming that this theorem proves the financial model generalizes.

## 8. Random-feature regression

A continuous normalized shift-invariant positive-definite kernel has a spectral probability representation. Paired sine/cosine features exploit

$$
k(g-g')=E_\omega[\cos(\omega^\top(g-g'))].
$$

With $P=2m$ and independent spectral draws, define a vector containing $m$ sine/cosine pairs, divided by $\sqrt{m}$. The identity $\cos a\cos b+\sin a\sin b=\cos(a-b)$ makes its inner product an unbiased kernel estimate. This is the construction of [Rahimi and Recht](https://pages.cs.wisc.edu/~brecht/papers/07.rah.rec.nips.pdf).

Increasing $P$ reduces Monte Carlo kernel approximation error for fixed inputs, but kernel approximation is not a forecast-risk guarantee. Bandwidth changes function geometry. Hidden directions remain fixed while output coefficients are learned; this is not an arbitrary deep network trained end to end.

The historical map uses Gaussian directions, bandwidth multiplier two, and paired features standardized within each training window. A common kernel-normalization constant then cancels through per-column scaling, apart from safeguard details. The synthetic nonlinear experiment uses explicit kernel normalization. We record these distinct conventions because fixed numeric penalties are not invariant to arbitrary feature rescaling.

## 9. Ridge and effective complexity

Our objective, including an optional unpenalized intercept, is

$$
\min_{a,b}\;N^{-1}\|y-a\mathbf{1}-Xb\|^2+\lambda\|b\|^2.
$$

Training centering gives $X_c,y_c$ and $\hat a=\bar y-\bar x^\top\hat b$. Differentiation yields

$$
\hat b_\lambda=(X_c^\top X_c+N\lambda I)^{-1}X_c^\top y_c.
$$

An unnormalized squared-error objective instead uses matrix penalty $N\lambda$. The distinction is essential when comparing published grids. In SVD coordinates, coefficient factors are $s_j/(s_j^2+N\lambda)$; positive ridge suppresses poorly conditioned directions and converges to the pseudoinverse as the penalty vanishes.

For fixed tuning, the fitted-value smoother has EDF

$$
\operatorname{EDF}=1+\sum_j s_j^2/(s_j^2+N\lambda).
$$

The one is omitted without an intercept. It is added only once, and centered slope rank is at most $N-1$. Strong shrinkage sends forecasts to the training mean with an intercept and to zero without one. Hyperparameter selection adds dependence not fully measured by this fixed-smoother trace.

Thin SVD reuses one decomposition across penalties. Dual Cholesky handles wide designs without constructing a $P$ by $P$ covariance. Independent tests compare pseudoinverse/minimum norm, first-order conditions, primal–dual agreement, intercept equivariance and smoother-trace EDF.

![Nominal versus fitted complexity](figures/effective_complexity.png)

*Figure 2. Executed historical EDF diagnostics. Nominal feature count is interpreted together with penalty and intercept.*

## 10. Why the financial literature can disagree

Four estimands must be kept separate: forecast loss, post-interpolation risk shape, fitted response sensitivity and strategy performance. An improvement relative to a zero forecast can coexist with failure against an estimated mean. A strategy can have positive Sharpe through average market exposure, even when it adds no conditional information.

The variance-error diagnostic also differs from benchmark-relative SSE:

$$
R^2_{\mathrm{HA}}=1-\sum_t(y_t-\hat f_t)^2/\sum_t(y_t-\hat\mu_t)^2.
$$

Paper A's empirical variance-based score removes the mean forecast error when measuring error variation. We report that score separately rather than relabeling it HA-relative R².

Aggregation matters because average individual-seed Sharpe and Sharpe of the averaged strategy use different denominators and cross-seed covariances. Neither requires pretending seeds are independent market histories. The available Paper C critique motivates this distinction, but its unavailable latest full text prevents a complete latest-version comparison.

## 11. Dataset construction and dating

The data are the official [Amit Goyal predictor workbook](https://sites.google.com/view/agoyal145), the inspected PredictorData2025.xlsx monthly sheet. SHA-256, schema, retrieval source and coverage are recorded in the data manifest. The main target is monthly CRSP_SPvw minus Rfree, then divided by the root mean square of the previous 12 excess returns. The dividend-excluded field and annualized Treasury-bill predictor are not substituted for that return definition.

The information set contains dividend–price, dividend yield, earnings–price, dividend payout, stock variance, book-to-market, net issuance, Treasury-bill rate, long yield, long return, term spread, default yield spread, default return spread, inflation and the last observed market excess return. Some variables are exact linear combinations, making rank-aware fitting necessary.

Raw predictors use causal expanding sample-standard-deviation scaling with a 36-month minimum. RFF scaling is fitted within each outer or inner training fold. An origin's inputs forecast the subsequent return; saved feature and training dates precede the target.

The usable aligned main sample begins in January 1930. Rolling windows produce January 1931, 1935 and 1940 OOS starts for 12, 60 and 120 months, respectively, through December 2020. This revised 2025 vintage differs from inspected author data. Truncation recreates an end date, not a real-time vintage. Inflation publication delay and later revisions remain material implementation assumptions.

## 12. Experimental design and reproducibility

Seven synthetic mechanisms vary sample size, noise, covariance, signal alignment, nonlinear approximation and temporal regimes. Medium static experiments use 20 independent training seeds and a common independent 2,048-point test bank; temporal experiments use eight independent paths.

The main historical sweep uses rolling windows 12/60/120, actual RFF dimensions 2/12/24/60/120/240/600, three seeds and both intercept choices. Fixed penalties and chronological validation are evaluated alongside HA, expanding HA, linear ridge and timing proxies. Inner validation uses a chronological tail of approximately one-third of the current window, recomputes scaling, chooses minimum loss and refits the selected penalty on all training observations. It differs from Paper B's one-observation validation rule.

A separate 12-month-window experiment reaches 12,000 features. Centering, EDF-matching, bandwidth, delayed inflation, removed lagged returns, expanding/fixed estimation, a 2021–2025 extension and stale-predictor placebos are executed independently. Stored manifests identify each actual configuration. The 1,000-draw original-style full sweep is configured but unexecuted.

All numerical results below identify saved tables or derivations. Dirty working-tree hashes accompany Git identifiers, because a commit alone does not identify uncommitted source. Unsuccessful diagnostic artifacts are preserved, including the initial small-run metadata flag correction. Measured losses from that correction were unchanged. Raw source data are kept local because no redistribution license was established.

## 13. Synthetic results: controlled mechanisms A1–A7

The [medium run](../artifacts/synthetic_medium/raw.csv) contains 16,912 seed-level result rows and 65,536 chronological forecasts. Every measured loss, coefficient norm and EDF is finite. These are generated-data results, not financial evidence.

**A1: nested isotropic signal.** One 256-dimensional DGP has signal in its first 16 coordinates, unit predictive variance and Gaussian noise. Fitted models observe nested prefixes, making the first descent an actual reduction in omitted signal. For $N=64$ and noise variance 0.25:

| P | Mean test MSE | Median test MSE |
|---:|---:|---:|
| 4 | 0.662102 | 0.655017 |
| 16 | 0.330151 | 0.329092 |
| 32 | 0.483905 | 0.460958 |
| 63 | 9.541966 | 7.544000 |
| 64 | 3035.055898 | 15.031020 |
| 128 | 1.038184 | 1.058491 |
| 256 | 1.100449 | 1.107608 |

The $P=64$ mean is a realized finite average from an infinite-expectation regime. It is not a stable estimate of a finite population peak. Second descent is clear, yet $P=16$ remains better than either large model. At $P=128$, mean MSE increases from 0.595010 to 2.593289 when noise variance rises from 0.04 to 1.0.

**A2: ridge.** On the same data at $P=N=64$, penalties 0.001, 0.01 and 0.1 give mean MSE 3.749218, 1.487980 and 0.735803; mean EDF falls to 61.904, 57.786 and 46.688. Increasing the penalty further to one produces MSE 0.757774. Shrinkage controls the peak but introduces a tradeoff.

![Executed regularization comparison](figures/ridge_comparison.png)

*Figure 3. The same known DGP across a declared ridge grid; test-grid minima are descriptive, not tuned deployment rules.*

**A3/A4: spectrum and alignment.** Correctly specified matched DGPs vary flat, $j^{-0.6}$ and rapidly decaying covariance spectra. These are not nested-model curves. Signal variance is held at one, while alignment with the first or last four eigendirections changes coefficient norm. At $N=64,P=128$, ridgeless MSE is 1.017489 for flat covariance, 0.556850 for slow decay/high alignment and 2.883667 for rapid decay/high alignment. Rapid decay with low-direction signal raises it to 13.858818. Positive ridge 0.1 reduces the latter to 1.463058 but achieves 0.316909 under rapid decay/high alignment.

An orthogonal correlated-feature rotation reproduces the corresponding slow-spectrum predictions to numerical precision, an invariance check rather than independent evidence. The flat case's measured clean risk, 0.745910 with MCSE 0.024099, is compatible at this scale with its exact expectation 0.753968.

![Signal alignment mechanism](figures/signal_alignment.png)

*Figure 4. Matching signal variance does not remove the difficulty of recovering low-variance-direction signal.*

**A5: zero signal.** Independent outcomes have true conditional mean zero. At $N=64,P=256$, ridgeless MSE is 1.309833 without an intercept. Penalty 1000 reduces it to 0.988833 and clean excess risk approximately $4\times10^{-6}$. The realized oracle test loss is 0.988856. Slightly beating that noisy sample loss is finite-bank variation, not new information. With an intercept, the strongly shrunk model approaches the estimated mean and MSE 1.002237.

**A6: nonlinear signal.** Five Gaussian inputs generate

$$
f(g)=\sqrt{2}\sin(1.5g_1)+0.75(g_2^2-1)/\sqrt{2}+0.5g_1g_3.
$$

Noise variance is 0.25. At fixed penalty 0.01 and $N=64$, linear MSE is 1.743147; RFF MSE falls from 1.743337 at $P=32$ to 1.292180 at 256. The paired RFF-minus-linear difference is −0.450966, MCSE 0.025868 across 20 training/feature seeds, conditional on the common independent test bank. This supplies a controlled positive H1 mechanism without implying comparable market signal.

![Known nonlinear approximation](figures/nonlinear_recovery.png)

*Figure 5. Nonlinear capacity helps under a specified nonlinear truth; regularization remains consequential.*

**A7: nonstationarity.** Eight generated paths use rolling $N=64$ and 128 subsequent forecasts. At $P=16,\lambda=0.1$, mean MSE is 0.335873 under stationarity, 1.133600 after a coefficient-sign break, 0.602294 under gradual signal rotation and 2.131490 after tripling noise SD. Their MCSEs are 0.012385, 0.039111, 0.019894 and 0.120346. Volatility shifts change irreducible noise too; saved oracle and clean risks separate this effect. Generated covariates are predetermined at the preceding forecast origin.

![Null and changing-regime mechanisms](figures/null_nonstationarity.png)

*Figure 6. Known absence of signal and known changes in the DGP provide distinct stress tests.*

The fixed-bank empirical bias–variance identity has maximum absolute residual $2.274\times10^{-13}$. Variance divisor $S$ gives an exact finite-ensemble identity; divisor $S-1$ is also saved but needs a correction. MCSEs describe training/algorithm randomness conditional on this bank, not all finite-test uncertainty. Near interpolation, missing moments also invalidate ordinary finite-variance interpretations.

![Finite-ensemble decomposition](figures/bias_variance.png)

*Figure 7. Measured bias and variance on known clean targets; this is an identity check, not a financial proof.*

## 14. Original-study methodological reproduction

The independently generated [large-P result](../artifacts/historical_large_p/summary.csv) provides a direct, limited published comparison. Paper A's Journal of Finance Table I, Panel A reports the no-intercept nonlinear model at $N=12,P=12{,}000,\lambda=1000$, evaluating an ensemble of 1,000 feature draws.

| Metric | Published printed value | Independent three-draw ensemble | Difference from printed value |
|---|---:|---:|---:|
| Variance-error R² | 0.6% | 0.6129% | +0.0129 percentage points |
| Standardized gross Sharpe | 0.47 | 0.471082 | +0.001082 |

This close point match is meaningful evidence of implemented methodology, not exact replication. Published numbers are rounded; their unrounded discrepancy is unknown. Our revised data, independent random generator, three draws, inspected mirror provenance and safeguards differ. The same independent model has HA-relative SSE R² 5.2613%, demonstrating how two legitimately different scores can produce very different headlines.

The main sweep includes exact zero penalty separately from small positive ridge. We do not call a small positive penalty ridgeless. The full original-scale grid and draw count remain unexecuted.

![Historical prediction measures](figures/financial_r2.png)

*Figure 8. Independent historical scores under distinct benchmark definitions; the labels distinguish their estimands.*

## 15. Intercept, centering, aggregation and matched EDF

Training centering and adding back the training mean is algebraically equivalent to an unpenalized intercept. The [centering experiment](../artifacts/centering/summary.csv) verifies maximum forecast difference $8.327\times10^{-16}$, below its $10^{-10}$ tolerance. Features-only centering, response centering without restoration and a penalized constant are different estimators.

For $N=12,P=240,\lambda=1000$ over 1931–2020:

| Variant | HA-relative R² | Mean EDF | Standardized gross Sharpe |
|---|---:|---:|---:|
| No intercept | 0.038494 | 0.268606 | 0.319634 |
| Unpenalized intercept | 0.000501 | 1.215222 | 0.431405 |
| Center and restore | 0.000501 | 1.215222 | 0.431405 |

The no-intercept model improves loss relative to a noisy 12-month historical mean while exhibiting substantial downward forecast bias. That alone does not identify nonlinear signal. Adding the mean changes both the forecast baseline behavior and timing exposure.

At $P=12{,}000,\lambda=10^9$ with an intercept, mean EDF is 1.000011, HA-relative R² is approximately $1.60\times10^{-8}$ and forecasts are essentially perfectly correlated with HA. This is the strong-shrinkage limit observed numerically, not evidence of a 12,000-degree fitted function.

The [matched-EDF study](../artifacts/edf_matched/summary.csv) goes further: each training design chooses its penalty to achieve a target EDF without using test outcomes. It generated 103,680 forecasts and maximum EDF error $7.283\times10^{-13}$. At target EDF three:

| P | No-intercept R² | Intercept R² | Intercept gross Sharpe |
|---:|---:|---:|---:|
| 12 | 0.038075 | −0.004714 | 0.440786 |
| 60 | 0.046981 | −0.000070 | 0.440386 |
| 240 | 0.051240 | 0.003229 | 0.447759 |
| 600 | 0.049115 | 0.002695 | 0.443693 |

Equal EDF does not produce identical risk: representation, bias and feature geometry still differ. The gains are not monotone through the largest P. Some small matched-EDF improvements have marginal intervals excluding zero, including the $P=240$ intercept model at EDF 1.5. They should remain visible, while their small magnitude and broad search prevent a general discovery claim.

Aggregation also changes reported performance. For the $N=120,P=600$ validation-selected intercept model, full-period mean individual-seed standardized Sharpe is 0.484807, whereas ensemble Sharpe is 0.564777. This is algorithmic diversification over the same return path, not additional economic sample size.

![Intercept and aggregation comparisons](figures/intercept_aggregation.png)

*Figure 9. Matched interpretation requires specifying both the estimator's mean treatment and the object being aggregated.*

## 16. Generalization analysis

The synthetic mechanisms isolate errors that historical data cannot label directly. We know the Bayes conditional mean in simulation, so clean excess risk and signal alignment are measurable. In history the conditional mean is unknown; a benchmark-relative improvement is evidence relative to that benchmark, not a measured distance to Bayes risk.

Overparameterization changes the solution's geometry, while regularization changes spectral sensitivity. Their effects interact with normalization and with which directions carry signal. Theoretical sufficient conditions are assumptions on distributions or problem sequences, not properties established by observing one attractive curve.

Temporal dependence further separates sample count from information. A statistic-specific effective sample size may approximate the variance of a sample average, but it does not change the algebraic rank threshold. Structural changes can invalidate training-distribution guarantees. Our changing-regime and stale-model experiments therefore qualify the practical relevance of favorable stationary asymptotics.

## 17. Prediction loss and economic interpretation

For the practical strategy, forecast $f_t$ of the volatility-standardized return produces raw market weight

$$
w_t=\operatorname{clip}[f_t/(3\sigma_t),-1,2].
$$

Net excess return deducts $c|w_t-w_{t-1}|$ under a target-weight turnover approximation, with initial entry charged from cash. The same rule is applied to HA. The paper-style gross statistic $f_ty_{t+1}$ is separately reported; raw buy-and-hold uses one unit of the actual market.

For the main $N=120$ sample, January 1940–December 2020, at 10 bp turnover cost:

| Model | HA-relative R² | Mean EDF | Net Sharpe | Sharpe minus HA |
|---|---:|---:|---:|---:|
| Rolling HA | 0 | 1 | 0.579636 | 0 |
| Linear ridge, CV/intercept | −0.004367 | 3.390703 | 0.667086 | 0.087450 |
| RFF 600, CV/intercept | 0.001039 | 21.674669 | 0.547693 | −0.031943 |
| Raw market exposure | — | — | 0.560657 | −0.018979 |
| Past-mean sign proxy | — | — | 0.492710 | −0.086925 |

The linear model's worse forecast score and higher Sharpe demonstrate objective mismatch in actual observations. None of these selected comparisons by itself establishes a discovered optimum. For RFF, practical gross Sharpe 0.572444 becomes 0.547693 at 10 bp and 0.510502 at 25 bp; average monthly target-weight turnover is 0.414337.

Positive Sharpe can reflect market premium or volatility/exposure conventions. Our [executed four-observation counterexample](../artifacts/theory/economic_counterexample.csv) also shows mathematically that a perfect point forecast can have lower strategy Sharpe than a less accurate forecast under magnitude-dependent allocation. It is an arithmetic illustration, not a backtest.

![Economic benchmark comparison](figures/financial_benchmarks.png)

*Figure 10. Shared-date benchmark comparisons under explicit exposure and cost conventions.*

## 18. Statistical uncertainty and selection

Paired loss improvement is HA squared error minus model squared error on identical months. For the main 120-month-window RFF comparison, its mean is 0.001231, with 95% moving-block interval [−0.014255, 0.014731]. The net-Sharpe difference interval is [−0.133090, 0.055877]. Both permit economically different signs.

Intervals use 499 block draws, fixed bootstrap seed and main block length 12. Loss intervals at block lengths six and 24 are [−0.014597, 0.015285] and [−0.012802, 0.016048], preserving the qualified interpretation. HAC calculations use lag four. The main model's standardized gross alpha t-statistic falls from 2.026 under market-only controls to 1.619 after including the HA-managed return; the practical net HA-adjusted statistic is 0.446 at 10 bp. These are descriptive conditional regressions, not search-adjusted discoveries.

For a stationary loss differential, uncertainty depends on its long-run covariance, not merely its marginal variance divided by count. [Newey and West](https://www.nber.org/papers/t0055) provide a HAC construction; contiguous-block resampling preserves some local dependence. Neither repairs arbitrary nonstationarity. Saved-path bootstrap also omits full refitting and vintage uncertainty.

Sharpe is conventionally annualized by $\sqrt{12}$ here. Under serial correlation that is a diagnostic convention, not generally the exact Sharpe of annual aggregated returns; [Lo (2002)](https://alo.mit.edu/publications/page/18/) explains this distinction. Numerous related grids and subperiods remain a multiple-comparison problem. Intervals are marginal exploratory intervals, and failure to reject is not proof of zero signal.

## 19. Robustness, placebo and later-period evidence

At $N=12,P=600$, intercept and chronological CV, common 1931–2020 dates give:

| Variant | HA-relative R² | Net Sharpe, 10 bp | Sharpe minus HA |
|---|---:|---:|---:|
| Bandwidth 2 baseline | −0.004245 | 0.449463 | 0.042449 |
| Bandwidth 1 | −0.071725 | 0.324110 | −0.082904 |
| Bandwidth 4 | −0.002892 | 0.403183 | −0.003831 |
| Additional inflation lag | −0.010332 | 0.410821 | 0.003807 |
| Remove lagged return | −0.021078 | 0.392012 | −0.015002 |

These outcomes show sensitivity without identifying one universal bandwidth or a causal momentum explanation. Subperiod and volatility subsets are reported separately; noncontiguous regime subsets are descriptive rather than treated as contiguous bootstrap histories.

The 1980–2020 expanding/fixed comparison uses 24 features and intercept/CV. Expanding estimation gives R² −0.000282 and net Sharpe 0.532123; fixed estimation gives −0.025532 and −0.202267. The latter retains the initial 120 observations from 1930–1939, so it deliberately stresses stale estimation. Expanding sample size and each mode's HA benchmark differ; this is not a clean feature-count intervention.

The [2021–2025 extension](../artifacts/holdout2021/summary.csv) applies an additional inflation delay and evaluates 60 months. It is a later-period retrospective test, not untouched prospective evidence:

| Window | P | HA-relative R² | Net Sharpe | Same-window HA Sharpe |
|---:|---:|---:|---:|---:|
| 12 | 240 | −0.045910 | 0.432741 | 0.607874 |
| 60 | 600 | −0.026719 | 0.377151 | 0.641787 |
| 120 | 600 | −0.036394 | 0.578619 | 0.714326 |

These selected CV/intercept models underperform their benchmarks in point estimates. Some marginal paired intervals exclude zero; the short period, differing release assumption and broad search limit interpretation.

The [predictor-block placebo](../docs/placebo_protocol.md) pairs unchanged current return-training windows with much earlier contiguous predictor blocks, excluding the current response-training interval. Twenty donor paths use $N=12,P=240$, three feature seeds and 492 months, 1980–2020:

| Intercept | Rule | Aligned R² (%) | Null R² 5–95% range (%) | Aligned gross Sharpe | Null Sharpe 5–95% range |
|---|---|---:|---:|---:|---:|
| No | Fixed 1000 | 3.6603 | [3.3658, 3.6765] | 0.4098 | [−0.0049, 0.3169] |
| No | CV | 2.8012 | [−0.4515, 3.6988] | 0.1540 | [−0.0714, 0.3159] |
| Yes | Fixed 1000 | 0.0356 | [−0.0881, 0.0595] | 0.3985 | [0.3925, 0.4010] |
| Yes | CV | −0.7391 | [−6.5735, −0.5947] | 0.4065 | [0.2874, 0.4503] |

All aligned R² values lie inside these descriptive donor ranges. The no-intercept fixed-rule gross Sharpe exceeds its donor 95th percentile, a contrast that must not be suppressed. Donor regimes and cross-origin dependence differ, however, so this is not an exchangeability-based randomization test or formal alpha rejection.

![Historical regime diagnostics](figures/regime_robustness.png)

*Figure 11. Saved subperiod and volatility-regime comparisons; retrospective classifications do not identify causal regimes.*

## 20. Original findings and competing hypotheses

H1 receives controlled support: a larger nonlinear dictionary improves loss when the DGP contains recoverable nonlinear structure. Historical results offer smaller, specification-dependent gains, including close original-metric reproduction and selected matched-EDF improvements. They do not establish a robust economic advantage across the declared comparisons.

H2 is demonstrated mechanistically by post-interpolation recovery and zero-signal shrinkage. Falling error after a peak can mean reduced damage rather than recovered predictability. The distinction from risk consistency is essential.

H3 receives direct support as a sensitivity mechanism: intercepts alter limits, nominal dimension can coexist with EDF near one, aggregation changes Sharpe, and stale predictors can reproduce positive benchmark-relative R². This does not show every favorable source result is an artifact. The defensible contribution is to separate these mechanisms, preserving favorable as well as unfavorable evidence.

## 21. Limitations and incomplete work

The latest full Paper C text and authenticated final publisher supplements remain unavailable. Full 1,000-draw original-style sweeps are unexecuted. Three historical seeds give limited algorithmic precision, and a revised data vintage does not reconstruct publication-date information. Exact reproduction is consequently incomplete.

The historical sample is one dependent path with changing market structure. Tuning is chronological, but research questions and many comparisons are retrospective. Marginal bootstrap/HAC results do not resolve all selection or nonstationarity issues. Synthetic test-bank MCSEs omit redrawing that bank.

The cost model omits drifted holdings, financing, borrow, slippage, impact and capacity. Excess-only compounded wealth is a diagnostic rather than a funded total-return account. No stock-level extension or end-to-end neural-network experiment was executed.

Numerical validation and computation are reproducible, but timings are machine-specific. The recorded 12-by-12,000 SVD path median is approximately 4.8 ms without an intercept; the comparison workload includes four explicit fits and spectrum diagnostics, not a bare-factorization speed contest. Source and environment hashes, not code volume, define the replication boundary.

## 22. Conclusion

Model dimension affects prediction through approximation, spectral geometry and regularization. Beyond interpolation, more features can reduce noise amplification, yet a smaller correctly specified model can remain preferable. Strong ridge can also make a nominally vast model behave like a simple mean forecast.

In this aggregate-return study, close reproduction of selected published point metrics coexists with uncertain incremental value under matched historical-average and practical trading comparisons. Later-period and robustness evidence does not establish a stable nonlinear economic edge. Small favorable and unfavorable results remain visible rather than being forced into a universal conclusion.

The research answer is conditional: complexity creates genuine predictive value when additional representational functions recover stable signal under favorable estimation conditions. Establishing that condition in markets requires credible information dating, benchmark design, exposure control and independent validation. A double-descent curve alone cannot provide it.

## 23. References and reproduction evidence

- Kelly, Malamud and Zhou, [The Virtue of Complexity in Return Prediction](https://onlinelibrary.wiley.com/doi/full/10.1111/jofi.13298), Journal of Finance, 2024; [NBER version](https://www.nber.org/papers/w30217).
- Guo, Huang, Li and Yu, [(Mis)Understanding Benign Overfitting in Equity Return Prediction](https://arxiv.org/html/2608.23761v1), 2026 preprint.
- Buncic, [Simplified, version record](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5239006); [author-linked 2025 slides](https://drive.google.com/file/d/15GmTFjuDxVF23B6ETVAGmZmgOeNVx78P/view). Latest full text unreviewed.
- Bartlett, Long, Lugosi and Tsigler, [Benign Overfitting in Linear Regression](https://arxiv.org/html/1906.11300v2), 2020.
- Hastie, Montanari, Rosset and Tibshirani, [Surprises in High-Dimensional Ridgeless Least Squares Interpolation](https://www.stat.berkeley.edu/~ryantibs/papers/ridgeless.pdf).
- Rahimi and Recht, [Random Features for Large-Scale Kernel Machines](https://pages.cs.wisc.edu/~brecht/papers/07.rah.rec.nips.pdf), 2007.
- Newey and West, [Heteroskedasticity and Autocorrelation Consistent Covariance](https://www.nber.org/papers/t0055); Künsch, [Bootstrap for Stationary Observations](https://doi.org/10.1214/aos/1176347265).
- Lo, [The Statistics of Sharpe Ratios](https://alo.mit.edu/publications/page/18/), 2002; Goyal, [official equity-premium predictor source](https://sites.google.com/view/agoyal145).

Extended derivations appear in [theoretical foundations](../docs/theoretical_foundations.md); [synthetic results](../docs/synthetic_results.md) and the [reproduction protocol](../docs/reproduction_protocol.md) document exact conventions. Numerical tables are generated from the summary files under artifacts/synthetic_medium, historical_medium, historical_large_p, centering, edf_matched, holdout2021, placebo and robustness directories. Each has configuration and provenance manifests.

Core execution uses scripts/run_synthetic.py, scripts/run_financial.py and scripts/analyze_financial.py with the named JSON configurations. Specialized launchers are run_centering.py, run_edf_matched.py and run_placebo.py. The README supplies installation and complete commands; the evidence ledger maps claims to saved rows. Figures are independently generated from executed experiments. This report's existence does not mark the explicitly incomplete replication conditions as fulfilled.
