#!/usr/bin/env python3
"""Choose penalty by training-design EDF only, never by test outcomes."""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import brentq
from dd_equity.data import load_goyal,PREDICTORS
from dd_equity.features import rff,train_scale
from dd_equity.numerics import ridge_path
from dd_equity.evaluation import metrics,sharpe,paired_bootstrap
from dd_equity.provenance import write_manifest,sha256

def penalty_for_edf(X,target,intercept):
    A=X-X.mean(0) if intercept else X
    s=np.linalg.svd(A,compute_uv=False)
    if not int(intercept)<target<min(A.shape)+int(intercept):
        raise ValueError('EDF target outside attainable nondegenerate range')
    def error(loglam):
        return int(intercept)+np.sum(s*s/(s*s+len(X)*np.exp(loglam)))-target
    return float(np.exp(brentq(error,-35,35,xtol=1e-12)))

def run(c):
    started=datetime.now(timezone.utc).isoformat();d=load_goyal(c['data'],c['inflation_lag'],c['end']);y=d.target.to_numpy()
    rows=[];n=c['window'];X=d[PREDICTORS].to_numpy()
    for seed in c['seeds']:
        Z=rff(X,max(c['features']),seed,c['bandwidth'],False)
        for p in c['features']:
            for t in range(n,len(d)):
                A,B=train_scale(Z[t-n:t,:p],Z[t:t+1,:p]);v=y[t-n:t]
                for inter in c['intercepts']:
                    penalties=[penalty_for_edf(A,df,inter) for df in c['edf_targets']]
                    for df,lam,fit in zip(c['edf_targets'],penalties,ridge_path(A,v,penalties,inter)):
                        rows.append({'date':d.index[t],'p':p,'seed':seed,'intercept':inter,'target_edf':df,
                            'lambda':lam,'edf':fit.edf,'forecast':fit.predict(B)[0],'y':y[t],'ha':v.mean()})
    r=pd.DataFrame(rows);err=float(np.max(np.abs(r.edf-r.target_edf)))
    if err>1e-9:raise AssertionError('EDF mismatch')
    out=Path(c['output']);out.mkdir(parents=True,exist_ok=True)
    r.to_csv(out/'forecasts.csv.gz',index=False,compression={'method':'gzip','mtime':0})
    e=r.groupby(['p','intercept','target_edf','date'],as_index=False)[['forecast','y','ha','edf','lambda']].mean()
    summary=[]
    for key,g in e.groupby(['p','intercept','target_edf']):
        summary.append(dict(zip(['p','intercept','target_edf'],key),**metrics(g.y,g.forecast,g.ha),
            **paired_bootstrap(g.y,g.forecast,g.ha),mean_lambda=g['lambda'].mean(),mean_edf=g.edf.mean(),
            paper_sharpe=sharpe(g.forecast*g.y),n=len(g)))
    pd.DataFrame(summary).to_csv(out/'summary.csv',index=False)
    write_manifest(out,c,started,{'data_sha256':sha256(c['data']),'forecast_rows':len(r),'max_abs_edf_error':err,'script_sha256':sha256(__file__)})
    print(len(r),out,'maximum EDF error',err)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--config',default='configs/edf_matched.json');run(json.load(open(p.parse_args().config)))
