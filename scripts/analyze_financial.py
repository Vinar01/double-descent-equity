#!/usr/bin/env python3
"""Aggregate random-feature algorithms once per market date and assess uncertainty."""
import argparse
import json
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm
from dd_equity.evaluation import metrics, strategy, economic_metrics, hac_alpha, sharpe, block_indices
from dd_equity.provenance import sha256

KEY = ["window","model","p","intercept","penalty"]


def analyze(path):
    path = Path(path)
    executing_script_sha256 = sha256(__file__)
    evaluation_sha256 = sha256("src/dd_equity/evaluation.py")
    c = json.loads((path/"manifest.json").read_text())["config"]
    raw = pd.read_csv(path/"forecasts.csv.gz", dtype={"penalty":str})
    raw.date = pd.to_datetime(raw.date)
    # Every algorithm draw is evaluated on the same set of dates.
    seed_rows = []
    for key,g in raw.groupby(KEY+["seed"],sort=False):
        g = g.sort_values("date")
        seed_rows.append(dict(zip(KEY+["seed"],key),**metrics(g.y,g.forecast,g.ha),
                              paper_sharpe=sharpe(g.forecast*g.y)))
    seed_table = pd.DataFrame(seed_rows)
    seed_table.to_csv(path/"seed_metrics.csv",index=False)
    cols = ["y","raw_return","sigma","ha","forecast","edf","train_mse","coef_norm","n_train","selected_lambda"]
    ensemble = raw.groupby(KEY+["date"],sort=False,as_index=False)[cols].mean()
    ensemble.to_csv(path/"ensemble_forecasts.csv.gz",index=False,compression={"method":"gzip","mtime":0})
    rows, equity_rows = [],[]
    periods = {"all":("1900","2100"),"early":("1900","1975"),"post1975":("1975","2100"),
               "holdout2001":(c["holdout_start"],"2100")}
    cache = {}
    for key,g in ensemble.groupby(KEY,sort=False):
        g = g.sort_values("date")
        # Volatility thresholds are estimated from prior observations only.
        hist_median = g.sigma.expanding(min_periods=12).median().shift(1)
        regime_masks = {"high_vol":g.sigma>hist_median,"low_vol":g.sigma<=hist_median}
        for period in list(periods)+list(regime_masks):
            if period in periods:
                lo,hi = periods[period]
                a = g[(g.date>=pd.Timestamp(lo))&(g.date<pd.Timestamp(hi))]
            else:
                a = g[regime_masks[period]]
            if len(a)<24:
                continue
            n = len(a)
            metric = metrics(a.y,a.forecast,a.ha)
            delta = (a.y.to_numpy()-a.ha.to_numpy())**2-(a.y.to_numpy()-a.forecast.to_numpy())**2
            hac = sm.OLS(delta,np.ones((n,1))).fit(cov_type="HAC",cov_kwds={"maxlags":4})
            # Regime subsets are descriptive, not contiguous time samples for bootstrap.
            if period in periods:
                token = (period,int(key[0]),n)
                if token not in cache:
                    rng = np.random.default_rng(1701)
                    cache[token] = np.stack([block_indices(n,min(c["block"],n),rng) for _ in range(c["bootstrap_reps"])])
                indices = cache[token]
                d = delta[indices].mean(1)
                low,high = np.quantile(d,[.025,.975])
            else:
                indices,low,high = None,np.nan,np.nan
            pgross = a.forecast.to_numpy()*a.y.to_numpy()
            ha_paper = a.ha.to_numpy()*a.y.to_numpy()
            alpha = hac_alpha(pgross,np.column_stack([a.y,ha_paper,np.sign(a.ha)*a.y]))
            alpha_market = hac_alpha(pgross,a.y.to_numpy()[:,None])
            alpha_ha = hac_alpha(pgross,np.column_stack([a.y,ha_paper]))
            # Formal market-only and HA-adjusted regression, momentum control exploratory.
            for bps in [0,10,25]:
                # Calculate changes on the complete chronological path, then
                # select dates. Regime subsets must not invent new transitions.
                position = g.index.get_indexer(a.index)
                w0,gross0,net0,turn0 = strategy(g.forecast,g.raw_return,g.sigma,bps,practical=True)
                hw0,hgross0,hnet0,hturn0 = strategy(g.ha,g.raw_return,g.sigma,bps,practical=True)
                w,gross,net,turn = [z[position] for z in [w0,gross0,net0,turn0]]
                hw,hgross,hnet,hturn = [z[position] for z in [hw0,hgross0,hnet0,hturn0]]
                if key[1]=="market":
                    w = np.ones(n)
                    turn = np.r_[1,np.zeros(len(g)-1)][position]
                    gross = a.raw_return.to_numpy()
                    net = gross-turn*bps/10000
                econ = economic_metrics(gross,net,turn)
                net_alpha = hac_alpha(net,np.column_stack([a.raw_return,hnet]))
                srlo,srhi = np.nan,np.nan
                if indices is not None:
                    r,h = net[indices],hnet[indices]
                    diff = np.sqrt(12)*(r.mean(1)/r.std(1,ddof=1)-h.mean(1)/h.std(1,ddof=1))
                    srlo,srhi = np.quantile(diff,[.025,.975])
                seed_subset = seed_table
                for k,v in zip(KEY,key):
                    seed_subset = seed_subset[seed_subset[k]==v]
                row = {**dict(zip(KEY,key)),"period":period,"cost_bps":bps,"n":n,
                       "first_date":str(a.date.min().date()),"last_date":str(a.date.max().date()),
                       "gamma":key[2]/key[0],"actual_gamma_mean":np.mean(key[2]/a.n_train),
                       "actual_gamma_min":np.min(key[2]/a.n_train),"actual_gamma_max":np.max(key[2]/a.n_train),
                       "mean_edf":a.edf.mean(),"edf_over_n":np.mean(a.edf/a.n_train),
                       "train_mse":a.train_mse.mean(),"coef_norm":a.coef_norm.mean(),
                       **metric,"loss_improvement":delta.mean(),"loss_ci_low":low,"loss_ci_high":high,
                       "loss_hac_t":float(hac.tvalues[0]) if indices is not None else np.nan,"paper_sharpe_ensemble":sharpe(pgross),
                       # This average-of-Sharpes is for the full historical period only.
                       "paper_mean_seed_sharpe_all_period":seed_subset.paper_sharpe.mean() if period=="all" else np.nan,
                       "paper_alpha_annual":alpha["alpha_annual"],"paper_alpha_t_hac":alpha["alpha_t_hac"] if indices is not None else np.nan,
                       "paper_alpha_ci_low":alpha["alpha_ci_low"] if indices is not None else np.nan,"paper_alpha_ci_high":alpha["alpha_ci_high"] if indices is not None else np.nan,
                       "paper_alpha_market_annual":alpha_market["alpha_annual"],
                       "paper_alpha_market_t":alpha_market["alpha_t_hac"] if indices is not None else np.nan,
                       "paper_alpha_market_ha_annual":alpha_ha["alpha_annual"],
                       "paper_alpha_market_ha_t":alpha_ha["alpha_t_hac"] if indices is not None else np.nan,
                       "net_alpha_market_ha_annual":net_alpha["alpha_annual"],
                       "net_alpha_market_ha_t":net_alpha["alpha_t_hac"] if indices is not None else np.nan,
                       **econ,"net_sharpe_minus_ha":sharpe(net)-sharpe(hnet),
                       "sharpe_diff_ci_low":srlo,"sharpe_diff_ci_high":srhi,
                       "information_ratio_vs_ha":sharpe(net-hnet),
                       "forecast_corr_ha":np.corrcoef(a.forecast,a.ha)[0,1] if np.std(a.forecast)>1e-15 and np.std(a.ha)>1e-15 else np.nan}
                rows.append(row)
                if bps==10 and period=="all" and (key[1] in ["market","ha"] or (key[4]=="cv" and key[3])):
                    wealth=np.cumprod(1+net)
                    peak=np.maximum.accumulate(np.r_[1,wealth])[1:]
                    for date,wi,ri,gi,ti,wealth_i,dd in zip(a.date,w,net,gross,turn,wealth,wealth/peak-1):
                        equity_rows.append({**dict(zip(KEY,key)),"date":date,"weight":wi,"gross":gi,"net":ri,
                                            "turnover":ti,"wealth_excess_only":wealth_i,"drawdown_excess_only":dd})
    out = pd.DataFrame(rows)
    out.to_csv(path/"summary.csv",index=False)
    pd.DataFrame(equity_rows).to_csv(path/"strategies.csv.gz",index=False,compression={"method":"gzip","mtime":0})
    # Also report sensitivity of paired loss intervals to block length on selected models.
    sensitivity = []
    for key,g in ensemble.groupby(KEY,sort=False):
        if key[1]!="rff" or key[4]!="cv" or not key[3] or key[2]!=max(c["features"]):
            continue
        g=g.sort_values("date")
        delta=(g.y-g.ha).to_numpy()**2-(g.y-g.forecast).to_numpy()**2
        for block in [6,12,24]:
            rng=np.random.default_rng(1701)
            draws=[delta[block_indices(len(g),block,rng)].mean() for _ in range(c["bootstrap_reps"])]
            low,high=np.quantile(draws,[.025,.975])
            sensitivity.append({**dict(zip(KEY,key)),"block":block,"loss_improvement":delta.mean(),"low":low,"high":high})
    pd.DataFrame(sensitivity).to_csv(path/"block_sensitivity.csv",index=False)
    (path/"analysis_manifest.json").write_text(json.dumps({"input_sha256":sha256(path/"forecasts.csv.gz"),
        "script_sha256":executing_script_sha256,"evaluation_sha256":evaluation_sha256,"config":c,"bootstrap_seed":1701,
        "interpretation":"Paired moving-block marginal exploratory intervals, no multiple-comparison discovery claims; regime inference descriptive."},indent=2))
    print(out.shape, path/"summary.csv")
    return out

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("path",nargs="?",default="artifacts/historical_medium")
    analyze(p.parse_args().path)
