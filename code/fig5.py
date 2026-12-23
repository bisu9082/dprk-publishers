"""Journal-tier figure: (a) Q1 share by publisher group and year (SCImago 2024 quartiles),
(b) shift-share decomposition of the change in the Q1 share, 2021-2024 to 2025.
Inputs: data/tier_papers.csv, data/shiftshare_results.csv (from code/shiftshare.py)."""
import sys, numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'axes.spines.top':False,'axes.spines.right':False,
 'axes.edgecolor':'#666666','axes.labelcolor':'#191919','xtick.color':'#666666','ytick.color':'#666666'})
BLUE='#257de0'; ORG='#f47230'; AQUA='#00b894'; GREY='#9c9c9c'; TXT='#191919'; TX2='#666666'
D=sys.argv[1] if len(sys.argv)>1 else 'data'
t=pd.read_csv(f'{D}/tier_papers.csv',keep_default_na=False); t=t[t.Q2024!='']; t['q1']=(t.Q2024=='Q1')*100
fig,(a,b)=plt.subplots(1,2,figsize=(6.85,2.9),gridspec_kw={'width_ratios':[1,1.1]})
# a
g=t.groupby(['Year','group']).q1.mean().unstack(); n=t.groupby(['Year','group']).size().unstack()
sty={'ELS':('Elsevier',BLUE,'-'),'SPR':('Springer-branded',ORG,'-'),'OTH':('Other publishers',GREY,'-'),'PLE':('Pleiades',AQUA,'-')}
for k,(lab,c,ls) in sty.items():
    a.plot(g.index,g[k],color=c,lw=1.6,ls=ls,marker='o',ms=3.5,mec='white',mew=0.6,zorder=3)
allq=t.groupby('Year').q1.mean()
a.plot(allq.index,allq,color=TXT,lw=1.4,ls=(0,(4,1.5)),zorder=4)
ends={'ELS':g.ELS[2025],'SPR':g.SPR[2025],'OTH':g.OTH[2025],'PLE':0}
lab_y={'ELS':ends['ELS']+3,'SPR':ends['SPR']-5,'OTH':ends['OTH']+4,'PLE':3}
for k,(lab,c,ls) in sty.items():
    a.text(2025.15,lab_y[k],f"{lab} ({int(n.loc[2025,k])})",color=c,fontsize=6.4,va='center')
a.text(2025.15,allq[2025]-1,f"All DPRK ({int(n.loc[2025].sum())})",color=TXT,fontsize=6.4,va='center',fontweight='bold')
a.set_xlim(2020.7,2026.9); a.set_xticks(range(2021,2026)); a.set_ylim(-3,82)
a.set_ylabel('Papers in Q1 journals (%)'); a.set_xlabel('Year (2025 counts in brackets)')
a.grid(axis='y',color='#ececec',lw=0.6); a.set_axisbelow(True)
a.set_title('a  Q1 share by publisher',loc='left',fontsize=8,fontweight='bold',color=TXT)
# b
r=pd.read_csv(f'{D}/shiftshare_results.csv')
terms=['total','composition','within','interaction']; tl=['Total\nchange','Publisher\ncomposition','Within\npublishers','Interaction']
x=np.arange(4); w=0.36
for i,(qq,c,lab) in enumerate([('Q2024',BLUE,'2024 quartiles'),('Q2019','#8fbcee','2019 quartiles')]):
    s=r[(r.quartiles==qq)&(r.scheme=='B')].set_index('term').loc[terms]
    xx=x+(i-0.5)*w
    b.bar(xx,s.est,w,color=c,edgecolor='white',lw=0.8,label=f'{lab} (Pleiades in Springer)')
    b.errorbar(xx,s.est,yerr=[s.est-s.lo,s.hi-s.est],fmt='none',ecolor=TXT,elinewidth=0.8,capsize=0)
    sa=r[(r.quartiles==qq)&(r.scheme=='A')].set_index('term').loc[terms]
    keep=[k for k in terms if k!='total']; xa=xx[1:]; sa=sa.loc[keep]
    b.scatter(xa+w*0.32,sa.est,marker='D',s=13,facecolor='white',edgecolor=TXT,lw=0.8,zorder=4)
    for xi,(tt,v) in zip(xx,s.est.items()):
        if tt=='composition': b.text(xi,-0.8,f'{v/s.est["total"]*100:.0f}%',ha='center',va='top',fontsize=6.2,color='white' if qq=='Q2024' else TXT,fontweight='bold')
b.axhline(0,color=TX2,lw=0.8)
b.set_xticks(x); b.set_xticklabels(tl,fontsize=6.8); b.set_ylim(-30,8)
b.set_ylabel('Change in Q1 share (percentage points)')
h,l=b.get_legend_handles_labels()
h.append(Line2D([],[],marker='D',ls='',mfc='white',mec=TXT,ms=4)); l.append('Pleiades separate (scheme A)')
b.legend(h,l,loc='lower right',frameon=False,fontsize=6.2,handlelength=1)
b.grid(axis='y',color='#ececec',lw=0.6); b.set_axisbelow(True)
b.set_title('b  Decomposition, 2021–24 to 2025',loc='left',fontsize=8,fontweight='bold',color=TXT)
fig.tight_layout(w_pad=1.2); fig.savefig('fig/fig5.png',dpi=300); fig.savefig('fig/fig5.pdf')
