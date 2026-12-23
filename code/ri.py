"""Placebo (randomization) test across countries (Section 2.5, eq. for Delta_c; Fig. 1b).
Input: data/oa_allc.csv, OpenAlex article counts and Elsevier-lineage counts by country-year.
Eligible: mean of at least 100 articles per year in 2019-2024, a complete 2015-2025 series and
at least one Elsevier article in both periods. Delta_c compares the change in logit Elsevier
share (2025 vs mean of 2021-2024 yearly shares) with that of all other countries pooled.
"""
import sys, numpy as np, pandas as pd
D = sys.argv[1] if len(sys.argv) > 1 else 'data'
a = pd.read_csv(f'{D}/oa_allc.csv', keep_default_na=False)   # keep 'NA' (Namibia)
lg = lambda p: np.log(p / (1 - p))
W = a.groupby('year')[['total', 'els']].sum()
mean_pre = lambda x: lg((x.els / x.total).loc[2021:2024].mean())
elig = a[a.year.between(2019, 2024)].groupby('country').total.mean()
r = {}
for c in elig[elig >= 100].index:
    g = a[a.country == c].set_index('year')
    if not all(y in g.index for y in range(2015, 2026)): continue
    if g.loc[2021:2024, 'els'].sum() == 0 or g.loc[2025, 'els'] == 0: continue
    o = W.sub(g[['total', 'els']], fill_value=0)
    r[c] = (lg(g.loc[2025, 'els'] / g.loc[2025, 'total']) - lg(o.loc[2025, 'els'] / o.loc[2025, 'total'])) \
           - (mean_pre(g) - mean_pre(o))
s = pd.Series(r).sort_values()
s.to_csv(f'{D}/ri_dlogit.csv', header=['dlogit'])
n, rank = len(s), int((s <= s['KP']).sum())
print(f'countries {n}; DPRK {s["KP"]:.2f}, rank {rank}, randomization p = {rank}/{n} = {rank/n:.4f}')
print('next lowest', s.iloc[1:3].round(2).to_dict())
print(f'median {s.median():.2f}, SD {s.std():.2f}; IR {s["IR"]:.2f}, CU {s["CU"]:.2f}, SY {s["SY"]:.2f}')
