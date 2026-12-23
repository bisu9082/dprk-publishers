"""Identification figure: (a) event study, (b) placebo distribution across countries.
Requires data/oa_did_panel.csv and data/ri_dlogit.csv (from code/ri.py)."""
import sys, numpy as np, pandas as pd, matplotlib, statsmodels.api as sm, statsmodels.formula.api as smf
matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'axes.spines.top':False,'axes.spines.right':False,
 'axes.edgecolor':'#666666','axes.labelcolor':'#191919','xtick.color':'#666666','ytick.color':'#666666'})
BLUE='#257de0'; GREY='#9c9c9c'; TXT='#191919'; TX2='#666666'
D=sys.argv[1] if len(sys.argv)>1 else 'data'
p=pd.read_csv(f'{D}/oa_did_panel.csv',keep_default_na=False); p=p[p.year.between(2015,2025)].copy()
yrs=[y for y in range(2015,2026) if y!=2023]
for y in yrs: p[f'e{y}']=((p.country=='KP')&(p.year==y)).astype(int)
m=smf.glm('els + non ~ '+' + '.join(f'e{y}' for y in yrs)+' + C(country) + C(year)',p,family=sm.families.Binomial()).fit()
ci=m.conf_int()
es=pd.DataFrame({'or':[np.exp(m.params[f'e{y}']) for y in yrs],'lo':[np.exp(ci.loc[f'e{y}',0]) for y in yrs],
                 'hi':[np.exp(ci.loc[f'e{y}',1]) for y in yrs]},index=yrs)
fig,(a,b)=plt.subplots(1,2,figsize=(6.85,2.8),gridspec_kw={'width_ratios':[1.2,1]})
# a: event study
# annual estimates are plotted at mid-year; shade 11 Jun - 18 Oct 2024 on the same scale
w0,w1=2024+(162/366)-0.5,2024+(291/366)-0.5
a.axvspan(w0,w1,color='#e6e6e6',lw=0,zorder=0)
a.axhline(1,color=TX2,lw=0.8,zorder=1)
pre=es.index<2024
a.errorbar(es.index[pre],es['or'][pre],yerr=[es['or'][pre]-es.lo[pre],es.hi[pre]-es['or'][pre]],fmt='o',ms=4,color=GREY,ecolor=GREY,elinewidth=1.2,capsize=0,zorder=2)
a.errorbar(es.index[~pre],es['or'][~pre],yerr=[es['or'][~pre]-es.lo[~pre],es.hi[~pre]-es['or'][~pre]],fmt='o',ms=4.5,color=BLUE,ecolor=BLUE,elinewidth=1.4,capsize=0,zorder=3)
a.scatter([2023],[1],marker='o',s=18,facecolor='white',edgecolor=TX2,lw=1,zorder=3)
a.text(2023,0.86,'ref.\n2023',ha='center',va='top',fontsize=6.3,color=TX2)
a.text((w0+w1)/2,4.6,'policy\nwording\nchange',ha='center',va='top',fontsize=6.3,color=TX2,bbox=dict(fc='white',ec='none',pad=0.5))
a.annotate(f"2025: {es.loc[2025,'or']:.2f}\n({es.loc[2025,'lo']:.2f}–{es.loc[2025,'hi']:.2f})",xy=(2025,es.loc[2025,'or']),
           xytext=(2022.4,0.13),fontsize=6.8,color=BLUE,fontweight='bold',va='center',arrowprops=dict(arrowstyle='-',color=BLUE,lw=0.8))
a.set_yscale('log'); a.set_ylim(0.05,5); a.set_yticks([0.1,0.25,0.5,1,2,4]); a.set_yticklabels(['0.1','0.25','0.5','1','2','4'])
a.minorticks_off(); a.set_xticks(range(2015,2026)); a.set_xticklabels([str(y)[2:] for y in range(2015,2026)])
a.set_xlim(2014.4,2025.6); a.set_xlabel('Year'); a.set_ylabel('Odds ratio, DPRK vs. controls (log scale)')
a.grid(axis='y',color='#ececec',lw=0.6); a.set_axisbelow(True)
a.set_title('a  Event study (Iran, Cuba, Syria as controls)',loc='left',fontsize=8,color=TXT,fontweight='bold')
# b: placebo
e=pd.read_csv(f'{D}/ri_dlogit.csv',index_col=0,keep_default_na=False).iloc[:,0]
b.hist(e.drop('KP'),bins=np.arange(-2.4,1.6,0.1),color=GREY,edgecolor='white',lw=0.6)
b.bar(e['KP'],1,width=0.09,color=BLUE)
b.scatter([e['KP']],[1.6],marker='v',s=22,color=BLUE,zorder=5)
b.annotate(f"DPRK  {e['KP']:.2f}\n(rank 1 of {len(e)})".replace('-','−'),xy=(e['KP'],2.3),xytext=(e['KP']+0.1,14),fontsize=7,color=BLUE,fontweight='bold',arrowprops=dict(arrowstyle='-',color=BLUE,lw=0.8))
lo,hi=e[['IR','CU','SY']].min(),e[['IR','CU','SY']].max()
b.annotate(f'Iran, Cuba, Syria\n({lo:.2f} to {hi:.2f})'.replace('-','−'),xy=(0.0,44),xytext=(0.35,36),fontsize=6.5,color=TX2,va='center',ha='left',arrowprops=dict(arrowstyle='-',color=TX2,lw=0.6,shrinkA=2,shrinkB=1))
b.set_xlabel('Δ logit Elsevier share, 2025 vs. 2021–24\n(relative to all other countries)'); b.set_ylabel('Countries')
b.set_xlim(-2.5,1.5); b.grid(axis='y',color='#ececec',lw=0.6); b.set_axisbelow(True)
b.set_title(f'b  Placebo test across {len(e)} countries',loc='left',fontsize=8,color=TXT,fontweight='bold')
fig.tight_layout(w_pad=1.5); fig.savefig('fig/fig2.png',dpi=300); fig.savefig('fig/fig2.pdf')
