#!/usr/bin/env python3
"""Independently refit selected saved historical forecasts and verify precision."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from dd_equity.data import load_goyal,PREDICTORS
from dd_equity.features import rff,train_scale
from dd_equity.numerics import fit_ridge
from dd_equity.financial import select_penalty
from dd_equity.provenance import sha256

c=json.load(open('configs/reproduction_medium.json'))
d=load_goyal(c['data'],c['inflation_lag'],c['end']);X=d[PREDICTORS].to_numpy();y=d.target.to_numpy()
r=pd.read_csv('artifacts/historical_medium/forecasts.csv.gz',dtype={'penalty':str})
Z=rff(X,600,11,2,False);rows=[]
for N,P,pen in [(12,24,'1'),(120,600,'cv')]:
    for date in ['1940-01-31','1975-01-31','2008-10-31','2020-12-31']:
        for inter in [False,True]:
            t=d.index.get_loc(date);A,B=train_scale(Z[t-N:t,:P],Z[t:t+1,:P]);v=y[t-N:t]
            lam=float(pen) if pen!='cv' else c['lambdas'][select_penalty(Z[t-N:t,:P],v,c['lambdas'],inter)]
            f=fit_ridge(A,v,lam,inter).predict(B)[0]
            q=r[(r.date==date)&(r.window==N)&(r.p==P)&(r.seed==11)&(r.model=='rff')&(r.intercept==inter)&(r.penalty==pen)]
            if len(q)!=1:raise AssertionError('Missing or repeated stored row')
            error=abs(f-q.forecast.iloc[0])
            if error>1e-10:raise AssertionError(f'Rerun error {error}')
            rows.append({'date':date,'window':N,'p':P,'intercept':inter,'penalty':pen,'selected_lambda':lam,'abs_error':error})
Path('artifacts/reproduction_checks.json').write_text(json.dumps({'checks':rows,'count':len(rows),'max_abs_forecast_error':max(z['abs_error'] for z in rows),
 'tolerance':1e-10,'input_sha256':sha256('artifacts/historical_medium/forecasts.csv.gz'),'script_sha256':sha256(__file__)},indent=2))
print(len(rows),'historical refits agree within1e-10')
