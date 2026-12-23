"""Journal-tier cost: shift-share decomposition of the Q1 share (Section 3.5, Table 3).
Input: data/tier_papers.csv (one row per DPRK paper 2021-2025: year, publisher group,
SCImago best quartile 2024 and 2019; no identifiers). Groups: ELS, SPR, PLE, OTH.
Scheme B merges SPR and PLE (Springer Nature platform); scheme A keeps them apart.
Delta = composition sum (s1-s0) q0 + within sum s0 (q1-q0) + interaction sum (s1-s0)(q1-q0).
Percentile 95% intervals from 2,000 bootstrap resamples within each period (seed 1).
"""
import sys, numpy as np, pandas as pd
D = sys.argv[1] if len(sys.argv) > 1 else 'data'
t = pd.read_csv(f'{D}/tier_papers.csv', keep_default_na=False)

def decomp(pre, post, g):
    G = sorted(set(pre[g]) | set(post[g]))
    s0, s1 = pre[g].value_counts(normalize=True).reindex(G, fill_value=0), post[g].value_counts(normalize=True).reindex(G, fill_value=0)
    q0 = pre.groupby(g).q1.mean().reindex(G).fillna(0); q1 = post.groupby(g).q1.mean().reindex(G).fillna(0)
    comp, within, inter = ((s1 - s0) * q0).sum(), (s0 * (q1 - q0)).sum(), ((s1 - s0) * (q1 - q0)).sum()
    return 100 * np.array([comp + within + inter, comp, within, inter])

rng = np.random.default_rng(1)
res = []
for col in ['Q2024', 'Q2019']:
    x = t[t[col] != ''].copy(); x['q1'] = (x[col] == 'Q1').astype(float)
    x['B'] = x.group.replace({'PLE': 'SPR'}); x['A'] = x.group
    pre, post = x[x.Year.between(2021, 2024)], x[x.Year == 2025]
    print(f'{col}: matched {len(x)/len(t[t.Year.between(2021,2025)])*100:.1f}%; n {len(pre)}/{len(post)}; '
          f'Q1 {pre.q1.mean()*100:.1f} -> {post.q1.mean()*100:.1f}')
    for sch in ['B', 'A']:
        est = decomp(pre, post, sch)
        bs = np.array([decomp(pre.sample(len(pre), replace=True, random_state=rng.integers(1e9)),
                              post.sample(len(post), replace=True, random_state=rng.integers(1e9)), sch)
                       for _ in range(2000)])
        lo, hi = np.percentile(bs, [2.5, 97.5], axis=0)
        lab = ['total', 'composition', 'within', 'interaction']
        res += [dict(quartiles=col, scheme=sch, term=l, est=e, lo=a_, hi=b_) for l, e, a_, b_ in zip(lab, est, lo, hi)]
        print(f'  scheme {sch}: ' + '; '.join(f'{l} {e:.1f} [{a:.1f}, {b:.1f}]' for l, e, a, b in zip(lab, est, lo, hi))
              + f'  (composition share {est[1]/est[0]*100:.0f}%)')
pd.DataFrame(res).to_csv(f'{D}/shiftshare_results.csv', index=False)
