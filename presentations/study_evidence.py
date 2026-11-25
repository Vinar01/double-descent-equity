"""Editable chart/table specifications from the cited executed result tables."""
import json
from pathlib import Path
E={}
def chart(title,categories,series,caption,ytitle,kind='line',**kwargs):
 E[title]={'kind':'chart','chartType':kind,'categories':[str(x) for x in categories],'series':[{'name':n,'values':v} for n,v in series],'caption':caption,'ytitle':ytitle,**kwargs}
def table(title,values,caption):
 E[title]={'kind':'table','values':values,'caption':caption}
chart('Ridge as a spectral filter',['0.01','0.1','1','10','100'],[(f'a={a}',[s/(s+a) for s in [.01,.1,1,10,100]]) for a in [.1,1,10]],'Sample eigenvalue s² on a logarithmically spaced category grid. a=Nλ.','Shrinkage factor')
chart('Kernel similarity',[0,.5,1,1.5,2,2.5,3],[(f'ℓ={l}',[__import__('math').exp(-d*d/(2*l*l)) for d in [0,.5,1,1.5,2,2.5,3]]) for l in [.5,1,2]],'Input distance on the horizontal axis. Larger ℓ gives smoother similarity.','Gaussian kernel')
chart('A1: the observed interpolation spike',[4,16,32,63,64,65,128,256],[('Median MSE',[.655017,.329092,.460958,7.544,15.031020,7.860846,1.058491,1.107608])],'Synthetic N=64, noise variance 0.25. Categories show fitted P. Median of 20 seeds.','Median test MSE')
chart('A1: the role of noise',['0.04','0.25','1'],[('Test MSE',[.595010,1.038184,2.593289])],'Noise variance on the horizontal axis. N=64, P=128, ridgeless.','Mean test MSE','bar')
chart('A2: ridge removes much of the spike',['0','0.001','0.01','0.1','1'],[('Median MSE',[15.031020,3.405318,1.548003,.732288,.750001])],'Penalty λ on the horizontal axis. Synthetic N=P=64, noise variance 0.25.','Median test MSE','bar')
chart('A3: covariance spectrum',['Flat','Slow','Rapid'],[('Ridgeless',[1.017489,.556850,2.883667]),('Ridge λ=0.1',[.957772,.416541,.316909])],'Synthetic N=64, P=128. Equal signal variance in leading directions.','Mean test MSE','bar')
chart('A4: signal alignment',['Slow, head','Slow, tail','Rapid, head','Rapid, tail'],[('Ridgeless',[.556850,1.385085,2.883667,13.858818]),('Ridge λ=0.1',[.416541,1.167910,.316909,1.463058])],'Synthetic N=64, P=128. Move equal predictive signal variance into weak directions.','Mean test MSE','bar')
chart('A6: a nonlinear truth that features can learn',[32,64,128,256],[('RFF',[1.743337,1.555340,1.383860,1.292180]),('Linear',[1.743147]*4)],'Synthetic N=64, λ=0.01. Categories show P. Both estimators include an intercept.','Mean test MSE')
chart('A7: nonstationarity',['Stationary','Sign break','Drift','Volatility'],[('Test MSE',[.335873,1.133600,.602294,2.131490])],'Synthetic N=64, P=16, λ=0.1. Eight paths. Shift scenarios differ in their DGP.','Mean test MSE','bar')
chart('Matched total EDF across dimensions',[12,60,240,600],[('Intercept',[-.4714,-.007,.3229,.2695]),('No intercept',[3.8075,4.6981,5.124,4.9115])],'N=12, target total EDF=3. Categories show P. Historical-average benchmark.','OOS R² (%)')
chart('Main CV results at P=600',['12 months','60 months','120 months'],[('RFF',[.449463,.408592,.547693]),('Historical average',[.407014,.426113,.579636])],'Practical net Sharpe, 10 bps. Intercept and CV. Each window uses its own eligible dates.','Annualized Sharpe','bar')
chart('Costs change the economic comparison',[0,10,25],[('RFF',[.572444,.547693,.510502]),('Historical average',[.583611,.579636,.573671])],'N=120, P=600, CV with intercept. Cost in bps on the horizontal category axis.','Annualized Sharpe')
chart('Bandwidth and information-set sensitivity',['bw=2','bw=1','bw=4','Inflation lag','No lag return'],[('OOS R²',[-.4245,-7.1725,-.2892,-1.0332,-2.1078])],'N=12, P=600, CV with intercept. Historical-average-relative forecast performance.','OOS R² (%)','bar')
chart('A later historical check',['12 months','60 months','120 months'],[('RFF',[.546597,.377151,.578619]),('Historical average',[.607874,.641787,.714326])],'2021–2025. P=600 with intercept. Sixty monthly targets, revised data.','Net annualized Sharpe','bar')
table('What our favorable Paper A anchor establishes',[
 ['Metric','Paper A','Our run'],['Variance R²','≈0.6%','0.6129%'],['Gross paper Sharpe','0.47','0.4711'],['Feature draws','1,000','3'],['Target slice','N=12, P=12,000','N=12, P=12,000']],
 'No intercept, λ=1,000. Source Table I and independently executed large-P slice.')
table('The centering experiment',[
 ['Specification','HA R² (%)','Total EDF'],['None','3.8494','0.2686'],['Unpenalized intercept','0.0501','1.2152'],['Features only','3.5389','0.2152'],['Penalized constant','3.8566','0.2695'],['Response only, no restore','3.5196','0.2686']],
 'N=12, P=240, λ=1,000. Two correct restored-intercept implementations agree numerically.')
table('Comparison of the research claims',[
 ['Source','Main object','Critical condition'],['A','High-dimensional prediction and timing','Spectral model, shrinkage and protocol'],['B','Value beyond a restored mean','Intercept-aware benchmark and tuning'],['C','Specification and aggregation','Available author slides, full revision unread'],['Our work','Independent mechanism checks','Conditional, exploratory historical evidence']],
 'The rows emphasize different estimands and assumptions. The complete paper explanations are in notes.')
Path('presentations/study_evidence.json').write_text(json.dumps(E,ensure_ascii=False,indent=2))
print({'charts':sum(x['kind']=='chart' for x in E.values()),'tables':sum(x['kind']=='table' for x in E.values())})
