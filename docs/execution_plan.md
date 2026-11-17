# Research execution plan

Recorded before model implementation, 2026-11-18 (Asia/Kolkata).

The repository starts empty. This is an independent aggregate US market-timing study, not a stock-level alpha study. All experiments, including unsuccessful ones, will remain in the artifact ledger. Public source material and financial data are not redistributed without explicit permission.

1. Audit primary papers A/B/C, their versions, code, licenses and current official Goyal data. Read accessible full texts before implementation; document access failures and substitutions precisely.
2. Implement and test normalized ridge, minimum-norm least squares, intercept treatment, random Fourier features, effective degrees of freedom and chronological preprocessing.
3. Execute controlled synthetic experiments: interpolation, noise and covariance geometry, alignment, zero signal, nonlinear approximation and nonstationarity. Save raw seed-level results and Monte Carlo uncertainty.
4. Validate monthly predictor/next-return alignment. Freeze the historical protocol before execution. Execute a reduced methodological reproduction using paper-supported rolling windows and original return/feature conventions; label deviations in draw count, grid, data vintage and preprocessing.
5. Execute paired intercept/shrinkage/aggregation comparisons, chronological validation, simple benchmarks, costs, dependence-aware inference, subperiod and regime descriptions and time-series null checks. Do not select a winner on the test period.
6. Build figures from saved results, a technical report and PDF, course outline, viva/interview notes and evidence-linked resume claims. Audit all acceptance criteria and explicitly mark incomplete ones. Commit working milestones locally.

## Prespecified interpretation

- H1 needs incremental out-of-sample nonlinear information against proper simple benchmarks, together with uncertainty and economic evaluation.
- H2 can be supported by declining post-interpolation risk without incremental predictive/economic value. Finite simulations do not prove asymptotic benign overfitting.
- H3 is assessed with paired interventions on intercept, penalty, feature scaling, benchmark and aggregation; descriptive differences alone are not causal identification of market mechanisms.
- Primary financial loss is MSE relative to the same-window historical average. Zero-forecast R-squared is secondary and explicitly labeled. Forecast errors and dates are paired across models. Random-feature seeds are repeated algorithms, not independent market histories.
- Use a final chronological holdout for original extensions, with hyperparameters chosen from information strictly before each forecast. Full historical paper-style evaluation and original holdout evidence are separate.
- Confidence intervals use paired moving-block resampling over time. Multiple comparisons remain exploratory; do not turn individual nominal intervals into family-wide discoveries.

## Compute and scope

Detected macOS 15.4.1 ARM64, 10 logical CPUs; system memory query denied by sandbox. Available numerical runtime: Python 3.9.6, NumPy 2.0.2, SciPy 1.13.1, pandas 2.3.3, Matplotlib 3.9.4, pytest 8.4.2, statsmodels 0.14.6, scikit-learn 1.6.1. Bundled Python 3.12 has ReportLab and pypdf for report export. Avoid large feature-space matrix inverses; use the sample-space representation for P much larger than N. Small and medium executed configurations must be distinguished from unexecuted full-scale configurations.

Optional cross-sectional data and trained neural networks are deferred until the essential market-timing work is complete.
