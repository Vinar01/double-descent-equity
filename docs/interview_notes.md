# Quantitative research interview notes

The work studies **aggregate US market-return forecasting and market timing**. It is not a stock-level cross-sectional alpha backtest. The historical runs use an official revised 2025 Goyal workbook truncated at December 2020, three feature seeds, and independently implemented methodology. They are reduced methodological reproductions, not exact recovery of every published result. Paper C's latest full text remains inaccessible; its available critique is documented with that limitation in the [source audit](source_audit.md).

## A concise answer to “Tell me about the project”

“I investigated whether increasing model dimension beyond interpolation extracts predictive information or merely changes noise fitting and shrinkage. I derived and tested minimum-norm and ridge estimators, then ran controlled simulations and chronological aggregate-return forecasts. The simulations show both a genuine second descent and cases where smaller or regularized models remain better. In the historical study, a selected high-dimensional model had a small forecast improvement, but its economic improvement over a historical-average strategy was uncertain. A separate 12,000-feature ablation showed that strong ridge with an intercept can behave almost exactly like that simple benchmark. The main lesson is to identify the mechanism and benchmark before calling a complex model's performance alpha.”

Follow this answer with one concrete comparison and its limits, rather than presenting the literature's findings as personal results.

## Evidence to use in a technical follow-up

| Question | Executed evidence | Interpretation |
|---|---|---|
| Did double descent actually occur? | Synthetic $N=64$, noise variance 0.25: ridgeless test-MSE means $P=4:0.662102$, $P=16:0.330151$, $P=64:3035.055898$, $P=128:1.038184$ | Known nested signal produces initial descent, interpolation instability, and second descent. The threshold mean has infinite population expectation; its median is 15.031020. The largest model is not best. |
| Can nonlinear approximation add information? | Same nonlinear DGP, fixed $\lambda=0.01$: RFF $P=256$ MSE 1.292180 versus linear 1.743147; paired difference −0.450966, MCSE 0.025868 across 20 training/feature seeds | A controlled positive mechanism result conditional on one independent test bank. This does not establish nonlinear financial signal. |
| Does a high-dimensional financial model improve forecast loss? | Medium run, rolling $N=120,P=600$, intercept, chronological CV: 1940–2020 HA-relative $R^2=0.001039$, loss improvement 0.001231, block-bootstrap interval [−0.014255, 0.014731] | A small point estimate with substantial uncertainty; this comparison does not establish incremental predictive value. |
| Does the same financial model improve net timing Sharpe? | Same dates, practical rule, 10 bp turnover cost: model 0.547693 versus HA 0.579636; difference −0.031943, interval [−0.133090, 0.055877] | Forecast and economic comparisons differ. The interval includes both positive and negative incremental Sharpe. |
| Does a retrospective later period change the point estimate? | 2001–2020, same model: HA-relative $R^2=0.011326$; loss improvement interval [−0.019327, 0.040651]; net Sharpe difference 0.058300 with interval [−0.239010, 0.291964] | Point estimates can change across regimes, but these intervals remain inconclusive. This is a retrospective holdout, not a prospective untouched test. |
| Can 12,000 nominal features behave like one parameter? | Large-P run, rolling $N=12,P=12{,}000$, intercept, $\lambda=10^9$, 1931–2020: mean EDF 1.000011, HA-relative $R^2=1.602082\times10^{-8}$, forecast correlation with HA effectively one | The intercept survives while slopes vanish; nominal dimension substantially overstates fitted response sensitivity. This selected ablation is a shrinkage mechanism, not a full original-paper replication. |

Synthetic values are from [the medium seed-level results](../artifacts/synthetic_medium/raw.csv) and [summary](../artifacts/synthetic_medium/summary.csv). Historical values are exact row selections from [historical_medium/summary.csv](../artifacts/historical_medium/summary.csv) and [historical_large_p/summary.csv](../artifacts/historical_large_p/summary.csv): use the window, P, intercept, penalty, period and cost in the table to identify each row. Historical summary Sharpe is based on the averaged forecast strategy; it is separately distinguished from average seed Sharpe. The displayed intervals use 499 moving-block draws with block length 12; they are marginal exploratory intervals, not a simultaneous discovery guarantee over all configurations. [The reproduction protocol](reproduction_protocol.md) gives the exact loss, exposure and cost conventions.

## Why a quantitative researcher should care

Financial predictors can have weak conditional-mean information relative to return noise. A model that fits the observed path well may primarily estimate noise; choosing its bandwidth, penalty, seed and benchmark after seeing OOS results compounds this risk. Double descent supplies a concrete counterexample to “more parameters always means more estimation error,” while the financial ablations supply a counterexample to “a favorable complexity curve demonstrates alpha.” Both are useful corrections to simplistic model selection.

The distinction between forecast calibration and trading matters. Squared error rewards conditional-mean accuracy in return units. A mean–variance allocation also divides by conditional variance and reflects leverage constraints, costs and risk preference. Scaling a forecast by a time-varying volatility estimate changes exposure. A positive Sharpe can come from the unconditional market premium or a simple risk-timing rule. I therefore compare the same information horizon, return definition, dates, exposures and costs against a historical average and regularized linear models.

The original information set has economic redundancies: some spreads or ratios are exact combinations of other inputs. This makes a stable SVD and rank-aware EDF more defensible than blindly inverting a covariance matrix. For $P\gg N$, dual or thin-SVD computation avoids an enormous $P\times P$ inverse. The numerical contribution is meaningful even if the final empirical finding is conditional or negative.

## Concepts to explain without jargon

**Bias and variance.** Bias is systematic deviation of the average fitted prediction from the conditional mean; variance is variation across refitted datasets or algorithm draws. The decomposition remains valid beyond interpolation. In the isotropic example, noise variance falls after the threshold while signal-projection bias rises.

**Regularization and feature selection.** Ridge continuously shrinks unstable directions rather than selecting a sparse subset of coordinates. The penalty convention is mean squared loss plus $\lambda\|b\|^2$, giving $N\lambda$ in the linear system. Feature selection based on the entire historical sample would itself leak information; it needs inner chronological selection. The core financial implementation uses a fixed published predictor set and random nonlinear maps rather than an outcome-selected stock-feature universe.

**Effective complexity.** For fixed tuning, EDF is the trace of the fitted-value smoother: $1+\sum_jd_j/(d_j+\lambda)$ with an unpenalized intercept. It measures response sensitivity, not economic information or all tuning-search complexity. At ridgeless interpolation total EDF is $N$ even as $P$ keeps growing, so EDF alone does not describe generalization.

**Predictive alpha versus spurious correlation.** Incremental forecasting evidence requires a credible baseline and chronological evaluation. Economic alpha additionally needs matched risk exposure or a declared risk model. Searching many configurations creates correlated chances to look good; a marginal interval for one displayed row is not search-adjusted evidence.

**Time-series versus cross-sectional prediction.** Here one market return is predicted through time. A cross-sectional extension would predict multiple stocks at a date and introduce common shocks, universe selection, delistings, sector exposures, neutralization and security-level costs. Large numbers of stock-month rows would not automatically be independent observations. No stock-selection result is claimed by the current project.

**Signal stability.** A useful effect should survive reasonable windows, subperiods, release assumptions and cost levels, with uncertainty reported. Simulated coefficient breaks and drift degrade the same estimator that works under stationarity. In history, revised vintage data and changing regimes limit a claim of real-time implementability.

**Reproducibility.** Seed alone is insufficient. Record data URL/hash, transformations, date alignment, configuration, source hashes, Git state, environment and saved forecasts. Current manifests retain dirty-source hashes; a commit identifier alone would not uniquely reconstruct that working tree. External source inspection and data licensing are tracked separately from independent implementation.

## Challenging follow-up questions and model answers

1. **“Why not just report the best Sharpe you found?”**

   Because the maximum over a broad dependent search is upward biased and says little about deployment. I report the declared grid, simple benchmarks, validation rule and paired uncertainty. The 2001–2020 split is retrospective, so I describe it honestly and would require a new forward test for a stronger trading claim.

2. **“Your RFF model improves $R^2$. Why isn't that enough?”**

   The $N=120,P=600$ historical ensemble's full-period improvement is only about 0.0010 in HA-relative $R^2$, and its paired loss interval crosses zero. Under the shared capped/costed trading rule its net Sharpe point estimate is below HA. Forecast loss, sampling uncertainty and economic value answer separate questions.

3. **“Are you saying complex models are useless?”**

   No. In the known nonlinear DGP a fixed-penalty larger RFF dictionary improves prediction substantially over the linear baseline. The historical evidence is more uncertain and is based on a particular information set and revised data. The conclusion is about conditions and evidence, not a universal ranking of complexity.

4. **“Why is strong ridge approaching HA interesting rather than obvious?”**

   The limiting algebra is straightforward, but empirically measuring EDF and forecast similarity prevents nominal parameter count from being mistaken for fitted complexity. The 12,000-feature ablation makes this concrete. It also shows why the intercept changes the relevant limiting forecast: mean with an intercept, zero without it.

5. **“Did you tune to the final test sample?”**

   Historical CV chooses a penalty from a chronological tail inside each rolling training window, then refits on that window. It does not use the next realized target. However, project design and interpretation still occur retrospectively and multiple model grids are examined. Honest nested timing does not eliminate all researcher-selection bias.

6. **“Why use three random-feature seeds in historical runs?”**

   They give a feasible reduced-scale check of algorithmic variation. They do not match the original paper's full seed count or make three independent market histories. I report seed aggregation separately and label the full-scale configuration as unexecuted. More seeds can stabilize a feature ensemble but cannot create new economic observations.

7. **“What do your confidence intervals cover?”**

   Historical moving-block intervals resample already formed matched OOS series under stationarity-like assumptions. They preserve local dependence and pair models on the same sampled months. They do not fully propagate re-estimation, data revisions, model selection or every searched hypothesis. Synthetic MCSEs instead quantify independent training/path draws under the declared DGP.

8. **“Can your strong numerical interpolation peak be trusted?”**

   Individual measured losses are finite, but the Gaussian expected risk at the threshold is infinite. I therefore report medians and quantiles and avoid treating the sample mean as a stable population quantity. The independent numerical tests verify the pseudoinverse, minimum norm, ridge scaling, intercept and primal–dual equivalence; they do not make an infinite moment finite.

9. **“What would you do next with a research team's resources?”**

   Obtain the missing latest Paper C full text and authentic final supplements; reconstruct point-in-time predictor vintages; freeze a selection rule; broaden justified robustness checks; and run a genuinely forward evaluation. A cross-sectional extension would be a separate study with its own universe, risk and cost design. Larger feature sweeps alone are not the highest-value next step.

10. **“What was independently implemented?”**

    Stable ridge/minimum-norm estimators, paired random features, chronological data/forecasting construction, benchmark and intercept ablations, strategy metrics, paired uncertainty, known-DGP mechanisms and evidence manifests. The external papers motivated the research questions; their results and code are not claimed as original work. See the implementation audit and saved experiment artifacts for the tested scope.

11. **“What is the most defensible contribution?”**

    A reproducible mechanism audit connecting interpolation, spectral geometry, regularization and financial benchmarks. The most defensible empirical statement is conditional: synthetic complexity benefits can coexist with historical uncertainty and near-benchmark strong-shrinkage behavior. The current evidence does not establish a new profitable stock-selection alpha or resolve the entire literature dispute.

12. **“Why should Trexquant care about a market-timing study?”**

    The transferable skill is research discipline: identifying an estimand, auditing chronology, separating signal from exposure, building stable estimators, handling correlated search and documenting failures. Those habits apply to alpha research even though stock-level cross-sectional prediction requires additional data and portfolio methodology. The project demonstrates those methods, not a claim about Trexquant's internal strategy or hiring process.

## Claims to avoid

Do not say “I proved benign overfitting in financial markets,” “I replicated all three papers exactly,” “12,000 features generated a new alpha,” or “three seeds establish statistical significance.” Do not use a simulated Sharpe as historical performance, attribute the source papers as personal publications, or imply that the missing latest Paper C full text was read. Link any resume result to [resume evidence](resume_evidence.md) and its exact executed row before using it.
