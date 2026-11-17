#!/usr/bin/env python3
"""Additional figures for controlled interventions and later-period evaluation."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from make_figures import finish,COLORS

fig,axs=plt.subplots(1,2,figsize=(10,4.5))
s=pd.read_csv('artifacts/historical_large_p/summary.csv',dtype={'penalty':str})
for inter in [False,True]:
    q=s[(s.period=='all')&(s.cost_bps==10)&(s.penalty=='1000')&(s.model=='rff')&(s.intercept==inter)].sort_values('p')
    axs[0].plot(q.p,100*q.r2_ha,marker='o',label=f'intercept={inter}')
    axs[1].errorbar(q.p,q.net_sharpe_minus_ha,yerr=[q.net_sharpe_minus_ha-q.sharpe_diff_ci_low,q.sharpe_diff_ci_high-q.net_sharpe_minus_ha],marker='o',label=f'intercept={inter}')
for ax in axs:ax.set_xscale('log');ax.set_xlabel('RFF dimension P');ax.legend(fontsize=8)
axs[0].set_ylabel('HA-relative SSE R² (%)');axs[1].set_ylabel('Practical net Sharpe minus HA');axs[1].axhline(0,color='#777',ls='--')
finish(fig,'large_p_comparison','12,000 features: conditional reproduction and benchmark test','HISTORICAL: Goyal2025 snapshot, Jan1931-Dec2020, N12, bandwidth2, lambda1000,3 RF draws,1080 forecasts per draw. Net rule clipped[-1,2],10bps turnover. Right: paired moving-block marginal95% intervals,block12,499 resamples. Multiple comparisons exploratory.')

s=pd.read_csv('artifacts/edf_matched/summary.csv')
fig,axs=plt.subplots(1,2,figsize=(10,4.5))
for inter,ax in zip([False,True],axs):
    for target in [1.5,3,6,9]:
        q=s[(s.intercept==inter)&(s.target_edf==target)].sort_values('p')
        ax.plot(q.p,100*q.r2_ha,marker='o',label=f'EDF={target:g}')
    ax.set(xscale='log',xlabel='P',ylabel='HA-relative SSE R² (%)',title=f'Unpenalized intercept: {inter}');ax.legend(fontsize=8)
finish(fig,'edf_matched','Control training EDF while varying feature count','HISTORICAL: Goyal2025,Jan1931-Dec2020,N12,3 draws,1080 targets,bandwidth2. Penalty solved from training singular values only to match total EDF at each origin. No test-loss tuning. Equal EDF does not equate all aspects of predictive geometry.')

s=pd.read_csv('artifacts/centering/summary.csv');q=s[(s.p==240)&(s['lambda']==1000)]
fig,axs=plt.subplots(1,2,figsize=(10,4.5));names=q.variant.str.replace('_',' ')
axs[0].barh(names,100*q.r2_ha,color=COLORS[0]);axs[1].barh(names,q.paper_sharpe,color=COLORS[2]);axs[0].set_xlabel('HA-relative SSE R² (%)');axs[1].set_xlabel('Paper-scale ensemble Sharpe')
finish(fig,'centering_choices','Centering needs an explicit mean-restoration rule','HISTORICAL: Goyal2025,Jan1931-Dec2020,N12,P240,lambda1000,3 fixed RF draws. Same dates and maps across interventions. Response-only/no-restore is an intentionally incomplete mean-treatment diagnostic. Unpenalized intercept and correctly restored centering agree to numerical precision.')

s=pd.read_csv('artifacts/holdout2021/summary.csv',dtype={'penalty':str});q=s[(s.period=='all')&(s.cost_bps==10)&s.intercept&(s.penalty=='cv')&(s.p==600)&(s.model=='rff')].sort_values('window')
fig,axs=plt.subplots(1,2,figsize=(10,4.5));axs[0].bar(q.window.astype(str),100*q.r2_ha,color=COLORS[0]);axs[1].errorbar(q.window,q.net_sharpe_minus_ha,yerr=[q.net_sharpe_minus_ha-q.sharpe_diff_ci_low,q.sharpe_diff_ci_high-q.net_sharpe_minus_ha],marker='o',ls='none');axs[1].axhline(0,color='#777',ls='--')
axs[0].set(xlabel='Rolling training months N',ylabel='HA-relative SSE R² (%)');axs[1].set(xlabel='N',ylabel='Net Sharpe difference versus HA')
finish(fig,'holdout_comparison','The 2021-2025 extension does not establish incremental value','HISTORICAL: revised Goyal2025 data,Jan2021-Dec2025,60 monthly targets,P600,3 draws,strict additional inflation lag,chronological penalty selection. Net10bps;paired block12 bootstrap499. Short dependent sample; source-series definitions change from2022. Retrospective extension,not prospective live validation.')

s=pd.read_csv('artifacts/placebo/null_quantiles.csv',keep_default_na=False)
fig,axs=plt.subplots(1,2,figsize=(10,4.5))
for ax,metric,label in zip(axs,['r2_ha','gross_paper_sharpe'],['HA-relative SSE R²','Gross paper-scale Sharpe']):
    q=s[s.metric==metric].copy();x=np.arange(len(q));mid=q.null_q50.to_numpy(float)
    ax.errorbar(x,mid,yerr=[mid-q.null_q05.to_numpy(float),q.null_q95.to_numpy(float)-mid],fmt='o',label='Placebo median and5-95% range')
    ax.scatter(x,q.observed.astype(float),color=COLORS[1],marker='D',label='Aligned predictors',zorder=3)
    ax.set_xticks(x,[f"intercept={a}\n{b}" for a,b in zip(q.intercept,q.penalty)],fontsize=7);ax.set_ylabel(label);ax.legend(fontsize=7)
finish(fig,'placebo_comparison','Predictor-block placebos separate loss and timing behavior','HISTORICAL exploratory placebo: Jan1980-Dec2020,492 targets,N12,P240,3 RF draws,20 donor histories. Donor blocks and next predictor strictly precede current target-training window. Local dependence preserved; regime mixtures and nonexchangeability prevent an exact randomization p-value.')

fig,ax=plt.subplots(figsize=(9,5));ax.axis('off')
table=pd.DataFrame([
 ['Synthetic interpolation','N64,P64 median MSE15.031','Recovery occurs; smallest model can still win'],
 ['Nonlinear signal','P256,lambda.01 MSE1.292','Capacity helps under known nonlinear DGP'],
 ['Nominal capacity','P12000,strong-shrink EDF1.000011','Near historical-mean behavior'],
 ['Historical increment','N120,P600 CV R²0.104%','Loss and net-Sharpe difference CIs include0'],
 ['Later extension','2021-2025,P600 all N R²<0','No general complexity benefit established']
],columns=['Executed contrast','Measured evidence','Scope of interpretation'])
t=ax.table(cellText=table.values,colLabels=table.columns,loc='center',cellLoc='left',colWidths=[.23,.31,.46]);t.auto_set_font_size(False);t.set_fontsize(8);t.scale(1,2.8)
for (row,col),cell in t.get_celld().items():
    cell.set_edgecolor('#ddd')
    if row==0:cell.set_facecolor('#234d75');cell.set_text_props(color='white',weight='bold')
finish(fig,'hypothesis_summary','The evidence supports a conditional explanation','Generated summary of executed artifact contrasts. H1 has a positive controlled nonlinear example; post-interpolation recovery alone supports neither economic alpha nor asymptotic benign-overfitting consistency. H2/H3 mechanisms remain compatible with finite historical results. Full C-paper review and paper-scale sweeps incomplete.')
