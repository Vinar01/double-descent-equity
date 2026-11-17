# Executed synthetic mechanism study: A1–A7

These are **synthetic results, not historical financial evidence**. The medium configuration ran successfully and saved 16,912 seed-level summary rows, including 65,536 individual chronological A7 forecasts. Twenty independent training seeds are used in A1–A6 and eight independent paths in A7. The small configuration also ran successfully. The full configuration is supplied but has not been executed.

The initial small run incorrectly marked positive-penalty rows near interpolation with the Gaussian ridgeless infinite-moment flag. Its original artifacts are preserved in `artifacts/synthetic_small_initial_diagnostic_flags/` with a known-issue note. The corrected small rerun has no positive-ridge divergence flags and exactly unchanged measured losses. The medium run used the corrected source from the start.

Reproduce the medium run from the repository root:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python3 scripts/run_synthetic.py --config configs/synthetic_medium.json --output artifacts/synthetic_medium
python3 -m pytest tests/test_synthetic.py -q
```

The implementation is [synthetic.py](../src/dd_equity/synthetic.py); the exact inputs are [synthetic_medium.json](../configs/synthetic_medium.json). Results are [raw.csv](../artifacts/synthetic_medium/raw.csv), [summary.csv](../artifacts/synthetic_medium/summary.csv), [bias_variance.csv](../artifacts/synthetic_medium/bias_variance.csv), and [temporal_predictions.csv.gz](../artifacts/synthetic_medium/temporal_predictions.csv.gz). The [manifest](../artifacts/synthetic_medium/manifest.json) records source hashes, Git state, package versions, timing, configuration, seeds, and artifact hashes. It records the working tree as dirty, so the commit hash alone is not a complete source identifier; use the saved source hashes as well.

## Experimental design and uncertainty

For A1–A6 a fixed independent test bank of 2,048 observations is shared across training seeds within each declared DGP. `test_mse` uses noisy responses; `excess_risk` uses the known conditional mean and therefore avoids irreducible test-response noise. `oracle_mse` records the realized test noise loss. `baseline_mse` is the test loss of the training-response mean; `null_mse` is that of zero. There is no hyperparameter optimization on the test bank: all configured penalties are reported as a prespecified grid.

The reported Monte Carlo standard error is the sample standard deviation of seed-level losses divided by the square root of seed count. It describes training/algorithm variability **conditional on the common test bank**. It omits uncertainty from drawing another finite test bank, and is not an economic confidence interval. At Gaussian ridgeless dimensions $P=N-1,N,N+1$, the expected noise risk is infinite. Near the threshold second moments can fail even where the mean is finite. Sample means and sample MCSEs there are descriptive, not reliable estimates of a finite-variance population mean. Medians and interquartile ranges are saved for this reason.

All estimators minimize $\|y-a\mathbf1-Xb\|^2/N+\lambda\|b\|^2$, with an unpenalized intercept only where specified. Zero penalty uses the numerical minimum-norm SVD solution; positive ridge uses spectral filters. `rank`, `edf`, `coef_norm`, and thin-design `condition` are saved for every static fit. A singular full $P\times P$ sample covariance at $P>N$ should not be confused with the condition number of the nonzero thin-design spectrum.

## A1: one nested DGP shows the full descent–peak–descent pattern

The ambient dimension is 256. All covariates are independent standard Gaussian; the first 16 coefficients are proportional to $j^{-1/2}$ and normalized to unit signal variance. One fixed signal is used across fitted dimensions. The fitted model observes only the first $P$ coordinates, so approximation error falls until the true support is included. Training sample sizes are 32 and 64; noise variances are 0.04, 0.25, and 1.0. The grid includes every $P=N-2,N-1,N,N+1,N+2$ as well as dimensions well below and above interpolation.

For $N=64$, noise variance 0.25, no intercept, and zero penalty:

| Fitted $P$ | Mean test MSE | Median test MSE | Interpretation |
|---:|---:|---:|---|
| 4 | 0.662102 | 0.655017 | Omitted signal dominates part of the error |
| 16 | 0.330151 | 0.329092 | Signal support included; relatively small estimation loss |
| 32 | 0.483905 | 0.460958 | Increasing estimation variance |
| 63 | 9.541966 | 7.544000 | Infinite expected Gaussian noise risk |
| 64 | 3035.055898 | 15.031020 | An extreme realized peak; expected risk is infinite |
| 65 | 22.232251 | 7.860846 | Infinite expected Gaussian noise risk |
| 128 | 1.038184 | 1.058491 | Second descent from the peak |
| 256 | 1.100449 | 1.107608 | Signal-projection bias prevents monotone improvement forever |

This is a genuine nested-model demonstration: the left descent is not created by regenerating a different coefficient vector for every $P$. It does **not** show that the largest model is best. The $P=16$ model is substantially better than the large ridgeless models in this configuration. Increasing noise also worsens large-model risk: at $N=64,P=128$, mean test MSE is 0.595010, 1.038184, and 2.593289 for the three noise variances. These comparisons concern the controlled DGP, not an equity-return process.

![Synthetic double descent](../reports/figures/double_descent.png)

## A2: regularization removes most of the interpolation instability

A2 uses the same training data, targets, and feature prefixes as A1, at positive penalties 0.001, 0.01, 0.1, and 1.0. At $N=P=64$, noise variance 0.25:

| $\lambda$ | Mean test MSE | Median test MSE | Mean EDF |
|---:|---:|---:|---:|
| 0 | 3035.055898 | 15.031020 | 64.000000 |
| 0.001 | 3.749218 | 3.405318 | 61.904218 |
| 0.01 | 1.487980 | 1.548003 | 57.786327 |
| 0.1 | 0.735803 | 0.732288 | 46.687742 |
| 1.0 | 0.757774 | 0.750001 | 24.535553 |

The zero-penalty mean has no finite population target here. The positive-penalty results illustrate finite regularization of small singular directions. The deterioration from 0.1 to 1.0 in this cell also shows that stronger shrinkage is not unconditionally better. The smallest test loss in a displayed grid is a descriptive diagnostic, not a validation-selected deployable rule.

## A3: covariance spectrum changes the outcome

A3 uses *matched, correctly specified DGPs per $P$* rather than a nested omitted-signal experiment. For each $P\in\{32,63,64,65,128,256\}$, covariances have eigenvalues 1, $j^{-0.6}$, or $\exp[-$j-1$/\max(2,P/20)]$. Signal is aligned with the first four eigendirections and normalized to predictive variance one; noise variance is 0.25. Absolute eigenvalue scale is retained, so a numeric ridge penalty is intentionally compared against the actual spectrum.

At $N=64,P=128$:

| Spectrum | Ridgeless mean test MSE (MCSE) | $\lambda=0.1$ mean test MSE (MCSE) |
|---|---:|---:|
| Flat | 1.017489 (0.025878) | 0.957772 (0.023098) |
| Slowly decaying | 0.556850 (0.015402) | 0.416541 (0.010691) |
| Rapidly decaying | 2.883667 (0.238859) | 0.316909 (0.007706) |

Rapid decay is favorable to regularized head-signal estimation here but harmful to ridgeless noise fitting. This is consistent with the need to distinguish signal compression from a broad tail suitable for interpolation. It is not a theorem that slow decay always helps.

The correlated-feature variant applies a fixed orthogonal rotation to the slow-spectrum design, including the coefficient vector and common draws. Its prediction losses equal the unrotated slow-spectrum losses to numerical precision. That is a useful rotation-invariance check, **not independent statistical evidence**: Euclidean minimum norm and ridge are invariant to orthogonal reparameterization.

For the flat $P=128$ case, exact expected clean excess risk is $1-64/128+0.25\times64/63=0.753968$. Its measured common-test-bank mean is 0.745910 (MCSE 0.024099), compatible with the analytic reference at this Monte Carlo scale. We do not interpret an approximate simulation match as proof of the theorem.

## A4: signal alignment is essential

A4 uses the same covariance designs and random draws as A3, but places signal in the final four eigendirections. Predictive signal variance remains one. Coefficient norm must therefore increase in low-variance directions; this is an intentional feature of the experiment, and the true coefficient norm is saved. The A3 high-alignment rows provide the paired comparison.

At $N=64,P=128$, mean test MSE is:

| Spectrum and alignment | Ridgeless | $\lambda=0.1$ |
|---|---:|---:|
| Slow, high | 0.556850 | 0.416541 |
| Slow, low | 1.385085 | 1.167910 |
| Rapid, high | 2.883667 | 0.316909 |
| Rapid, low | 13.858818 | 1.463058 |

The low-direction signal is substantially harder to recover. These controlled results show why a covariance-spectrum plot alone cannot establish benign overfitting: where the signal lives matters. They do not establish risk consistency as $N,P\to\infty$, because the executed experiment uses finite dimensions.

## A5: shrinking a zero-signal model is not extracting alpha

A5 generates independent standard Gaussian responses, so the true conditional mean is exactly zero. It compares zero and positive ridge, an unpenalized intercept, and no intercept. At $N=64,P=256$:

| Penalty | Intercept | Mean test MSE | Mean clean excess risk | Mean EDF |
|---:|:---:|---:|---:|---:|
| 0 | No | 1.309833 | 0.325013 | 64.000000 |
| 0 | Yes | 1.318500 | 0.335807 | 64.000000 |
| 1000 | No | 0.988833 | 0.000004 | 0.253955 |
| 1000 | Yes | 1.002237 | 0.013787 | 1.250032 |

The realized oracle zero-forecast MSE on this bank is 0.988856. The strongly shrunk no-intercept result is slightly below that noisy sample loss, but its clean excess risk remains positive; this is finite-bank noise, not a violation of optimality of the true conditional mean. With an intercept, strong ridge tends toward the training average, whose measured test MSE is 1.002258. The extra mean-estimation noise explains the remaining clean error.

## A6: additional nonlinear approximation can help when nonlinear signal exists

Five independent Gaussian inputs generate

\[
f(g)=\sqrt2\sin(1.5g_1)+\frac{0.75}{\sqrt2}(g_2^2-1)+0.5g_1g_3,
\qquad y=f(g)+\varepsilon,\quad\varepsilon\sim N(0,0.25).
\]

The information set and DGP are fixed across $P$. Compare a linear model with a paired sine/cosine RFF map; projections are fixed within each seed and nested across dimensions. The map uses bandwidth multiplier one and normalization $1/\sqrt{P/2}$. All models include an unpenalized intercept. The training size is 64.

For the *same prespecified* $\lambda=0.01$, linear mean test MSE is 1.743147. RFF mean MSE is 1.743337 at $P=32$, 1.555340 at 64, 1.383860 at 128, and 1.292180 at 256. For $P=256$, the paired seed-level RFF-minus-linear difference is −0.450966 with Monte Carlo SE 0.025868, conditional on this test bank. This comparison was computed directly from matching seed rows; it is not a historical significance test or a search-adjusted inference.

Ridgeless RFF also exhibits instability: mean test MSE is 107.416046 at $P=64$, 2.211082 at 128, and 1.518667 at 256. At $\lambda=0.1$, the gain relative to the corresponding linear model is much smaller (1.698700 versus 1.713409 at $P=256$). Representation and regularization interact. The existence of known nonlinear signal in a simulation does not establish that aggregate equity predictors contain the same structure.

## A7: nonstationarity degrades otherwise favorable learning

Generate 192 synthetic observation pairs, use rolling windows of 64 outcomes, and forecast all 128 subsequent targets on each of eight paths. Here `X[j]` denotes the predetermined predictor $g_{j-1}$, paired with response $y_j$; it is available at forecast origin $j-1$. Training pairs end at $j-1$, and forecast target is $j$. This indexing convention is explicit because these are generated data, not release-dated financial predictors.

The stationary coefficient has four nonzero entries proportional to $(1,-0.6,0.4,0.2)$, normalized to signal variance one. Alternatives reverse its sign halfway through, gradually rotate signal from the first four into the next four coordinates, or triple noise standard deviation halfway through. Base noise SD is 0.5. Fitted dimensions are 4, 16, 64, and 128; penalties are 0, 0.01, 0.1, and 1.0. All weights are trained exclusively on earlier response pairs.

For $P=16,\lambda=0.1$:

| Regime | Mean OOS MSE | MCSE across paths | Mean rolling-average baseline MSE |
|---|---:|---:|---:|
| Stationary | 0.335873 | 0.012385 | 1.312660 |
| Coefficient break | 1.133600 | 0.039111 | 1.333311 |
| Gradual rotation | 0.602294 | 0.019894 | 1.310341 |
| Volatility shift | 2.131490 | 0.120346 | 2.831167 |

Regime changes increase loss despite a known linear signal. The volatility case also increases irreducible noise; compare its saved clean risk and oracle loss before attributing the entire deterioration to estimator failure. These eight-path Monte Carlo errors describe the simulated path distribution. They are not a block bootstrap or a confidence interval from historical returns. The full per-date artifact permits inspecting adaptation around each change rather than relying only on averages.

## Bias–variance and computational verification

Static seed predictions are accumulated on the same clean bank. For each configuration,

\[
\overline{(\hat f-f_*)^2}
=(\overline{\hat f}-f_*)^2+
\overline{(\hat f-\overline{\hat f})^2}
\]

holds exactly as a finite-ensemble identity, using variance divisor $S$. The largest absolute saved residual is $2.273737\times10^{-13}$. An unbiased divisor $S-1$ variance is also saved, but does not give this exact finite-ensemble decomposition without a correction. The split includes random training draws; A6 also includes random hidden projections. It does not isolate representation randomness from training randomness into separate components.

![Empirical bias–variance decomposition](../reports/figures/bias_variance.png)

The eight synthetic mechanism tests passed: exact isotropic reference, threshold grid, matched predictive signal strength, noiseless coefficient recovery, interpolation, deterministic nonlinear signal, declared temporal regimes, fixed-bank decomposition, and zero-signal strong-shrinkage behavior (some tests combine related assertions). All measured training losses, test losses, clean risks, coefficient norms, and EDF values are finite; infinite theoretical expectations are deliberately retained as mathematical diagnostics. Every saved temporal row has `training_end < target_time`.

The medium phase timers were approximately 1.64 s for A1/A2, 0.69 s for A3/A4, 0.17 s for A5, 0.83 s for A6, and 7.21 s for A7 on this recorded environment, excluding some serialization overhead. These timings are a measured workload example, not a cross-machine benchmark or proof of full-scale scalability. Thread limits and package versions must be matched for a useful performance comparison.

The strongest supported conclusion is conditional: more features can reduce interpolation instability or approximation error, but that does not make the largest model optimal. Shrinkage, covariance geometry, signal alignment, and stationarity materially change the result. The executed synthetic study validates these mechanisms; incremental financial value must be assessed separately on chronological historical forecasts.
