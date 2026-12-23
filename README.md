# Publishers as sanctions intermediaries: data and code

Code and aggregated data for

> Shin M, Yoo J, Kang K. Publishers as sanctions intermediaries: the relocation of North Korean
> research output, 2015–2026. Manuscript submitted to *Scientometrics*.

## Contents

| Path | Content | Paper |
|---|---|---|
| `code/scopus_tests.py` | Fisher tests and change-point scan by publisher group | Sections 3.2, 3.3 |
| `code/did.py` | Difference-in-differences, leave-one-out and event study | Table 2 |
| `code/ri.py` | Placebo test across 182 countries | Section 3.2, Fig. 2b |
| `code/monthscan.py` | Monthly change-point scan, quarterly shares | Section 3.4 |
| `code/shiftshare.py` | Shift-share decomposition of the Q1 share, bootstrap | Table 3, Fig. 5b |
| `code/fig1.py` ... `code/fig5.py` | Figures 1 to 5 | Figs. 1–5 |
| `data/pub_counts.csv` | Scopus: DPRK papers by year and publisher group, 2007–2025 | |
| `data/fig2_counts.csv` | Scopus: DPRK articles by year and publisher group, 2015–2026 | |
| `data/yearly_2007_2025.csv` | Scopus: yearly totals and shares | |
| `data/ru_journals.csv` | Scopus: Russian-family journals and their Scopus coverage start | |
| `data/tier_papers.csv` | Scopus: one row per paper 2021–2025 with year, publisher group and SCImago quartile only | Table 3 |
| `data/oa_*.csv` | OpenAlex counts (articles and Elsevier-lineage articles) by country, year and month | |
| `data/elsevier_dprk_2025_2026.csv` | Received and accepted dates, corresponding-author country and team type of DPRK-affiliated Elsevier papers published 2025–2026 (no identifiers) | Fig. 4 |
| `data/policy_captures.csv` | Archived captures of the Elsevier sanctions policy page (Arquivo.pt), checked 23 December 2026 | Table 1 |

`code/oa_pull.py`, `code/oa_month.py` and `code/oa_allc.py` regenerate the OpenAlex files from the public API (results depend on the retrieval date; ours: 23 December 2026).

## Data sources and restrictions

Scopus record-level data (titles, authors, affiliations, identifiers) cannot be redistributed under the
Scopus licence. We therefore release only counts and a de-identified paper table without titles,
authors or identifiers. The Scopus queries are given in Section 2.1 of the paper (extraction
21 December 2026). OpenAlex data are CC0.

No individual paper, journal or researcher is identified in these files.

## Reproduce

```
pip install -r requirements.txt
./run_all.sh
```

Bootstrap intervals use a fixed seed (1). Expected output matches the values reported in the paper.

## Licence

Code: MIT. Data files: CC BY 4.0.
