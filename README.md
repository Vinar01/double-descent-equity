# Double Descent in Equity Prediction

A Python research project examining when larger models improve prediction—and when regularization makes their apparent complexity misleading. It combines controlled simulations with chronological US aggregate equity-return forecasts.

## Implementation

- Ridge and minimum-norm regression with primal, dual, and SVD solvers.
- Random Fourier features, training-only preprocessing, and effective degrees of freedom.
- Rolling forecasts against historical-mean and linear baselines.
- Saved configurations, dataset hashes, uncertainty estimates, and reproducible figures.

![Synthetic double descent](reports/figures/double_descent.png)

## Results and status

The reduced study is executed: synthetic experiments, historical windows of 12/60/120 months, and a separate 12,000-feature experiment. One original-style configuration produced a gross ensemble Sharpe of 0.471 versus the source paper's rounded 0.47; revised data and three draws prevent an exact-replication claim. Costed incremental market-timing value remains uncertain.

**Incomplete:** full paper-scale sweeps and exact-vintage replication; one source paper's full-text review remains blocked. Large configurations require additional memory and persistence work.

## Run

Python 3.9–3.12; numerical dependencies are pinned in `pyproject.toml`.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[test,report]'
pytest -q
python scripts/download_data.py
OPENBLAS_NUM_THREADS=1 python scripts/run_all.py --scale small
```

Raw financial data are excluded. Fresh downloads may differ from the audited snapshot.

## Evidence and design

[Publication checks](docs/publication-checks.md)


[Research report](reports/research_report.md) · [Detailed guide](docs/project-guide.md) · [Methods](docs/theoretical_foundations.md) · [Verified claims](docs/resume_evidence.md) · [Limitations and acceptance](docs/acceptance_audit.md)

Independent implementation; source papers and external code are attributed in the [source audit](docs/source_audit.md). The [MIT license](LICENSE) covers project code and documentation, not third-party papers or datasets.
