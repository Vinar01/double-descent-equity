#!/usr/bin/env python3
"""Paired mean-treatment interventions, holding feature maps and dates fixed."""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd
from dd_equity.data import load_goyal, PREDICTORS
from dd_equity.features import rff, train_scale
from dd_equity.numerics import ridge_path
from dd_equity.evaluation import metrics, sharpe, paired_bootstrap
from dd_equity.provenance import write_manifest, sha256

def run(c):
    start=datetime.now(timezone.utc).isoformat()
    d=load_goyal(c['data'],c['inflation_lag'],c['end']);y=d.target.to_numpy();X=d[PREDICTORS].to_numpy()
    rows=[];N=c['window']
    for seed in c['seeds']:
        Z=rff(X,max(c['features']),seed,c['bandwidth'],False)
        for p in c['features']:
            for t in range(N,len(d)):
                a,b=train_scale(Z[t-N:t,:p],Z[t:t+1,:p]);v=y[t-N:t]
                xm,ym=a.mean(0),v.mean()
                designs={'none':(a,v,b,False,0,0),
                         'intercept':(a,v,b,True,0,0),
                         'centered_restored':(a-xm,v-ym,b-xm,False,ym,1),
                         'features_only':(a-xm,v,b-xm,False,0,0),
                         'response_only_no_restore':(a,v-ym,b,False,0,0),
                         'penalized_constant':(np.c_[np.ones(N),a],v,np.c_[np.ones(1),b],False,0,0)}
                for variant,(A,V,B,inter,add,dfadd) in designs.items():
                    for lam,fit in zip(c['lambdas'],ridge_path(A,V,c['lambdas'],inter)):
                        rows.append({'date':d.index[t],'seed':seed,'p':p,'lambda':lam,'variant':variant,
                            'forecast':fit.predict(B)[0]+add,'y':y[t],'ha':ym,'edf':fit.edf+dfadd})
    r=pd.DataFrame(rows);out=Path(c['output']);out.mkdir(parents=True,exist_ok=True)
    r.to_csv(out/'forecasts.csv.gz',index=False,compression={'method':'gzip','mtime':0})
    e=r.groupby(['p','lambda','variant','date'],as_index=False)[['forecast','y','ha','edf']].mean()
    summary=[]
    for key,g in e.groupby(['p','lambda','variant']):
        summary.append(dict(zip(['p','lambda','variant'],key),**metrics(g.y,g.forecast,g.ha),
            **paired_bootstrap(g.y,g.forecast,g.ha),mean_edf=g.edf.mean(),paper_sharpe=sharpe(g.forecast*g.y),n=len(g)))
    pd.DataFrame(summary).to_csv(out/'summary.csv',index=False)
    pair=r.pivot(index=['date','seed','p','lambda'],columns='variant',values='forecast')
    error=float(np.max(np.abs(pair.intercept-pair.centered_restored)))
    if error>1e-10:raise AssertionError('Restored centering equivalence failed')
    (out/'equivalence.json').write_text(json.dumps({'max_abs_intercept_vs_centered_restored':error,'tolerance':1e-10},indent=2))
    write_manifest(out,c,start,{'data_sha256':sha256(c['data']),'forecast_rows':len(r),'script_sha256':sha256(__file__)})
    print(len(r),out,'equivalence error',error)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--config',default='configs/centering.json');run(json.load(open(p.parse_args().config)))
