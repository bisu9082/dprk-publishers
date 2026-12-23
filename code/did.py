"""Difference-in-differences and event study (Table 2).
Input: data/oa_did_panel.csv (OpenAlex counts of articles and Elsevier-lineage articles
by country-year for KP, IR, CU, SY). Binomial logit with country and year fixed effects.
"""
import sys, numpy as np, pandas as pd, statsmodels.api as sm, statsmodels.formula.api as smf
D = sys.argv[1] if len(sys.argv) > 1 else 'data'
p = pd.read_csv(f'{D}/oa_did_panel.csv', keep_default_na=False)
p = p[p.year.between(2015, 2025)].copy()
p['post'] = ((p.country == 'KP') & (p.year == 2025)).astype(int)
p['kp_trend'] = np.where(p.country == 'KP', p.year - 2015, 0)

def fit(d, extra=''):
    m = smf.glm(f'els + non ~ post + C(country) + C(year){extra}', d,
                family=sm.families.Binomial()).fit()
    b, (lo, hi) = m.params['post'], m.conf_int().loc['post']
    return np.exp([b, lo, hi]), m.pvalues['post']

def show(name, r):
    (o, lo, hi), pv = r
    print(f'{name:<22} OR {o:.3f} ({lo:.3f}-{hi:.3f}) p={pv:.1e}')

show('baseline', fit(p))
show('with DPRK trend', fit(p, ' + kp_trend'))
for c in ['IR', 'CU', 'SY']:
    show(f'without {c}', fit(p[p.country != c]))

# event study, reference year 2023
for y in range(2015, 2026):
    p[f'e{y}'] = ((p.country == 'KP') & (p.year == y)).astype(int)
ev = [f'e{y}' for y in range(2015, 2026) if y != 2023]
m = smf.glm('els + non ~ ' + ' + '.join(ev) + ' + C(country) + C(year)', p,
            family=sm.families.Binomial()).fit()
ci = m.conf_int()
print('\nevent study (vs 2023)')
for e in ev:
    print(e[1:], f'{np.exp(m.params[e]):.2f} ({np.exp(ci.loc[e,0]):.2f}-{np.exp(ci.loc[e,1]):.2f})')
