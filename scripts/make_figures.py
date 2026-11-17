#!/usr/bin/env python3
"""All figures are functions of stored experiment artifacts; no traced curves."""
import argparse
from pathlib import Path
import textwrap
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT=Path("reports/figures")
COLORS=["#234d75","#cf663a","#247f75","#79559c","#b28d2f"]
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"axes.spines.top":False,
    "axes.spines.right":False,"axes.prop_cycle":plt.cycler(color=COLORS),"axes.grid":True,
    "grid.alpha":.18,"figure.dpi":130,"savefig.dpi":180,"pdf.fonttype":42})

def finish(fig,name,title,caption):
    fig.suptitle(title,fontsize=15,fontweight="bold",x=.08,ha="left")
    fig.text(.08,.025,"\n".join(textwrap.wrap(caption,125)),fontsize=8,color="#48515b")
    fig.tight_layout(rect=[.02,.12,.99,.92])
    OUT.mkdir(parents=True,exist_ok=True)
    fig.savefig(OUT/(name+".png"),bbox_inches="tight")
    fig.savefig(OUT/(name+".pdf"),bbox_inches="tight")
    plt.close(fig)

def synthetic(path):
    s=pd.read_csv(Path(path)/"summary.csv")
    r=pd.read_csv(Path(path)/"raw.csv",low_memory=False)
    b=pd.read_csv(Path(path)/"bias_variance.csv")
    a=s[(s.n==64)&(s.scenario=="nested_signal_noise_0.25")].sort_values("p")
    rid=a[a.lam==0]
    cap="SYNTHETIC: fixed ambient isotropic DGP, signal support16, signal variance1, noise variance0.25, N64, 20 training draws; common independent test bank2048. IQR shows draw dispersion, not a confidence interval; population mean risk diverges near P=N."
    fig,ax=plt.subplots(figsize=(8,5))
    ax.plot(rid.gamma,rid.test_mse_median,marker="o",label="Ridgeless median")
    ax.fill_between(rid.gamma,rid.test_mse_q25,rid.test_mse_q75,alpha=.16)
    ax.axvline(1,color="#777",ls="--");ax.set(yscale="log",xlabel="Fitted features / training observations (P/N)",ylabel="Test MSE");ax.legend()
    finish(fig,"double_descent","Interpolation recovery does not identify the best model",cap)
    bb=b[(b.n==64)&(b.scenario=="nested_signal_noise_0.25")&(b.lam==0)&(b.p<=48)].sort_values("p")
    fig,ax=plt.subplots(figsize=(8,5))
    for col,label in [("bias_squared","Bias squared"),("variance","Variance"),("mean_clean_risk","Total clean risk")]:
        ax.plot(bb.p,bb[col],marker="o",label=label)
    ax.set(xlabel="Fitted dimension P (underparameterized branch)",ylabel="Clean prediction risk");ax.legend()
    finish(fig,"bias_variance","The bias-variance identity still holds",cap+" Finite Monte Carlo decomposition, variance divisor S, irreducible noise excluded from clean risk.")
    fig,ax=plt.subplots(figsize=(8,5))
    for lam in [0,.01,.1,1]:
        q=a[a.lam==lam]
        ax.plot(q.gamma,q.test_mse_median,marker=".",label=f"lambda={lam:g}")
    ax.axvline(1,color="#777",ls="--");ax.set(yscale="log",xlabel="P/N",ylabel="Median test MSE");ax.legend()
    finish(fig,"ridge_comparison","Ridge reduces the interpolation peak",cap)
    fig,ax=plt.subplots(figsize=(8,5))
    ax.semilogy(rid.gamma,rid.train_mse_median.clip(lower=1e-30),marker="o")
    ax.axvline(1,color="#777",ls="--");ax.set(xlabel="P/N",ylabel="Training MSE (plot floor 1e-30)")
    finish(fig,"training_error","Interpolation is a training property",cap)
    rr=r[(r.n==64)&(r.scenario=="nested_signal_noise_0.25")&(r.lam==0)]
    fig,axs=plt.subplots(1,2,figsize=(10,4.5))
    for ax,col,label in zip(axs,["coef_norm","condition"],["Coefficient norm","Design condition number"]):
        q=rr.groupby("gamma")[col].median();ax.semilogy(q.index,q.values,marker="o");ax.axvline(1,color="#777",ls="--");ax.set(xlabel="P/N",ylabel=label)
    finish(fig,"conditioning","Noise amplification is largest near interpolation",cap)
    fig,ax=plt.subplots(figsize=(8,5))
    for noise in [.04,.25,1.0]:
        q=s[(s.n==64)&(s.scenario==f"nested_signal_noise_{noise}")&(s.lam==0)].sort_values("p")
        ax.plot(q.gamma,q.test_mse_median,marker=".",label=f"noise variance {noise:g}")
    ax.set(yscale="log",xlabel="P/N",ylabel="Median test MSE");ax.axvline(1,color="#777",ls="--");ax.legend()
    finish(fig,"noise_sensitivity","Signal-to-noise changes the useful complexity range",cap)
    fig,ax=plt.subplots(figsize=(8,5))
    for name in ["flat_high_matched","slow_high_matched","rapid_high_matched","correlated_high_matched"]:
        q=s[(s.scenario==name)&(s.lam==0)].sort_values("p")
        ax.plot(q.gamma,q.test_mse_median,marker=".",label=name.replace("_high_matched",""))
    ax.set(yscale="log",xlabel="P/N",ylabel="Median test MSE");ax.legend()
    finish(fig,"covariance_spectra","Covariance geometry changes prediction risk","SYNTHETIC A3: N64,20 draws per configuration,2048 independent test points, noise variance0.25. Signal variance normalized to1 for each P; matched DGPs change across P. Flat, slow/rapid decay and correlated spectra are explicit in src/dd_equity/synthetic.py.")
    fig,ax=plt.subplots(figsize=(8,5))
    for name in ["rapid_high_matched","rapid_low_matched","slow_high_matched","slow_low_matched"]:
        q=s[(s.scenario==name)&(s.lam==.1)].sort_values("p")
        ax.plot(q.gamma,q.test_mse_mean,label=name.replace("_matched",""))
    ax.set(xlabel="P/N",ylabel="Mean test MSE, lambda=0.1");ax.legend()
    finish(fig,"signal_alignment","Low-variance signal can be difficult to recover","SYNTHETIC A3/A4: N64,20 draws, signal variance1,noise variance0.25,test bank2048. These are finite, matched-DGP comparisons, not a proof of asymptotic consistency.")
    fig,ax=plt.subplots(figsize=(8,5))
    for lam in [0,.001,.01,.1]:
        q=s[(s.scenario=="nonlinear_rff")&(s.lam==lam)].sort_values("p")
        ax.plot(q.p,q.test_mse_mean,label=f"RFF lambda={lam:g}")
    q=s[(s.scenario=="nonlinear_linear_baseline")&(s.lam==.1)].iloc[0]
    ax.axhline(q.test_mse_mean,ls="--",color="#333",label="Linear ridge lambda=0.1")
    ax.set(xscale="log",yscale="log",xlabel="RFF fitted dimension P",ylabel="Mean test MSE");ax.legend(fontsize=8)
    finish(fig,"nonlinear_recovery","Nonlinear capacity requires appropriate shrinkage","SYNTHETIC A6: fixed five-dimensional nonlinear DGP; N64,20 draws,test bank2048,noise variance0.25,Gaussian RFF bandwidth1,unit-diagonal feature normalization. Fixed penalties shown; no oracle OOS selection. Feature units differ from linear predictors.")
    fig,axs=plt.subplots(1,2,figsize=(10,4.5))
    for lam in [0,.01,1,1000]:
        q=s[(s.scenario=="zero_signal")&(s.lam==lam)].sort_values("p")
        axs[0].plot(q.gamma,q.test_mse_median,label=f"lambda={lam:g}")
    axs[0].set(yscale="log",xlabel="P/N",ylabel="Null median test MSE");axs[0].legend(fontsize=8)
    for scenario in ["stationary","break","drift","volatility_shift"]:
        q=s[(s.experiment=="A7")&(s.scenario==scenario)&(s.lam==.1)].sort_values("p")
        axs[1].errorbar(q.gamma,q.test_mse_mean,yerr=1.96*q.test_mse_mcse,label=scenario,marker=".")
    axs[1].set(xlabel="P/N",ylabel="Chronological test MSE");axs[1].legend(fontsize=8)
    finish(fig,"null_nonstationarity","Null signals and changing regimes test different mechanisms","SYNTHETIC A5:20 draws,N64,intercept,unit noise. A7:8 temporal histories,N64,128 OOS targets per history,lambda0.1; error bars ±1.96 Monte Carlo standard error across histories. See synthetic manifest for full DGP.")

def financial(path):
    path=Path(path)
    s=pd.read_csv(path/"summary.csv",dtype={"penalty":str})
    allq=s[(s.period=="all")&(s.cost_bps==10)]
    q=allq[(allq.window==12)&(allq.model=="rff")]
    cap="HISTORICAL: official Goyal2025 snapshot truncated2020; aggregate US monthly excess returns, prior12 RMS target scaling, revised predictors, inflation at forecast-origin month,3 RF draws (11,29,47),bandwidth2. Methodological reproduction, not exact published values."
    seed=pd.read_csv(path/"seed_metrics.csv",dtype={"penalty":str})
    fig,ax=plt.subplots(figsize=(8,5))
    for lam in ["0","0.001","1","1000"]:
        a=seed[(seed.window==12)&(seed.model=="rff")&(~seed.intercept)&(seed.penalty==lam)].groupby("p").r2_paper_variance.mean()
        ax.plot(a.index/12,a,marker="o",label=f"lambda={lam}")
    ax.set(xscale="log",yscale="symlog",xlabel="P/N (N=12)",ylabel="Mean per-draw variance-score R² (symmetric log)");ax.set_yscale('symlog',linthresh=.05);ax.axhline(0,color="#777",lw=.8);ax.legend()
    finish(fig,"financial_r2","Paper-style forecast score depends on its definition",cap+" Original curve aggregation: average metric across RF draws. Score removes mean forecast error; it is not HA-relative SSE R².")
    fig,ax=plt.subplots(figsize=(8,5))
    for lam in ["0","0.001","1","1000"]:
        a=q[(~q.intercept)&(q.penalty==lam)].sort_values("p")
        ax.plot(a.gamma,a.paper_mean_seed_sharpe_all_period,marker="o",label=f"lambda={lam}")
    ax.set(xscale="log",xlabel="P/N (N=12)",ylabel="Average individual paper-scale Sharpe");ax.legend()
    finish(fig,"financial_sharpe","A positive timing Sharpe needs a stronger benchmark",cap+" Gross product forecast × standardized return; annualized sqrt(12),centered sample volatility. No practical costs or clipping applied to paper-scale Sharpe.")
    fig,axs=plt.subplots(1,2,figsize=(10,4.5))
    for inter in [False,True]:
        for lam in ["0","1","1000","1000000000"]:
            a=q[(q.intercept==inter)&(q.penalty==lam)].sort_values("p")
            axs[0].plot(a.p,a.mean_edf,ls="-" if inter else "--",label=f"intercept={inter}, λ={lam}")
            axs[1].plot(a.mean_edf,a.r2_ha,marker=".",ls="-" if inter else "--")
    axs[0].set(xscale="log",xlabel="Nominal RFF count P",ylabel="Total EDF (N=12)");axs[1].set(xlabel="Total EDF",ylabel="HA-relative SSE R²")
    axs[0].legend(fontsize=6,ncol=2)
    finish(fig,"effective_complexity","Feature count and effective complexity tell different stories",cap+" EDF includes1 for an unpenalized intercept. Each point averages training-design EDF across time and RF draws; ensemble loss shown on right.")
    fig,axs=plt.subplots(1,2,figsize=(10,4.5))
    for inter in [False,True]:
        a=q[(q.intercept==inter)&(q.penalty=="1000")].sort_values("p")
        axs[0].plot(a.p,a.r2_ha,marker="o",label=f"intercept={inter}")
        axs[1].plot(a.p,a.paper_sharpe_ensemble,marker="o",label=f"ensemble, intercept={inter}")
        axs[1].plot(a.p,a.paper_mean_seed_sharpe_all_period,ls="--",label=f"mean Sharpe, intercept={inter}")
    for ax in axs:ax.set_xscale("log");ax.set_xlabel("P");ax.legend(fontsize=7)
    axs[0].set_ylabel("HA-relative SSE R²");axs[1].set_ylabel("Paper-scale annualized Sharpe")
    finish(fig,"intercept_aggregation","Mean handling and draw aggregation change the comparison",cap+" Paired bandwidth2,lambda1000,N12. All scores computed on identical dates within this window. Mean of per-draw Sharpe is a different estimand from ensemble Sharpe.")
    fig,ax=plt.subplots(figsize=(9,5))
    bars=[]
    for window in [12,60,120]:
        a=allq[(allq.window==window)]
        for model,p,pen in [("ha",0,"baseline"),("linear",15,"cv"),("rff",600,"cv"),("market",0,"baseline")]:
            z=a[(a.model==model)&(a.p==p)&(a.penalty==pen)&(a.intercept)]
            if len(z):bars.append((f"N{window}\n{model}",z.iloc[0].net_sharpe))
    ax.bar(range(len(bars)),[z[1] for z in bars],color=[COLORS[i%4] for i in range(len(bars))]);ax.set_xticks(range(len(bars)),[z[0] for z in bars],fontsize=8);ax.set_ylabel("Practical net annualized Sharpe (10 bps turnover)")
    finish(fig,"financial_benchmarks","Compare investable rules with matched simple baselines",cap+" f/(3*sigma) clipped[-1,2]; raw market benchmark holds one unit. Each N has its own eligible sample; cross-window bar differences also reflect sample-start differences. Chronological penalty validation only.")
    fig,axs=plt.subplots(1,2,figsize=(10,4.5))
    strat=pd.read_csv(path/"strategies.csv.gz",parse_dates=["date"],dtype={"penalty":str})
    for model,p,pen in [("ha",0,"baseline"),("linear",15,"cv"),("rff",600,"cv"),("market",0,"baseline")]:
        a=strat[(strat.window==12)&(strat.model==model)&(strat.p==p)&(strat.penalty==pen)].sort_values("date")
        axs[0].plot(a.date,a.wealth_excess_only,label=model);axs[1].plot(a.date,a.drawdown_excess_only,label=model)
    axs[0].set(yscale="log",ylabel="Compounded excess-only diagnostic");axs[1].set_ylabel("Excess-only drawdown");axs[0].legend()
    finish(fig,"equity_drawdown","Economic paths reveal exposure and downside",cap+" N12,practical10bps. These compound excess returns only; cash carry,financing and borrow costs are omitted. They are not total funded account wealth.")
    fig,ax=plt.subplots(figsize=(8,5))
    heat=q[(q.intercept)&(q.penalty!="cv")].pivot(index="penalty",columns="p",values="r2_ha")
    heat=heat.reindex(sorted(heat.index,key=float))
    im=ax.imshow(heat.values,aspect="auto",cmap="RdBu",vmin=-.5,vmax=.5)
    ax.set_xticks(range(len(heat.columns)),heat.columns);ax.set_yticks(range(len(heat.index)),heat.index);ax.set(xlabel="P",ylabel="lambda, mean-SSE convention");fig.colorbar(im,ax=ax,label="HA-relative SSE R² (clipped color scale)")
    finish(fig,"regularization_heatmap","Shrinking slopes can approach the historical mean",cap+" N12,unpenalized intercept. Display color range[-.5,.5]; underlying full values remain in summary.csv.")
    fig,ax=plt.subplots(figsize=(8,5))
    for model,p,pen in [("ha",0,"baseline"),("linear",15,"cv"),("rff",600,"cv")]:
        a=s[(s.window==12)&(s.model==model)&(s.p==p)&(s.penalty==pen)&(s.intercept)&(s.cost_bps==10)&s.period.isin(["early","post1975","holdout2001","high_vol","low_vol"])]
        a=a.set_index("period").reindex(["early","post1975","holdout2001","high_vol","low_vol"])
        ax.plot(range(len(a)),a.net_sharpe,marker="o",label=model)
    ax.set_xticks(range(5),["Pre1975","Post1975","Holdout2001+","High vol","Low vol"]);ax.set_ylabel("Practical net Sharpe,10bps");ax.legend()
    finish(fig,"regime_robustness","Historical variation limits a single universal conclusion",cap+" N12; high/low volatility classified using trailing RMS relative to its prior expanding median. Regime subsets are descriptive; overlapping subperiods are not independent replications.")

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--synthetic",default="artifacts/synthetic_medium");p.add_argument("--financial",default="artifacts/historical_medium");a=p.parse_args()
    synthetic(a.synthetic)
    if (Path(a.financial)/"summary.csv").exists():financial(a.financial)
