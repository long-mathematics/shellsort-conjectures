#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
"${CXX:-g++}" -std=c++17 -O3 -fopenmp all_sizes.cpp -o "$work/sizes"
python3 grid.py 5 18 > "$work/input"
"$work/sizes" < "$work/input" > "$work/output"
python3 - "$work/output" <<'PY'
from math import gcd
from sys import argv
from grid import grid
with open(argv[1]) as f:
    assert next(f).strip() == 'h g nodes samples last_k min_k min_b slack_units_2^-46'
    rows = [list(map(int,line.split())) for line in f]
pairs = [(h,g) for h in range(5,19) for g in range(4,h) if gcd(g,h)==1]
assert [(r[0],r[1]) for r in rows] == pairs and len(rows)==66
for h,g,j,count,last,k,b,slack in rows:
    ks = list(grid(h,g))
    assert count==len(ks) and last==ks[-1] and k in ks and 0<=b<h
    assert slack > 0
print(len(rows),'pairs and',sum(r[3] for r in rows),'sampled column lengths passed.')
print('Minimum slack in units of 2^-46:',min(r[-1] for r in rows))
PY
cat "$work/output"
