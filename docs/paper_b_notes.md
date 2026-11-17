# Paper B: reading notes and independent checks

Source: Guo, Huang, Li, and Yu (2026), [(Mis)Understanding Benign Overfitting in Equity Return Prediction, v1](https://arxiv.org/html/2608.23761v1). The full main text and Appendices A–C were read. These are literature and code-inspection notes; they are not independently reproduced financial performance results. Repository commit, access, and licensing details appear in [source_audit.md](source_audit.md).

## What the paper tests

The paper separates a declining post-interpolation prediction-risk curve from incremental market-timing skill. Its empirical comparison uses Gaussian random Fourier features, ridge/ridgeless fits, a correctly handled intercept, and the same rolling-window historical-average forecast. Its reported results support a zero-slope explanation: heavily regularized forecasts behave like the mean, and apparent market alpha weakens after controlling for the historical-average managed strategy. This is evidence about its information set and protocol, not proof that equity returns are universally unpredictable.

## Estimator and prediction-risk definition

With `S` denoting a training RFF design, `y` the aligned next-month excess returns, and `N` the window length, the ridge objective is

\[
\min_{a,b}\;N^{-1}\|y-a\mathbf1-Sb\|^2+z\|b\|^2.
\]

The intercept is unpenalized. Define `Sc=S−1 mean(S)` and `yc=y−mean(y)`. The implementation can solve for the slopes on centered data, then predict

\[
\hat y_{new}=\bar y+(s_{new}-\bar s)'\hat b_z,
\qquad \lambda_{\mathrm{sum\;SSE}}=Nz.
\]

Every centering/scaling quantity must come from the current training fold, including the inner validation folds. The limit `z→∞` gives the training mean. The ridgeless limit gives a minimum-norm least-squares solution; interpolation requires sufficient rank, not just `P>N`.

The paper defines prediction error as conditional future squared outcome error, including irreducible noise. Its comparison with a model-error expression must therefore add `σ²` to the latter. In the project's experiments, report both forecast MSE and excess risk where the synthetic DGP identifies the noise floor.

## Protocol extracted from full text and official code

| Item | Paper/code setting |
|---|---|
| Unit | Aggregate US market excess-return prediction, monthly |
| Raw aligned target dates | January 1927–December 2020 in B's `GYdata.mat` |
| Predictor set | dfy, infl, svar, de, lty, tms, tbl, dfr, dp, dy, ltr, ep, b/m, ntis, plus one lag of excess market return |
| Return transform | Divide the current target by square root of the previous 12 targets' mean squared returns |
| Predictor transform | Divide by expanding sample standard deviation; do not initially demean the low-dimensional predictor vector |
| Initialization | Drop the first 36 aligned observations after normalization |
| RFF map | Paired cosine/sine projections with Gaussian weights and bandwidth 2; weights fixed across time within a seed |
| Rolling windows | 12, 60, 120 months |
| Main RFF count | 12,000 actual sine/cosine columns |
| Fixed-grid code | 100 rounded log-spaced nominal dimensions from 2 to 12,000; actual dimension is twice the number of complete projection pairs |
| Feature preprocessing | Training-window sample standard deviation with `1e-6` added; centering according to specification |
| Demeaning variants | Both X/Y, neither, and X only; only both corresponds to a restored unpenalized intercept |
| Fixed-penalty driver | `0,1,10,100,1000,10000,1e9` in mean-SSE normalization |
| Inner tuning | Last observation of the outer training window validates a fit to its preceding `N−1` observations; refit the selected setting on all N |
| CV penalty grid | 100 log-spaced values from `1e-9` to `1e9` |
| Randomness | 100 independent weight seeds, numbered 1–100 |
| Aggregation | Average forecasts before computing ensemble forecast/strategy statistics |
| Historical forecast | Mean of the same trailing N standardized returns |
| Subperiods | Pre-1975, 1975–2020, and full usable test sample |
| Earliest OOS dates | 1931, 1935, 1940 for N=12,60,120 respectively |
| Main inference | CAPM alpha and alpha controlling for historical-average managed returns, with Newey–West lag 4 |

The 14 raw predictor transformations are `dfy=BAA−AAA`, `dfr=corpr−ltr`, `tms=lty−tbl`, `dp=log(D12)−log(Index)`, `dy=log(D12)−log(previous Index)`, `ep=log(E12)−log(Index)`, `de=log(D12)−log(E12)`, and direct `infl,svar,lty,tbl,ltr,b/m,ntis`. A complete forecast row must use prior-origin predictors and a subsequent target. Inflation's publication delay requires the explicit additional check described in the source audit.

For financial evaluation, retain raw-return prediction loss, standardized-target loss, and actual exposure definitions separately. A product of a standardized forecast and standardized realized return embeds a volatility adjustment; it is not automatically the cash return of a feasible investment rule. The table scripts' turnover charge is a further code/manuscript difference.

## Mathematical and inference caveats verified independently

**Rank-correct EDF.** For singular values `s_j` of a centered design,

\[
df_{slopes}(z)=\sum_{j=1}^{r}\frac{s_j^2}{s_j^2+Nz},
\qquad df_{total}=1+df_{slopes},\quad r=\operatorname{rank}(S_c)\le N-1.
\]

Hence the ridgeless limit is `1+r≤N`, not universally `P+1` as the prose following equation (11) states. `P+1` needs full column rank with enough observations. With `z→∞`, total EDF tends to one. B's source helper returns slope EDF even under intercept specifications; do not compare its number directly to total EDF without adding one.

**Isotropic nonzero-signal formula.** Under the conventional IID isotropic, correctly specified linear model, the overparameterized minimum-norm model error is

\[
\|\beta_\star\|^2(1-1/\gamma)+\sigma^2/(\gamma-1),\quad\gamma>1.
\]

The first term is the squared component in the unidentified null space, and the second is noise amplification. This agrees with Theorem 1 of [Hastie et al. (2022), author manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC9481183/). B's discussion after its CV theorem instead prints `||β||² γ/(γ−1)` as bias; that appears inconsistent with the cited isotropic result. Both bias expressions vanish at β=0, so this does not by itself invalidate B's zero-signal illustration. Total prediction error adds `σ²`.

**Historical mean versus known population mean.** Under `y=μ+ε` and no signal, the population conditional mean μ is the oracle forecast. The sample historical mean estimates μ and has finite-sample estimation error; with IID noise its MSE is `σ²(1+1/N)`, not exactly `σ²`. The asymptotic theorem's noise floor does not eliminate this cost in a 12-observation window.

**Scope of CV theorem.** Appendix A assumes independent innovations/design structure, moment bounds, bounded covariance eigenvalues, bounded signal norm, and proportional high-dimensional asymptotics. Uniformity is stated on compact finite penalty intervals. It does not by itself prove consistency for a candidate penalty tending to infinity, or for the empirically used one-point chronological holdout with N=12 and dependent persistent financial predictors. The theorem's LOOCV/GCV analysis and the empirical rolling holdout are distinct. The intercept-aware LOOCV leverage must also include the intercept contribution; held-out preprocessing must be recomputed rather than borrow held-out means.

**Bootstrap interpretation.** The text uses 100 predictor-block randomizations with returns fixed, rerunning fits and tuning. The available function samples a contiguous predictor block of length N separately at each origin and tests using the feature immediately following that block. This is a null simulation using the historical predictor distribution, not an investable forecasting procedure. It preserves local dependence inside blocks, not all dependence across concatenated boundaries. Its validity needs a defensible stationarity/null argument. Pooling distributions across window sizes is not automatically a familywise maximum-statistic correction for selecting the best window.

**No proof of universal absence.** Failure to reject zero slope does not prove zero slope. Ensemble Sharpe differs from average individual Sharpe; a weak single-seed result can still ensemble well. Benchmark correlation alone is insufficient to prove spanning. The project should compare paired loss differences, controlled alpha, confidence intervals, realized exposures, turnover, and both aggregation rules before concluding which explanation survives.
