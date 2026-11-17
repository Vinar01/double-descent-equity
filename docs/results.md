# Executed results index

This page indexes independent results, not published-paper claims. The full narrative and qualifications are in the [technical report](../reports/research_report.md). All financial results concern aggregate US market timing.

| Experiment | Measured result | Supporting artifact |
|---|---|---|
| Synthetic fixed ambient DGP, N64, noise variance .25 | Ridgeless median MSE .329 at P16, 15.031 at P64, 1.058 at P128; smaller model remains better | [Seed-level results](../artifacts/synthetic_medium/raw.csv), [synthetic interpretation](synthetic_results.md) |
| Nonlinear known DGP, N64, fixed lambda .01 | RFF P256 minus linear MSE −.450966; conditional paired 95% interval [−.505110,−.396823] | [Paired table](../reports/tables/nonlinear_paired.csv) |
| Historical N120, P600, intercept, chronological penalty selection | HA-relative R² .104%; net10bps Sharpe .547693 versus HA .579636; paired difference interval [−.133090,.055877] | [Main summary](../artifacts/historical_medium/summary.csv), filter `period=all,cost_bps=10,window=120,model=rff,p=600,intercept=True,penalty=cv` |
| Historical N12, P12000, intercept, lambda1e9 | Total EDF1.000011; forecasts approximately the same-window historical mean | [Large-P summary](../artifacts/historical_large_p/summary.csv) |
| Later 2021–2025 extension, P600, intercept/CV | R² negative at all three tested training windows | [Later summary](../artifacts/holdout2021/summary.csv) |

The results support conditional nonlinear approximation gains and demonstrate interpolation/shrinkage mechanisms. They do not establish universal financial alpha or universal unpredictability. Favorable exploratory configurations are retained alongside unsuccessful ones. Financial intervals are paired moving-block marginal intervals, without correction for the complete model search.

Additional executed evidence includes [centering](../artifacts/centering/summary.csv), [EDF-controlled comparisons](../artifacts/edf_matched/summary.csv), [placebo protocol/results](placebo_protocol.md), [robustness table](../reports/tables/robustness_results.csv), and [common-date benchmark comparisons](../reports/tables/common_period.csv). Synthetic, financial and predictor-placebo uncertainty refer to different sources of randomness.

See [reproduction results](reproduction_results.md) for the published comparison, [resume evidence](resume_evidence.md) for exact row filters and commands, and [acceptance audit](acceptance_audit.md) for incomplete work.
