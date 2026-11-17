# Double Descent and Benign Overfitting in Equity Return Prediction

**When does model complexity create genuine predictive value?**

An independently implemented research study separating four questions: interpolation, prediction risk, effective model complexity, and incremental market-timing value. The financial task is **monthly aggregate US market-return prediction**, not stock-level cross-sectional alpha.

The repository contains executed experiments, mathematical derivations, numerical tests, a technical report, a 15-slide course outline, 50 viva questions, interview notes and an evidence-linked resume ledger. Results are conditional on the documented models, data vintage and evaluation rules.

**Status:** the reduced historical methodological reproduction and original experiments have run. The complete Buncic paper remains inaccessible (supplied URL 404; current SSRN PDF 403); author-linked slides and identified extracts were reviewed. Full paper-scale 100/1,000-draw sweeps and exact vintage replication are **not complete**. See the [acceptance audit](docs/acceptance_audit.md).

![Executed synthetic double descent](reports/figures/double_descent.png)

## Main findings

- **Double descent is reproducible, but does not identify the best model.** In a fixed synthetic DGP with N=64 and noise variance 0.25, ridgeless median test MSE rises from 0.329 at P=16 to 15.031 at P=64, then falls to 1.058 at P=128. The smaller model still wins. Near interpolation, the Gaussian model's population mean risk can be infinite; the plot therefore shows medians and interquartile ranges.
- **Nonlinear capacity can help when the DGP contains nonlinear signal.** At fixed penalty 0.01, P=256 RFF mean MSE is 1.292 versus 1.743 for linear ridge on the same synthetic samples. The paired difference is -0.451, with a conditional training-draw 95% interval [-0.505, -0.397]. This is synthetic evidence, not a trading result.
- **A headline financial point is approximately reproduced.** For N=12, P=12,000, penalty 1,000 and no intercept, the independently generated gross ensemble Sharpe is 0.471 versus the original paper's rounded 0.47. The corresponding variance-score R² is 0.613% versus 0.6%. Three draws and revised data prevent an exact-replication claim.
- **Nominal dimension can obscure shrinkage.** With an unpenalized intercept and penalty 1e9, the 12,000-feature model has mean total EDF 1.000011 and behaves almost identically to the same-window historical mean.
- **Incremental economic value is uncertain.** The N=120/P=600 chronologically tuned intercept model has HA-relative R² 0.104%, but net Sharpe 0.548 versus the HA strategy's 0.580 at 10 bps turnover cost. Its paired Sharpe difference interval [-0.133, 0.056] includes zero. Some other exploratory configurations have favorable estimates; the full grid is retained and no global no-alpha conclusion is drawn.

Sources for every number: [result tables](reports/tables/), [synthetic results](docs/synthetic_results.md), [verified resume evidence](docs/resume_evidence.md). Financial intervals are paired moving-block, marginal exploratory intervals; they do not correct the full research search for multiple testing.

![Nominal versus effective complexity](reports/figures/effective_complexity.png)

## Executed experiments

| Study | Executed scope | What it establishes |
|---|---|---|
| Synthetic A1–A7 | 16,912 result rows; 20 static draws; 8 temporal histories | Interpolation, noise, spectrum, alignment, null, nonlinear and nonstationary mechanisms |
| Core historical sweep | 12/60/120-month windows; P=2–600; 3 RF draws | Reduced original methodology plus paired mean/shrinkage benchmarks |
| Large-P reproduction | N=12; P=12/1,200/12,000; 3 draws | Published-point comparison and strong-shrinkage convergence |
| Centering interventions | 6 specifications; 77,760 forecasts | Correct restored centering equals an unpenalized intercept; other mean choices differ |
| EDF-controlled sweep | 4 feature counts; 4 target EDFs; 103,680 forecasts | Penalty chosen from design alone to hold training EDF fixed |
| Predictor-block placebo | 20 donor histories; 492 months, 1980–2020 | Descriptive null comparison preserving local predictor dependence |
| Robustness | Inflation lag, bandwidth, lag-return removal, expanding/fixed training | Sensitivity of finite historical results |
| Later extension | 60 months, 2021–2025; strict inflation lag | Retrospective chronological extension; tested RFF models do not beat matched HA loss |

![Financial benchmark comparison](reports/figures/financial_benchmarks.png)

The practical strategy uses a forecast of the volatility-standardized return, converted to raw-asset weight `forecast / (3 * prior_volatility)` and clipped to [-1,2]. Costs are charged on absolute target-weight changes, including entry from cash. The raw-market benchmark holds one unit. Paper-scale gross Sharpe uses the standardized forecast-return product and is reported separately. Excess-only compounded diagnostics omit cash carry, financing, borrow and market impact; they are not funded account wealth.

## Research context

[Kelly, Malamud and Zhou (2024)](https://doi.org/10.1111/jofi.13298) provide conditional high-dimensional theory and positive aggregate market-timing evidence. [Guo, Huang, Li and Yu (2026, v1)](https://arxiv.org/abs/2608.23761v1) emphasize ridgeless risk recovery, effective degrees of freedom and the historical-average benchmark. [Buncic's working paper](https://ssrn.com/abstract=5239006) questions mean restrictions and performance aggregation; the latest full text was not accessed here. A mathematical theorem, simulation result and financial backtest answer different questions.

The [literature comparison](docs/paper_comparison.md), [source/code/license audit](docs/source_audit.md) and [reproduction protocol](docs/reproduction_protocol.md) distinguish published claims, inspected third-party code, independent reproductions and original experiments. No external implementation was copied.

## Reproduce

Tested numerical environment: Python 3.9.6 on ARM macOS, NumPy 2.0.2/SciPy 1.13.1; one OpenBLAS thread. The PDF export used bundled Python 3.12 with ReportLab 4.4.9. Dependencies are pinned in `pyproject.toml`.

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

The downloader retrieves the [official Goyal workbook](https://sites.google.com/view/agoyal145), checks its audited snapshot and logical monthly-table hash, and preserves changed downloads for inspection. No dataset redistribution license was found; raw data and historical observation-level artifacts remain local and ignored. Exact audited bytes are already preserved in this workspace. A later download may contain revisions.

For the executed medium study, including robustness, centering and placebo runs:

```bash
python scripts/run_all.py --scale medium
python scripts/check_saved_results.py
python scripts/render_equations.py
python scripts/generate_report.py
```

The medium core forecasting sweep took about 206 seconds for fits on the recorded machine, plus file export and analysis; the complete workflow takes longer. See [profiling and numerical agreement](docs/computational_profile.md). `--scale full` is an expensive, **unexecuted** larger candidate configuration; even that configuration does not imply exact original-vintage/Matlab-seed replication. No full-scale runtime is claimed. Full-scale memory/disk handling is unvalidated: the current runner and analysis retain tables in memory, so the full candidate grid requires chunked persistence and analysis work before a laptop-scale launch.

Each run saves its configuration, seeds, dates, environment, Git revision/dirty flag, source hashes and artifact checksums. Historical samples are chronological, with inner validation entirely inside each current training window. Repeated feature seeds share one market history and are not independent financial samples. Main paper-style evaluation ends in 2020; the 2021–2025 extension is reported separately and is not a prospective blind live test.

## Read and defend the work

- [Technical report source](reports/research_report.md) and [rendered PDF](output/pdf/research_report.pdf)
- [Mathematical foundations and derivations](docs/theoretical_foundations.md)
- [Course presentation with two levels of speaker notes](docs/course_presentation.md)
- [50 viva questions](docs/viva_questions.md) and [quant interview notes](docs/interview_notes.md)
- [Traceable resume evidence](docs/resume_evidence.md)
- [Limitations](docs/limitations.md) and [acceptance audit](docs/acceptance_audit.md)

The MIT license covers independent project code and documentation, not external papers or financial datasets. See `CITATION.cff`; this is an independent software/research project, not a publication claim or a stock-level strategy.
