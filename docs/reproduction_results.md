# Historical methodological reproduction results

## Executed scope

The core independently implemented run uses the official Goyal 2025 workbook, truncated at December2020, 15 inputs, causal expanding predictor scales, trailing12 RMS return scaling, paired Gaussian random features of bandwidth2, training-window feature standard deviations and mean-SSE ridge penalties. It evaluates N12/60/120, P2–600, three feature seeds, both intercept settings, fixed penalties and chronological validation. A separate N12 experiment reaches P12000. See the [protocol](reproduction_protocol.md), [source audit](source_audit.md), and saved manifests beside each result.

These are reduced methodological reproductions. Data revisions, random streams, numerical safeguards, grids and draw counts prevent an exact numerical-replication claim. The current training-only last-third validation rule differs from Paper B's one-observation holdout.

## Published point versus independent output

Paper A, Journal of Finance TableI PanelA, p495, reports the no-intercept N12/P12000/lambda1000 nonlinear ensemble. Its printed metrics use 1000 feature draws. Our independently executed three-draw ensemble covers January1931–December2020, 1080 monthly targets.

| Metric | Published, rounded | Independent reduced result | Difference from printed value |
|---|---:|---:|---:|
| Variance-error R² | .6000% | .6129% | +.0129 percentage points |
| Gross standardized ensemble Sharpe | .470000 | .471082 | +.001082 |

The values are in the [comparison table](../reports/tables/published_comparison.csv); the independent row is in [large-P summary](../artifacts/historical_large_p/summary.csv), `period=all,cost_bps=0,window=12,model=rff,p=12000,intercept=False,penalty=1000`. This close point match is evidence for implemented methodology. The unrounded published difference and original realization-level uncertainty are unknown. No published curve was traced.

The same model's HA-relative SSE R² is5.2613%, versus its .6129% variance score. They are different estimands. At10bps under the clipped practical exposure rule its net-Sharpe advantage over HA is .0341, with paired marginal95% interval [−.1629,.2303]. Positive forecast-loss evidence against this short-window HA therefore does not settle incremental economic value or nonlinear signal identification.

## Reassessment mechanisms

Adding a restored unpenalized intercept changes the same large-P/lambda1000 model's HA-relative R² to .1346%. Under lambda1e9, mean total EDF is1.000011, forecasts correlate almost perfectly with HA and practical net Sharpe differs only at numerical scale. This independently demonstrates the strong-shrinkage mechanism; it is not an equivalence test or a claim of12000 effective parameters.

For the N120/P600 validation-selected intercept model over1940–2020, HA-relative R² is .104%, loss improvement .001231 with paired interval [−.014255,.014731], and practical10bps Sharpe .547693 versus HA .579636. The [full summary](../artifacts/historical_medium/summary.csv) preserves every tested configuration, including favorable exploratory contrasts. It does not justify a universal no-alpha conclusion.

Six-way [centering interventions](../artifacts/centering/summary.csv), [EDF matching](../artifacts/edf_matched/summary.csv), [draw aggregation](../artifacts/historical_medium/seed_metrics.csv), and the [predictor-block placebo](placebo_protocol.md) investigate mechanisms motivated by Papers B/C. Only A/B full texts and C's accessible slides/extracts were reviewed. No complete numerical reproduction of the latest C version or B's exact bootstrap tables is claimed.

## Reproduce and audit

Run `PYTHONPATH=src python3 scripts/run_all.py --scale medium` after installing dependencies and acquiring the audited workbook. The [README](../README.md) supplies complete environment commands and the full-scale memory limitation. `scripts/check_saved_results.py` independently refitted16 historical predictions, including inner validation, with maximum absolute saved-output difference6.03e-13, below1e-10 tolerance; see [refit checks](../artifacts/reproduction_checks.json). Current analysis source/input hashes and degenerate-alpha suppression are verified in [integrity checks](../artifacts/final_integrity_checks.json).

The original full1000-draw sweep, exact real-time vintage reconstruction, latest C full-paper review and full-scale resource validation remain incomplete. Exact completion requires lawful full-paper access, version-specific protocol reconciliation, and batched persistence/analysis before expanding computation. Source downloads and observation-level financial files stay local because no redistribution license was inferred.
