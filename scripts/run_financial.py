#!/usr/bin/env python3
import argparse
import json
from dd_equity.financial import run

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--config",default="configs/reproduction_medium.json")
    args = p.parse_args()
    run(json.load(open(args.config)))
