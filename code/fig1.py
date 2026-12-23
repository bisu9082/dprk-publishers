"""Figure 1: (a) Elsevier sanctions-policy text over time (archived captures),
(b) quarterly Elsevier share of DPRK-affiliated articles and of three sanctioned controls.
Inputs: data/policy_captures.csv, data/oa_month.csv."""
import sys, pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as mdates
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'axes.spines.top':False,'axes.spines.right':False,
 'axes.edgecolor':'#666666','axes.labelcolor':'#191919','xtick.color':'#666666','ytick.color':'#666666','hatch.linewidth':0.6})
BLUE='#257de0'; GREY='#9c9c9c'; TXT='#191919'; TX2='#666666'
D=sys.argv[1] if len(sys.argv)>1 else 'data'
T=pd.Timestamp
cap=pd.read_csv(f'{D}/policy_captures.csv',parse_dates=['capture_date'])
m=pd.read_csv(f'{D}/oa_month.csv',keep_default_na=False); m['q']=(m.month-1)//3
q=m.groupby(['country','year','q'])[['els','total']].sum().reset_index()
q['date']=pd.to_datetime(dict(year=q.year,month=q.q*3+2,day=15)); q['sh']=q.els/q.total*100
X0,X1=T('2019-11-01'),T('2027-04-01')
fig,(a,b)=plt.subplots(2,1,figsize=(6.85,3.9),sharex=True,gridspec_kw={'height_ratios':[0.95,2.2],'hspace':0.12})
# a: policy states. Colours darken with restrictiveness; hatched = state unknown between captures.
S=['#eef4fc','#a8cbf3','#5c9fea',BLUE]
segs=[(T('2019-11-01'),T('2020-02-04'),S[0],''),(T('2020-02-04'),T('2023-11-23'),'white','////'),
      (T('2023-11-23'),T('2024-06-11'),S[1],''),(T('2024-06-11'),T('2024-10-18'),'white','////'),
      (T('2024-10-18'),T('2024-11-04'),S[2],''),(T('2024-11-04'),T('2025-10-05'),'white','////'),
      (T('2025-10-05'),X1,S[3],'')]
for x0,x1,c,h in segs:
    a.barh(0,(x1-x0).days,left=x0,height=0.55,color=c,edgecolor='#b5b5b5' if h else 'none',hatch=h,lw=0)
a.barh(0,(T('2023-11-23')-T('2019-11-01')).days,left=T('2019-11-01'),height=0.55,color='none',edgecolor='none')
lab=[(T('2020-02-04'),'DPRK not\nlisted',TXT,'left',T('2019-11-20')),
     (None,'date of listing not captured',TX2,'center',T('2022-01-01')),
     (None,'listed; journal-ready\nworks accepted',TXT,'center',T('2024-02-28')),
     (None,'exception\nremoved',TXT,'center',T('2024-10-27')),
     (None,'authors located in the\nDPRK cannot be published','white','left',T('2025-10-25'))]
for _,txt,c,ha,x in lab:
    if txt.startswith('listed') or txt.startswith('exception'): continue
    a.text(x,0,txt,ha=ha,va='center',fontsize=6.2,color=c,linespacing=1.05,bbox=dict(fc='white',ec='none',pad=0.6) if c==TX2 else None)
# labels for the two short states, below the bar with leader lines
a.annotate('listed; journal-ready works accepted',xy=(T('2024-02-28'),-0.3),xytext=(T('2023-11-10'),-0.95),ha='right',va='center',
           fontsize=6.2,color=TXT,arrowprops=dict(arrowstyle='-',color=TX2,lw=0.6,shrinkA=1,shrinkB=0))
a.annotate('journal-ready exception removed',xy=(T('2024-10-26'),-0.3),xytext=(T('2025-01-20'),-0.95),ha='left',va='center',
           fontsize=6.2,color=TXT,arrowprops=dict(arrowstyle='-',color=TX2,lw=0.6,shrinkA=1,shrinkB=0))
a.text(T('2025-05-01'),0,'not captured',ha='center',va='center',fontsize=6.2,color=TX2,bbox=dict(fc='white',ec='none',pad=0.6))
for d in cap.capture_date.unique():
    a.scatter([d],[0.42],marker='v',s=16,color=TXT,zorder=5,clip_on=False)
a.text(X0+pd.Timedelta(days=10),0.72,'▼ archived capture of the policy page',fontsize=6,color=TX2,va='center')
a.set_ylim(-1.25,0.9); a.set_yticks([]); a.spines['left'].set_visible(False); a.spines['bottom'].set_visible(False)
a.tick_params(axis='x',length=0)
a.set_title('a  Elsevier trade-sanctions policy on DPRK authors',loc='left',fontsize=8,color=TXT,fontweight='bold')
# b: quarterly share
b.axvspan(T('2024-06-11'),T('2024-10-18'),color='#e6e6e6',lw=0,zorder=0)
b.axvspan(T('2026-01-01'),T('2026-12-31'),facecolor='none',edgecolor='#d0d0d0',hatch='////',lw=0,zorder=0)
labs={'IR':'Iran','CU':'Cuba','SY':'Syria'}; sty={'IR':'-','SY':(0,(4,1.5)),'CU':(0,(1,1.2))}
for c in ['IR','SY','CU']:
    d=q[q.country==c]; b.plot(d.date,d.sh,color=GREY,lw=1.3,ls=sty[c],zorder=2)
    b.text(d.date.iloc[-1]+pd.Timedelta(days=25),d.sh.iloc[-1],labs[c],color=TX2,va='center',fontsize=7)
d=q[q.country=='KP']; b.plot(d.date,d.sh,color=BLUE,lw=2,zorder=3); b.scatter(d.date,d.sh,s=12,color=BLUE,edgecolor='white',lw=0.8,zorder=4)
b.text(T('2021-02-01'),37,'DPRK',color=BLUE,fontsize=8,fontweight='bold')
b.text(T('2026-07-01'),39.5,'2026\n(hold-out)',ha='center',va='top',fontsize=6.5,color=TX2,bbox=dict(fc='white',ec='none',pad=1))
b.set_ylim(0,40); b.set_xlim(X0,X1)
b.set_ylabel('Elsevier share of\narticles (%)'); b.xaxis.set_major_locator(mdates.YearLocator()); b.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
b.grid(axis='y',color='#ececec',lw=0.6); b.set_axisbelow(True)
b.set_title('b  Quarterly Elsevier share, DPRK and sanctioned countries with a publishing licence',loc='left',fontsize=8,color=TXT,fontweight='bold')
fig.subplots_adjust(left=0.09,right=0.96,top=0.93,bottom=0.08)
fig.savefig('fig/fig1.png',dpi=300); fig.savefig('fig/fig1.pdf')
