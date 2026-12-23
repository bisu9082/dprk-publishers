"""Monthly change-point scan of the DPRK Elsevier share (Section 3.4).
Input: data/oa_month.csv (OpenAlex monthly article counts, Jan 2021 - Dec 2025 used).
Model: logit share = a + b t + c 1[t >= tau]; likelihood ratio against the trend model,
tau from month 18 (Jul 2022) to month 57 (Oct 2025). Also prints quarterly shares.
"""
import sys, numpy as np, pandas as pd, statsmodels.api as sm
D = sys.argv[1] if len(sys.argv) > 1 else 'data'
m = pd.read_csv(f'{D}/oa_month.csv', keep_default_na=False)
m = m[(m.country == 'KP') & (m.year <= 2025)].sort_values(['year', 'month']).reset_index(drop=True)
k, n, t = m.els.values, m.total.values, np.arange(len(m))
llf = lambda X: sm.GLM(np.c_[k, n - k], X, family=sm.families.Binomial()).fit().llf
base = np.c_[np.ones(len(t)), t]; l0 = llf(base)
scan = pd.Series({b: 2 * (llf(np.c_[base, t >= b]) - l0) for b in range(18, 58)})
for b in scan.sort_values(ascending=False).index[:4]:
    print(f"step at {m.year[b]}-{m.month[b]:02d}: LR {scan[b]:.1f}")
q = m.assign(q=(m.month - 1) // 3 + 1).groupby(['year', 'q'])[['els', 'total']].sum()
print((q.els / q.total * 100).round(1).loc[2024:].to_string())
