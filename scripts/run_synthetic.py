#!/usr/bin/env python3
"""Run known-DGP mechanisms, e.g. python scripts/run_synthetic.py --config configs/synthetic_small.json."""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"src"))
from dd_equity.synthetic import run_synthetic


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default="configs/synthetic_small.json")
    parser.add_argument("--output", default="artifacts/synthetic_small")
    args = parser.parse_args()
    raw = run_synthetic(json.loads(Path(args.config).read_text()), args.output)
    print("Saved "+str(len(raw))+" seed-level result rows to "+args.output)
