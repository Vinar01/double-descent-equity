# Double Descent in Equity Return Prediction

A Python research framework investigating double descent and benign overfitting in equity return prediction. It studies how covariance structure, signal alignment, and regularization affect generalization.

## Features

- Controlled Monte Carlo experiments with configurable signal and covariance structures.
- Random Fourier Features and ridge regression, including configurations with up to **12,000 features**.
- Primal, dual, and SVD solvers with effective-degrees-of-freedom analysis.
- Rolling return forecasts, chronological validation, market-timing rules, and transaction-cost modeling.
- Reproducible configurations, deterministic seeds, dataset hashes, and numerical tests.

## Stack

Python, NumPy, SciPy, pandas, statsmodels, Matplotlib, and pytest.

## Run

Requires Python 3.9–3.12. Dependencies are pinned in `pyproject.toml`.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[test,report]'
pytest -q
python scripts/download_data.py
OPENBLAS_NUM_THREADS=1 python scripts/run_all.py --scale small
```

Raw financial data are excluded. The detailed guide covers data acquisition and experiment configuration.

## Documentation

[Methods](docs/theoretical_foundations.md) · [Project guide](docs/project-guide.md) · [Technical report](reports/research_report.md) · [Development status](docs/acceptance_audit.md) · [Source attribution](docs/source_audit.md)

The [MIT license](LICENSE) covers project code and documentation, not third-party papers or datasets.
