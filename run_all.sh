#!/bin/sh
# Reproduce all statistics and figures from the files in data/.
set -e
mkdir -p fig
for s in scopus_tests did ri monthscan shiftshare fig1 fig2 fig3 fig4 fig5; do
  echo "== $s"; python3 code/$s.py data
done
