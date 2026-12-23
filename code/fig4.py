"""Enforcement-lag figure: (a) received vs accepted dates of DPRK-affiliated Elsevier papers
published in 2025-2026, (b) corresponding author and team composition by received date.
Input: data/elsevier_dprk_2025_2026.csv (dates from ScienceDirect article histories; no identifiers)."""
import sys, pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as mdates
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'axes.spines.top':False,'axes.spines.right':False,
 'axes.edgecolor':'#666666','axes.labelcolor':'#191919','xtick.color':'#666666','ytick.color':'#666666'})
BLUE='#257de0'; ORG='#f47230'; GREY='#9c9c9c'; LGREY='#d6d6d6'; TXT='#191919'; TX2='#666666'
D=sys.argv[1] if len(sys.argv)>1 else 'data'
h=pd.read_csv(f'{D}/elsevier_dprk_2025_2026.csv',parse_dates=['received','accepted'])
W0,W1=pd.Timestamp('2024-06-11'),pd.Timestamp('2024-10-18')
fig,(a,b)=plt.subplots(1,2,figsize=(6.85,2.9),gridspec_kw={'width_ratios':[1.35,1]})
# a
a.axvspan(W0,W1,color='#e6e6e6',lw=0,zorder=0)
d=h.dropna(subset=['received','accepted'])
for y,c,lab in [(2025,BLUE,'Published 2025'),(2026,ORG,'Published 2026')]:
    s=d[d.pub_year==y]; a.scatter(s.received,s.accepted,s=22,color=c,edgecolor='white',lw=0.7,zorder=3,label=f'{lab} (n={len(s)})')
lim=(pd.Timestamp('2024-01-01'),pd.Timestamp('2026-10-31'))
a.plot(lim,lim,color=LGREY,lw=0.8,zorder=1); a.text(pd.Timestamp('2026-04-20'),pd.Timestamp('2026-06-10'),'received =\naccepted',fontsize=6,color=TX2,ha='left',va='top')
def cnt(m): return f"{(m&(h.pub_year==2025)).sum()} + {(m&(h.pub_year==2026)).sum()}"
r=h.received; n_pre=cnt(r<W0); n_in=cnt((r>=W0)&(r<=W1)); n_post=cnt(r>W1)
for x,txt in [(pd.Timestamp('2024-03-10'),f'before\nwindow\n{n_pre}'),(W0+(W1-W0)/2,f'in\nwindow\n{n_in}'),(pd.Timestamp('2025-06-15'),f'after window\n{n_post}\n(2025 + 2026)')]:
    a.text(x,pd.Timestamp('2026-09-20'),txt,ha='center',va='top',fontsize=6.5,color=TX2,bbox=dict(fc='white',ec='none',pad=0.5))
a.set_xlim(*lim); a.set_ylim(pd.Timestamp('2024-06-01'),lim[1])
for ax in (a.xaxis,a.yaxis):
    ax.set_major_locator(mdates.MonthLocator(bymonth=[1,7])); ax.set_major_formatter(mdates.DateFormatter('%b %y'))
a.set_xlabel('Received'); a.set_ylabel('Accepted')
a.legend(loc='lower right',frameon=False,fontsize=6.5,handletextpad=0.3)
a.grid(color='#f0f0f0',lw=0.6); a.set_axisbelow(True)
a.set_title('a  Elsevier papers with DPRK authors, 2025–2026',loc='left',fontsize=8,color=TXT,fontweight='bold')
# b
h['grp']=np.where(h.received>W1,'late','early')   # one undated paper counted as early
rows=[('early','Corresponding author'),('late','Corresponding author'),('early','Author team'),('late','Author team')]
ylab=[]; yy=[3.3,2.5,1.0,0.2]
for (g,kind),y in zip(rows,yy):
    s=h[h.grp==g]; n=len(s)
    if kind=='Corresponding author':
        parts=[('DPRK',(s.corresponding_author=='DPRK').sum(),BLUE),('China',(s.corresponding_author=='China').sum(),GREY),('not stated',(s.corresponding_author=='none').sum(),LGREY)]
    else:
        parts=[('DPRK authors only',(s.team=='DPRK-only').sum(),BLUE),('with foreign co-authors',(s.team=='mixed').sum(),GREY)]
    left=0
    for lab,v,c in parts:
        if v: b.barh(y,v,left=left,height=0.62,color=c,edgecolor='white',lw=1)
        if v>=2: b.text(left+v/2,y,str(v),ha='center',va='center',fontsize=6.5,color='white' if c!=LGREY else TXT)
        left+=v
    ylab.append(('received before\n18 Oct 2024' if g=='early' else 'received after\n18 Oct 2024')+f' (n={n})')
b.set_yticks(yy); b.set_yticklabels(ylab,fontsize=6.3)
b.text(0,3.85,'Corresponding author located in',fontsize=6.8,color=TXT,fontweight='bold')
b.text(0,1.55,'Author team',fontsize=6.8,color=TXT,fontweight='bold')
from matplotlib.patches import Patch
b.legend(handles=[Patch(color=BLUE,label='DPRK / DPRK authors only'),Patch(color=GREY,label='China / with foreign co-authors'),Patch(color=LGREY,label='not stated')],
         loc='upper center',bbox_to_anchor=(0.4,-0.18),ncol=2,frameon=False,fontsize=6.2,handlelength=1)
b.set_xlim(0,21); b.set_ylim(-0.3,4.1); b.set_xlabel('Papers')
b.spines['left'].set_visible(False); b.tick_params(axis='y',length=0)
b.set_title('b  Senders before and after',loc='left',fontsize=8,color=TXT,fontweight='bold')
fig.tight_layout(w_pad=1.2); fig.savefig('fig/fig4.png',dpi=300); fig.savefig('fig/fig4.pdf')
