#!/usr/bin/env python3
"""Extract auditable portfolio tables without selecting the OOS grid winner."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy.stats import t as student_t
from dd_equity.evaluation import metrics,paired_bootstrap,sharpe,strategy
from dd_equity.provenance import sha256

out=Path('reports/tables');out.mkdir(parents=True,exist_ok=True)
s=pd.read_csv('artifacts/historical_medium/summary.csv',dtype={'penalty':str})
selected=s[(s.cost_bps==10)&s.period.isin(['all','holdout2001'])&s.intercept&((s.model.isin(['ha','expanding_ha','market']))|((s.model=='linear')&(s.penalty=='cv'))|((s.model=='rff')&(s.p==600)&(s.penalty=='cv')))]
selected.to_csv(out/'key_historical_results.csv',index=False)
large=pd.read_csv('artifacts/historical_large_p/summary.csv',dtype={'penalty':str})
row=large[(large.period=='all')&(large.cost_bps==0)&(large.model=='rff')&(large.p==12000)&(~large.intercept)&(large.penalty=='1000')].iloc[0]
pd.DataFrame([{'source':'KMZ JoF2024 TableI PanelA p495','metric':'variance_score_r2','published_rounded':.006,'independent_reduced':row.r2_paper_variance,'difference_from_rounded':row.r2_paper_variance-.006},
              {'source':'KMZ JoF2024 TableI PanelA p495','metric':'ensemble_annual_sharpe','published_rounded':.47,'independent_reduced':row.paper_sharpe_ensemble,'difference_from_rounded':row.paper_sharpe_ensemble-.47}]).to_csv(out/'published_comparison.csv',index=False)
r=pd.read_csv('artifacts/synthetic_medium/raw.csv',low_memory=False)
a=r[(r.experiment=='A6')&(r.scenario=='nonlinear_rff')&(r.p==256)&(r.lam==.01)].set_index('seed')
b=r[(r.experiment=='A6')&(r.scenario=='nonlinear_linear_baseline')&(r.lam==.01)].set_index('seed')
delta=a.test_mse-b.test_mse
half=student_t.ppf(.975,len(delta)-1)*delta.std(ddof=1)/np.sqrt(len(delta))
pd.DataFrame([{'comparison':'RFFP256 minus linear, fixed lambda0.01','datasets':len(delta),'mean_mse_difference':delta.mean(),
 'ci_low':delta.mean()-half,'ci_high':delta.mean()+half,'test_bank':'fixed independent2048, conditional training-draw CI; not market evidence'}]).to_csv(out/'nonlinear_paired.csv',index=False)
e=pd.read_csv('artifacts/historical_medium/ensemble_forecasts.csv.gz',dtype={'penalty':str},parse_dates=['date'])
rows=[]
for N in [12,60,120]:
    exp=e[(e.window==N)&(e.model=='expanding_ha')].set_index('date').forecast
    for model,p,pen in [('ha',0,'baseline'),('expanding_ha',0,'baseline'),('linear',15,'cv'),('rff',600,'cv')]:
        g=e[(e.window==N)&(e.model==model)&(e.p==p)&e.intercept&(e.penalty==pen)].sort_values('date')
        _,_,net,_=strategy(g.forecast,g.raw_return,g.sigma,10,True)
        g=g.assign(net=net)
        g=g[g.date>='1940-01-01']
        m=metrics(g.y,g.forecast,g.ha)
        expm=metrics(g.y,g.forecast,exp.reindex(g.date).to_numpy())
        rows.append({'window':N,'model':model,'p':p,'penalty':pen,'n':len(g),'first_date':str(g.date.min().date()),
            'last_date':str(g.date.max().date()),**m,'r2_expanding_ha':expm['r2_ha'],
            **paired_bootstrap(g.y,g.forecast,g.ha),'net_sharpe_10bps':sharpe(g.net)})
pd.DataFrame(rows).to_csv(out/'common_period.csv',index=False)
rows=[]
for name in ['historical_medium','robustness_inflation_lag','robustness_bandwidth1','robustness_bandwidth4','robustness_no_lag_return','robustness_expanding','robustness_fixed','holdout2021']:
    q=pd.read_csv(Path('artifacts')/name/'summary.csv',dtype={'penalty':str})
    q=q[(q.period=='all')&(q.cost_bps==10)&(q.model=='rff')&q.intercept&(q.penalty=='cv')]
    q=q[q.p.isin([24,600])].copy();q.insert(0,'experiment',name);rows.append(q)
pd.concat(rows).to_csv(out/'robustness_results.csv',index=False)
Path(out/'evidence_manifest.json').write_text(json.dumps({'script_sha256':sha256(__file__),
 'table_sha256':{p.name:sha256(p) for p in out.glob('*.csv')},'selection':'Prespecified illustrative P600 CV models, not best OOS configuration. Full grids retained in artifact summaries.'},indent=2))
print(out)
