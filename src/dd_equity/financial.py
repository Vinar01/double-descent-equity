"""Chronological random-feature methodological reproduction and paired ablations."""
import json
import time
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd
from .data import load_goyal, PREDICTORS, training_indices
from .features import rff, train_scale
from .numerics import ridge_path
from .provenance import write_manifest, sha256


def select_penalty(X, y, lambdas, intercept):
    """A chronological validation tail within this training window only."""
    split = max(4, len(y)-max(2,len(y)//3))
    A, B = train_scale(X[:split],X[split:])
    fits = ridge_path(A,y[:split],lambdas,intercept)
    losses = [np.mean((y[split:]-f.predict(B))**2) for f in fits]
    # Deterministic conservative tie-break: larger penalty wins exact ties.
    index = min(range(len(losses)),key=lambda j:(losses[j],-lambdas[j]))
    return index


def run(config):
    started, tic = datetime.now(timezone.utc).isoformat(), time.perf_counter()
    output = Path(config["output"])
    output.mkdir(parents=True, exist_ok=True)
    frame = load_goyal(config["data"],config.get("inflation_lag",1),config["end"])
    if "drop_predictors" in config:
        names = [p for p in PREDICTORS if p not in config["drop_predictors"]]
    else:
        names = PREDICTORS
    X, y = frame[names].to_numpy(),frame.target.to_numpy()
    if config.get("null_shift"):
        # A historical lag, never a circular future wrap. This is an exploratory
        # stale-predictor placebo, not an exact randomization p-value.
        shift = int(config["null_shift"])
        frame = frame.iloc[shift:].copy()
        X, y = X[:-shift],y[shift:]
    seeds = config.get("seeds")
    if seeds is None:
        lo, hi = config["seed_range"]
        seeds = list(range(lo,hi+1))
    lambdas = config["lambdas"]
    rows = []
    forecasts = {}
    maxp = max(config["features"])
    for seed in seeds:
        W = np.random.default_rng(seed).normal(size=(maxp//2,len(names)))
        Z = rff(X,maxp,seed,config["bandwidth"],normalized=False,weights=W)
        for window in config["windows"]:
            for t in range(window,len(y)):
                date = frame.index[t]
                if str(date.date()) < config.get("start","0000"):
                    continue
                ix = training_indices(t,window,config.get("mode","rolling"))
                target = y[ix]
                base = {"date":str(date.date()), "feature_date":str(frame.feature_date.iloc[t].date()),
                        "train_first":str(frame.index[ix[0]].date()), "train_last":str(frame.index[ix[-1]].date()),
                        "window":window,"n_train":len(ix),"y":y[t],"raw_return":frame.raw_return.iloc[t],
                        "sigma":frame.sigma.iloc[t],"ha":float(target.mean()),
                        "holdout":bool(date >= pd.Timestamp(config["holdout_start"]))}
                if seed == seeds[0]:
                    for name, f in [("ha",target.mean()),("expanding_ha",y[:t].mean()),
                                    ("market",1.0),("momentum",np.sign(target.mean())),
                                    ("duration_momentum",np.average(y[max(0,t-12):t],weights=np.arange(1,min(t,12)+1)))]:
                        rows.append({**base,"model":name,"p":0,"seed":-1,"intercept":True,"penalty":"baseline", "selected_lambda":np.nan,
                                     "forecast":float(f),"edf":1.0,"slope_edf":0.0,"rank":0,"train_mse":np.nan,"coef_norm":0.0,"condition":np.nan})
                designs = [("rff",p,Z[:,:p]) for p in config["features"]]
                if seed == seeds[0]:
                    designs.append(("linear",len(names),X))
                for model,p,features in designs:
                    A, B = train_scale(features[ix],features[t:t+1])
                    for intercept in config["intercepts"]:
                        fits = ridge_path(A,target,lambdas,intercept)
                        for lam,fit in zip(lambdas,fits):
                            rows.append({**base,"model":model,"p":p,"seed":seed if model=="rff" else -1,
                                         "intercept":intercept,"penalty":str(lam),"selected_lambda":lam,
                                         "forecast":float(fit.predict(B)[0]),"edf":fit.edf,"slope_edf":fit.edf-int(intercept),"rank":fit.rank,
                                         "train_mse":float(np.mean((target-fit.predict(A))**2)),
                                         "coef_norm":float(np.linalg.norm(fit.coef)),"condition":fit.condition})
                        if config.get("validation",True):
                            j = select_penalty(features[ix],target,lambdas,intercept)
                            fit = fits[j]
                            rows.append({**base,"model":model,"p":p,"seed":seed if model=="rff" else -1,
                                         "intercept":intercept,"penalty":"cv","selected_lambda":lambdas[j],
                                         "forecast":float(fit.predict(B)[0]),"edf":fit.edf,"slope_edf":fit.edf-int(intercept),"rank":fit.rank,
                                         "train_mse":float(np.mean((target-fit.predict(A))**2)),
                                         "coef_norm":float(np.linalg.norm(fit.coef)),"condition":fit.condition})
            print(f"completed seed={seed}, window={window}, seconds={time.perf_counter()-tic:.1f}",flush=True)
    result = pd.DataFrame(rows)
    # Duplicate algorithm rows or future training observations fail loudly.
    keys = ["date","window","model","p","seed","intercept","penalty"]
    if result.duplicated(keys).any() or not (result.train_last < result.date).all():
        raise AssertionError("Duplicate forecasts or chronology violation")
    if not np.isfinite(result.forecast).all():
        raise FloatingPointError("Nonfinite out-of-sample forecast")
    result.to_csv(output/"forecasts.csv.gz",index=False,float_format="%.12g",compression={"method":"gzip","mtime":0})
    frame.to_csv(output/"aligned_data.csv.gz",index_label="date",compression={"method":"gzip","mtime":0})
    write_manifest(output,config,started,{"data_sha256":sha256(config["data"]),"elapsed_seconds":time.perf_counter()-tic,
                                       "first_target":str(frame.index[0].date()),"last_target":str(frame.index[-1].date()),
                                       "n_aligned":len(frame),"forecast_rows":len(result),"predictors":names})
    return result
