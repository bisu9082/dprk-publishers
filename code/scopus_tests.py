"""Scopus publisher-group tests (Sections 2.5, 3.2, 3.3).
Input: data/pub_counts.csv, yearly counts of DPRK papers by publisher group
(ELS Elsevier, SPR Springer-branded, RU Pleiades/Russian family, CN Chinese publishers,
OTHER), 2007-2025. Scheme B (main) counts Pleiades inside Springer Nature.

1. Fisher exact test, 2025 against 2021-2024.
2. Change-point scan: for tau in 2016..2024, logit Pr(y=1) = a + b t + c 1[t>=tau] + d (t-tau)+,
   compared with the linear-trend model by a likelihood-ratio statistic, papers 2012-2025.
   Grouped binomial likelihood equals the paper-level likelihood.
"""
import sys, numpy as np, pandas as pd, statsmodels.api as sm
from scipy.stats import fisher_exact
D = sys.argv[1] if len(sys.argv) > 1 else 'data'
c = pd.read_csv(f'{D}/pub_counts.csv').set_index('Year')
tot = c.sum(axis=1)
groups = {'Elsevier': c.ELS, 'Springer Nature + Pleiades (B)': c.SPR + c.RU,
          'Springer-branded only (A)': c.SPR, 'Pleiades only (A)': c.RU,
          'Chinese publishers': c.CN, 'Other': c.OTHER}

def llf(k, n, X):
    return sm.GLM(np.c_[k, n - k], X, family=sm.families.Binomial()).fit().llf

for name, k in groups.items():
    a, b = k.loc[2025], tot.loc[2025] - k.loc[2025]
    cc, d = k.loc[2021:2024].sum(), (tot.loc[2021:2024] - k.loc[2021:2024]).sum()
    OR, pv = fisher_exact([[a, b], [cc, d]])
    ks, ns = k.loc[2012:2025], tot.loc[2012:2025]
    t = np.array(ks.index, float); one = np.ones_like(t)
    l0 = llf(ks, ns, np.c_[one, t])
    scan = {tau: 2 * (llf(ks, ns, np.c_[one, t, t >= tau, np.clip(t - tau, 0, None)]) - l0)
            for tau in range(2016, 2025)}
    best = max(scan, key=scan.get)
    print(f'{name:<32} 2024 {k[2024]/tot[2024]*100:5.1f}%  2025 {a/tot[2025]*100:5.1f}%  '
          f'OR {OR:.2f} (p={pv:.1e})  break {best}  supLR {scan[best]:.2f}')
