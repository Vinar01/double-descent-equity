# Computational Learning Theory presentation: 15 slides, 14 minutes

Title: **Double Descent and Benign Overfitting in Equity Return Prediction: When Does Model Complexity Create Genuine Predictive Value?**

The numerical statements below were checked against executed synthetic and historical summaries on 18 November 2026. All figures depict this project's runs; A/B/C findings are explicitly labeled published claims. The financial work is aggregate market timing, not stock-level cross-sectional alpha. Paper C's latest full text remains inaccessible; its accessible author slides support the methodological comparison, with that limitation stated on slide 11.

The 15-slide sequence totals approximately 14 minutes; allow 1 minute for transitions or shorten slides 12–14 for a 12-minute slot. “Intuitive” notes are a complete undergraduate explanation; “graduate” notes add conditional mathematical detail. The graduate version should be used selectively rather than reading every equation aloud.

## 1. The paradox and the question — 40 seconds

**Visual:** Plot excerpt from [double_descent.png](../reports/figures/double_descent.png). Mark N training points and the actual fitted feature dimension P.

**On slide:** Can a model fit every noisy training observation and still predict? Does that imply investable alpha?

**Intuitive notes:** Fitting yesterday perfectly is easy with enough knobs. The surprise is that the rule for choosing among many perfect fits can matter more than the number of knobs. We test this first in known synthetic worlds, then in a noisy market-return series.

**Graduate notes:** State the four different estimands: interpolation residual, population excess prediction risk, effective model dimension, and incremental economic performance. The project does not treat success on one as proof of the others.

**Likely question:** “Is this a stock-selection strategy?” Answer: No. It predicts one monthly aggregate market excess return and varies market exposure.

## 2. Bias–variance still holds — 50 seconds

**On slide:** At a fixed test x, \(\mathbb E[(Y-\hat f_D(x))^2\mid x]=(\mathbb E_D\hat f_D(x)-f_*(x))^2+\mathrm{Var}_D(\hat f_D(x))+\sigma^2(x)\).

**Visual:** [bias_variance.png](../reports/figures/bias_variance.png), an executed finite-Monte-Carlo decomposition on the underparameterized branch. The plotted clean risk excludes irreducible noise.

**Intuitive notes:** Repeatedly train on new samples. Predictions can miss systematically or vary widely; neither source disappears from the accounting. A U shape is a statement about how these components change with a model family, not an identity forced by the decomposition.

**Graduate notes:** Assume squared loss, finite second moments, \(f_*(x)=E[Y\mid X=x]\), zero conditional noise mean and a test observation independent of training conditional on x. Cross terms vanish under these conditions. Time dependence later complicates this independence.

**Likely question:** “Does double descent contradict the formula?” Answer: No; variance need not increase monotonically with nominal P under a changing estimator geometry.

## 3. What changes at interpolation — 55 seconds

**On slide:** \(y=X\beta_*+\epsilon\); \(\gamma=P/N\); interpolation requires \(\operatorname{rank}(X)=N\), not merely \(P>N\).

**Visual:** Row-space/null-space sketch and the near-\(\gamma=1\) portion of the generated risk curve.

**Intuitive notes:** With fewer independent constraints than coefficients, many settings of the coefficients fit the data. Near the boundary, the system can be almost singular: small data noise becomes a huge change in coefficients.

**Graduate notes:** If full row rank holds and P>N, solutions are \(\hat\beta=X^+y+v\), \(v\in\ker X\). Rank-deficient or centered designs move the effective boundary. An unpenalized intercept leaves at most N−1 centered response directions for slopes.

**Likely question:** “What if columns repeat?” Answer: Parameter count grows but rank does not; the naive P=N threshold is then misleading.

## 4. Why the second descent can happen — 55 seconds

**Visual:** [double_descent.png](../reports/figures/double_descent.png), including seed uncertainty and training error.

**On slide:** In an IID isotropic well-specified proportional limit, for \(\gamma>1\), excess risk is \(\|\beta_*\|^2(1-1/\gamma)+\sigma^2/(\gamma-1)\).

**Intuitive notes:** Just after interpolation, noise gets amplified. Farther beyond it, the minimum-norm rule can spread the fit across more directions and reduce that amplification. Lost signal can still remain, so lower risk is not automatically the best attainable risk.

**Graduate notes:** Separate the null-space bias from variance. The expression is conditional on its isotropic asymptotic assumptions and a controlled signal norm. Finite N peaks can be unstable and very skewed; the observed plot is a Monte Carlo estimate, not an exact theorem curve.

**Likely question:** “Must risk keep falling?” Answer: No. Spectrum, signal alignment, nonlinear approximation and changing DGP can reverse the pattern.

## 5. Minimum norm is a selection rule — 55 seconds

**On slide:** \(X=USV'\); \(X^+y=VS^+U'y\); full-row-rank form \(X' (XX')^{-1}y\).

**Visual:** Affine solution set with the closest point to the origin highlighted.

**Intuitive notes:** Every point on the solution set explains training data equally well. Minimum norm picks the closest point to zero, adding no unnecessary component invisible to training data.

**Graduate notes:** Orthogonality of row space and null space gives \(\|X^+y+v\|^2=\|X^+y\|^2+\|v\|^2\). Thus the minimum is unique. Compute with SVD, not explicit inverses, and acknowledge numerical rank tolerance.

**Likely question:** “Is minimum norm optimal?” Answer: It is optimal only for the stated norm-minimization problem; predictive optimality needs assumptions about signal and covariance.

## 6. Benign overfitting needs favorable geometry — 60 seconds

**On slide:** Interpolation + small excess risk; covariance eigenvalues, signal alignment, effective rank and noise determine whether fitting noise is benign.

**Visual:** [covariance_spectra.png](../reports/figures/covariance_spectra.png) and [signal_alignment.png](../reports/figures/signal_alignment.png). Explain that these matched-DGP comparisons normalize signal variance and change the DGP across P; they do not alone identify a fixed-DGP complexity intervention.

**Intuitive notes:** A model can use many weak directions to absorb noise while preserving the directions that predict. If the useful signal lives in fragile directions, the same procedure can fail.

**Graduate notes:** Discuss the head/tail decomposition of the covariance spectrum: many sufficiently small directions can distribute variance, while useful signal must avoid excessive discarded bias. Rapid eigenvalue decay alone is not a universal sufficient condition; dimension, tail effective rank and alignment interact. “Benign” means a precise risk property, not a synonym for P>N.

**Likely question:** “What if all eigenvalues are equal?” Answer: Use the isotropic risk formula; a second descent can occur while asymptotic signal bias persists.

## 7. Ridge changes the filter — 55 seconds

**On slide:** \(\min_\beta N^{-1}\|y-X\beta\|^2+z\|\beta\|^2\); \(\hat\beta=V\operatorname{diag}(s_j/(s_j^2+Nz))U'y\).

**Visual:** Singular-value shrinkage filters for several positive z and the zero-penalty limit.

**Intuitive notes:** Ridge places a brake on coefficients most vulnerable to unstable inversion. This adds bias but can greatly reduce variance near interpolation.

**Graduate notes:** Normalization matters: unnormalized penalty \(\lambda=Nz\). Zero penalty is a pseudoinverse limit, with finite-rank caveats. With an intercept, center using training data and restore its mean; shrinking the intercept is a different estimator.

**Likely question:** “Why not choose z using test Sharpe?” Answer: That uses future evaluation outcomes; our selection occurs inside the historical training window.

## 8. 12,000 features may have small EDF — 55 seconds

**Visual:** [effective_complexity.png](../reports/figures/effective_complexity.png).

**On slide:** \(\mathrm{EDF}=1+\sum_j s_j^2/(s_j^2+Nz)\) with an unpenalized intercept; omit the 1 otherwise.

**Intuitive notes:** Nominal size counts the knobs. EDF measures how much the fitted values can respond to training outcomes after shrinkage. A large model with its brakes fully engaged can act almost like a mean-only forecast.

**Graduate notes:** EDF is the trace of the training smoother conditional on the design and the selected penalty. It does not include the entire search/tuning cost. For centered rank r, EDF tends to 1+r≤N as z→0 and 1 as z→∞.

**Measured evidence:** The separate historical P=12,000,N=12 run at z=1e9 with an intercept had mean total EDF **1.000011** and forecasts essentially equal to HA. The medium figure uses P≤600; cite the 12,000-feature numerical result separately from [historical_large_p/summary.csv](../artifacts/historical_large_p/summary.csv), row `window=12, model=rff, p=12000, intercept=True, penalty=1000000000, period=all`.

**Likely question:** “Can EDF prove good generalization?” Answer: No; it is a useful complexity diagnostic, not a distribution-free risk guarantee.

## 9. Fixed random features create nonlinear capacity — 55 seconds

**On slide:** \(\phi_P(x)=\sqrt{2/P}[\sin(\omega_1'x),\cos(\omega_1'x),\ldots]\); for Gaussian frequencies, \(E[\cos(\omega'(x-x'))]\) is a Gaussian kernel.

**Visual:** Raw 15-dimensional input → fixed Gaussian projections → sine/cosine → trained linear output.

**Intuitive notes:** The first layer creates many fixed nonlinear views of the same information. Only the output coefficients are trained. More views can approximate richer functions; they cannot add information absent from the inputs.

**Graduate notes:** Bochner's representation gives the shift-invariant kernel expectation; Monte Carlo inner products approximate it. Bandwidth2 is the empirical setting; later training-column standardization changes the kernel geometry. This is a fixed-hidden-weight network, not a general trained deep network.

**Likely question:** “Does the global scaling matter?” Answer: It changes ridge unless accounted for; exact per-column standardization cancels a common scale, subject to numerical safeguards.

## 10. The financial forecasting experiment — 55 seconds

**On slide:** Origin \(G_t\) → estimate with prior N pairs → predict \(y_{t+1}\) → allocate; N=12,60,120. Current Goyal vintage truncated at 2020;14 GW variables plus most recent market excess return.

**Visual:** Chronological timeline; explicitly show the target's volatility estimate uses previous12 returns. Link [reproduction_protocol.md](reproduction_protocol.md).

**Intuitive notes:** Every prediction is made from information available before its target. Historical average and linear ridge receive the same training dates. Financial returns are weak signals, dependent and changing, so simulation guarantees do not transfer automatically.

**Graduate notes:** Predictor expanding standard deviations, RF training-only standard deviations and inner temporal validation are separate transformations. Data-vintage and publication-lag limitations remain even when array alignment is correct.

**Likely question:** “Is the sample truly point in time?” Answer: No. Current historical data and a lag sensitivity are audited; full revision vintages are unavailable.

## 11. Why the papers disagree — 65 seconds

**Visual:** Three compact columns labeled A/B/C and [intercept_aggregation.png](../reports/figures/intercept_aggregation.png).

**On slide:** A: complexity under conditional theory and market timing evidence. B: risk, EDF, tuned ridge and historical mean. C: intercept and aggregation criticism; latest full paper access incomplete.

**Intuitive notes:** Changing whether the mean is freely estimated changes the benchmark. Averaging100 strategy Sharpe ratios answers a different question from trading the average of 100 forecasts. We implement both so a result cannot hide behind an ambiguous metric.

**Graduate notes:** A's theorem needs a fixed nested signal model, spectral mixing and trace conditions; its empirical \(R^2\) uses centered error variance. B's HA-relative comparison and C's ensemble comparison are different estimands. Their conclusions are neither automatically contradictory nor settled in advance.

**Likely question:** “Which paper is right?” Answer: Identify the claim, assumptions, data vintage and estimator first; then state the independently measured evidence with uncertainty.

## 12. Our synthetic evidence — 55 seconds

**Visual:** [double_descent.png](../reports/figures/double_descent.png) and one executed controlled ablation.

**On slide:** Fixed ambient isotropic DGP; N=64, signal support 16, signal variance 1, noise variance 0.25; 20 training draws and a common independent test bank of 2048. Ridgeless median test MSE:

| P | 16 | 64 | 128 | 256 |
|---|---:|---:|---:|---:|
| Median test MSE | 0.329 | 15.031 | 1.058 | 1.108 |

Source: [synthetic_medium/summary.csv](../artifacts/synthetic_medium/summary.csv), `experiment=A1, scenario=nested_signal_noise_0.25, n=64, lam=0`; [manifest](../artifacts/synthetic_medium/manifest.json).

**Intuitive notes:** Training error is effectively zero at P=64 and beyond. Test error recovers after interpolation, yet the larger model remains worse than the simpler correctly specified P=16 model. At P=64, z=0.1 reduces median test MSE to 0.732. Thus second descent and a benefit from ridge coexist. These are synthetic results, not market evidence.

**Graduate notes:** Hold signal norm/noise and sample regime fixed when interpreting a P intervention. Near P=N the relevant Gaussian inverse-Wishart risk expectation can diverge: the finite 20-draw mean at P=64 is not a precise estimate of a finite population expectation. The plot therefore displays median and IQR, not a confidence band for the mean. Monte Carlo training-sample dispersion and historical block-bootstrap uncertainty answer different questions.

**Likely question:** “Is the curve robust?” Answer: Cite executed seeds and ablations; unexecuted large sweeps remain open rather than claimed.

## 13. Our historical evidence — 65 seconds

**Visual:** [financial_benchmarks.png](../reports/figures/financial_benchmarks.png) and [intercept_aggregation.png](../reports/figures/intercept_aggregation.png).

**On slide:** Current Goyal 2025 vintage truncated at 2020; P=600 RFF, unpenalized intercept, chronological validation; three RF draws 11, 29, 47. Each window has its own start date. Practical raw exposures use the documented cap and 10 bp turnover cost.

| N / OOS dates | HA-relative SSE R² | Net Sharpe | Net Sharpe minus HA | 95% block interval for difference |
|---|---:|---:|---:|---|
| 12 / 1931–2020|−0.424%|0.449|+0.042|[−0.003,0.109]|
| 60 / 1935–2020|+0.274%|0.409|−0.018|[−0.117,0.070]|
| 120 / 1940–2020|+0.104%|0.548|−0.032|[−0.133,0.056]|

Source: [historical_medium/summary.csv](../artifacts/historical_medium/summary.csv), `model=rff, p=600, intercept=True, penalty=cv, period=all, cost_bps=10`; [manifest](../artifacts/historical_medium/manifest.json). Intervals use 499 moving-block draws, block 12, and are exploratory marginal intervals.

**Intuitive notes:** The models have positive realized Sharpe, but the incremental net differences are small relative to uncertainty and all three displayed intervals include zero. These runs do not establish a universal absence of predictive value. They show why one favorable metric or window is insufficient to defend a broad complexity claim.

**Graduate notes:** For N=120, the standardized loss improvement is 0.001231 with 95% block interval [−0.014255,0.014731]. For N=12, gross paper-scale alpha controlling for market and HA has HAC t≈2.20, while the capped/costed raw-return counterpart is≈1.95; these are exploratory, unadjusted tests after several searched configurations. Different economic estimands can therefore yield different evidence. A reduced three-draw RF grid is a methodological reproduction, not an exact numerical replication of the published 1,000-draw curve.

**Likely question:** “Did you reproduce the paper exactly?” Answer: No; state executed scope and the specific vintage/grid/draw/tuning differences. Refer to the evidence ledger rather than implying full replication.

## 14. Prediction loss and economics differ — 55 seconds

**On slide:** MSE depends on calibration; gross Sharpe ignores a common positive scale. Portfolio exposure, costs and benchmarks must still be specified.

**Visual:** Two toy forecast scalings beside measured gross/net performance; label the toy example explanatory.

**Intuitive notes:** Doubling every bet doubles gross mean and volatility, leaving Sharpe unchanged while possibly worsening forecast error. Once leverage caps, financing and trading costs enter, scale is economically consequential.

**Graduate notes:** Original gross product \(\hat f_t y_{t+1}\) embeds volatility exposure. Our practical raw weight is clipped \(\hat f/(3\sigma)\), with turnover costs. Excess-only wealth excludes the cash leg. HAC and blocks address some temporal dependence but do not prove full stationarity or eliminate selection bias.

**Likely question:** “Does positive Sharpe demonstrate alpha?” Answer: No; compare with market/HA/trend exposures and net performance under shared constraints.

## 15. Conditional conclusion and falsification — 45 seconds

**On slide:** Complexity can improve approximation; interpolation is not sufficient; shrinkage and the mean can dominate; economic value requires an incremental benchmark test.

**Visual:** Four boxes: mechanism → assumptions → measured evidence → remaining uncertainty.

**Intuitive notes:** Our controlled DGP exhibits clear recovery beyond interpolation without superiority to the simpler correctly specified model. The historical 12,000-feature strong-shrinkage model behaves almost like HA, while the P=600 temporally tuned comparisons leave incremental net value uncertain. This is conditional evidence about mechanisms and one historical setting, not a verdict against nonlinear forecasting everywhere.

**Graduate notes:** Give one falsifier for each explanation: nonlinear signal helps beyond linear/HA under matched tuning; null data recreating the pattern weakens a structural-alpha explanation; intercept/aggregation robustness undermines a pure implementation-artifact explanation. No single finite market sample proves complexity universally beneficial or useless.

**Likely question:** “What would you do next?” Answer: Improve Monte Carlo precision, obtain matched vintage/complete C text, preregister a prospective test, then consider other markets. Optional stock-level or neural-network extensions come after the core evidence.

## Delivery checklist

- Read actual values from the current [results.md](results.md) and [reproduction_results.md](reproduction_results.md), cross-checking figure dates and manifests before presenting.
- Keep source claims labeled; never place a paper's Sharpe beside an independent estimate without explaining sample and metric differences.
- If a linked figure or experiment is missing, mark it incomplete and present the theory/protocol rather than inventing a result.
- For a 12-minute talk, shorten slides 6, 9, 11 and 14; keep slides 5, 8, 10 and 13, which establish mathematical and empirical defensibility.
- Use [viva_questions.md](viva_questions.md), [theoretical_foundations.md](theoretical_foundations.md) and [paper_comparison.md](paper_comparison.md) as backup material. All prediction models remain fixed-hidden-weight random features plus linear outputs; avoid implying trained deep networks.
