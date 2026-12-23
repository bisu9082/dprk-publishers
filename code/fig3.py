"""Figure 3 from aggregated Scopus counts."""
import pandas as pd,numpy as np,re,matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'axes.spines.top':False,'axes.spines.right':False,
 'axes.edgecolor':'#666666','xtick.color':'#666666','ytick.color':'#666666','hatch.color':'white','hatch.linewidth':0.6})
BLUE='#257de0'; ORG='#f47230'; AQUA='#00b894'; GREY='#c8c8c8'; TXT='#191919'; TX2='#666666'
import sys
D=sys.argv[1] if len(sys.argv)>1 else 'data'
t=pd.read_csv(f'{D}/fig2_counts.csv',index_col=0)  # Scopus counts by year and publisher group
s=t.div(t.sum(1),axis=0)*100
fig,(a,b)=plt.subplots(1,2,figsize=(6.85,2.8),gridspec_kw={'width_ratios':[1.25,1]})
yrs=t.index.values; w=0.78
# panel a: 100% stacked, Springer platform = SPR+PLE
parts=[('Elsevier',s.ELS,BLUE),('Springer Nature (incl. Pleiades)',s.SPR+s.PLE,ORG),('Other publishers',s.OTH,GREY)]
bot=np.zeros(len(yrs))
for lab,v,c in parts:
    bars=a.bar(yrs,v.values,w,bottom=bot,color=c,edgecolor='white',lw=1.0,label=lab); bars[-1].set_alpha(0.5)
    bot+=v.values
for x,v in zip(yrs,s.ELS): a.text(x,v/2,f'{v:.0f}',ha='center',va='center',fontsize=5.8,color='white') if v>=6 else None
for x,v,base in zip(yrs,s.SPR+s.PLE,s.ELS): a.text(x,base+v/2,f'{v:.0f}',ha='center',va='center',fontsize=5.8,color=TXT,zorder=3) if v>=8 else None
a.set_xticks(yrs); a.set_xticklabels([str(y)[2:] if y<2026 else "26*" for y in yrs]); a.set_xlabel('Year (26* = 2026, provisional, faded)')
a.set_ylim(0,100); a.set_ylabel('Share of DPRK articles (%)')
a.legend(loc='upper left',bbox_to_anchor=(0,-0.22),ncol=3,frameon=False,fontsize=6.5,handlelength=1.2,columnspacing=0.8)
a.set_title('a  Publisher composition of DPRK articles',loc='left',fontsize=8,fontweight='bold',color=TXT)
a.text(2026,s.ELS[2026]+1.5,f'{s.ELS[2026]:.0f}',ha='center',va='bottom',fontsize=5.8,color=BLUE,zorder=3,bbox=dict(fc='white',ec='none',pad=0.4))
# panel b: counts within Springer platform
yy=[y for y in yrs if y>=2019]; tt=t.loc[yy]
b1=b.bar(yy,tt.SPR,w,color=ORG,edgecolor='white',lw=1.0,label='Springer-branded'); b1[-1].set_alpha(0.5)
b2=b.bar(yy,tt.PLE,w,bottom=tt.SPR,color=AQUA,edgecolor='white',lw=1.0,label='Pleiades'); b2[-1].set_alpha(0.5)
for x in yy:
    b.text(x,tt.SPR[x]+tt.PLE[x]+3,f'{int(tt.PLE[x])}',ha='center',va='bottom',fontsize=6,color='#007a62')
b.set_xticks(yy); b.set_xticklabels([str(y)[2:] if y<2026 else "26*" for y in yy]); b.set_xlabel('Year')
b.set_ylabel('DPRK articles (count)'); b.set_ylim(0,max(tt.SPR+tt.PLE)*1.15)
b.text(2018.6,max(tt.SPR+tt.PLE)*1.1,'number above bar = Pleiades',fontsize=6,color=TX2,va='top')
b.legend(loc='upper left',bbox_to_anchor=(0,-0.22),ncol=2,frameon=False,fontsize=6.5,handlelength=1.2,columnspacing=1)
b.set_title('b  Springer Nature, by imprint',loc='left',fontsize=8,fontweight='bold',color=TXT)
b.grid(axis='y',color='#ececec',lw=0.6); b.set_axisbelow(True)
fig.subplots_adjust(left=0.08,right=0.99,top=0.9,bottom=0.27,wspace=0.28); fig.savefig('fig/fig3.png',dpi=300); fig.savefig('fig/fig3.pdf')
print(t.loc[2019:].astype(int).to_string())
