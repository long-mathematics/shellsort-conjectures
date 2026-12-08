#!/usr/bin/env bash
# Additional checks for the decreasing proof. Run the original sweep separately.
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-8}
export PYTHONDONTWRITEBYTECODE=1
python3 -c 'if not __debug__: raise RuntimeError("Enable Python assertions")'
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
compare() {
    diff -u "$1" -
    echo "Matched $1"
}
compile() {
    "${CXX:-g++}" -std=c++20 -O3 -fopenmp "$1" -o "$work/$2"
}
table=../third/moments/scalar.tsv
python3 counters.py | compare counters.log
python3 triples.py | compare triples.log
compile linear.cpp linear
"$work/linear" | compare linear.log
python3 ranges/margins.py | compare ranges/margins.log
python3 ../ranges/grid.py 5 18 > "$work/grid"
compile ranges/direct.cpp minima
"$work/minima" ../ranges/final.log < "$work/grid" | compare ranges/direct.log
python3 middle/scalar_independent.py "$table" | compare middle/scalar_independent.log
compile middle/direct.cpp direct
python3 middle/independent_inputs.py "$table" | "$work/direct" | compare middle/direct.log
python3 convex/independent.py | compare convex/independent.log
