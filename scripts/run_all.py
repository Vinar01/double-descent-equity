#!/usr/bin/env python3
"""Run a defined experiment scale. Full paper-style configuration is expensive."""
import argparse
import os
import subprocess
import sys
from pathlib import Path

p=argparse.ArgumentParser();p.add_argument('--scale',choices=['small','medium','full'],default='small');a=p.parse_args()
env=dict(os.environ,PYTHONPATH='src',MPLCONFIGDIR='artifacts/mpl',OPENBLAS_NUM_THREADS='1',VECLIB_MAXIMUM_THREADS='1',OMP_NUM_THREADS='1')
def run(*args):subprocess.run([sys.executable,*args],env=env,check=True)
run('-m','pytest','-q')
run('scripts/download_data.py')
run('scripts/run_synthetic.py','--config',f'configs/synthetic_{a.scale}.json','--output',f'artifacts/synthetic_{a.scale}')
run('scripts/run_financial.py','--config',f'configs/reproduction_{a.scale}.json')
run('scripts/analyze_financial.py',f'artifacts/historical_{a.scale}')
if a.scale=='medium':
    run('scripts/run_financial.py','--config','configs/reproduction_large_p.json')
    run('scripts/analyze_financial.py','artifacts/historical_large_p')
    for name in ['inflation_lag','bandwidth1','bandwidth4','no_lag_return','expanding','fixed']:
        run('scripts/run_financial.py','--config',f'configs/robustness_{name}.json')
        run('scripts/analyze_financial.py',f'artifacts/robustness_{name}')
    run('scripts/run_financial.py','--config','configs/holdout2021.json')
    run('scripts/analyze_financial.py','artifacts/holdout2021')
    run('scripts/run_placebo.py')
    run('scripts/run_centering.py')
    run('scripts/run_edf_matched.py')
    run('scripts/build_evidence.py')
    run('scripts/make_figures.py')
    run('scripts/make_mechanism_figures.py')
print('Experiment artifacts saved. PDF rendering is a separate optional export; see README.')
