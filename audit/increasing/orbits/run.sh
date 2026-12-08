#!/usr/bin/env bash
# Run with the path to audit/third/moments as the only argument.
set -euo pipefail
test "$#" -eq 1
moments=$(cd "$1" && pwd)
cd "$(dirname "$0")"
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-8}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 "$moments/scalar.py" 4 18 > "$tmp/small.tsv"
cmp "$tmp/small.tsv" small.tsv
python3 "$moments/scalar.py" 19 59 > "$tmp/scalar.tsv"
cmp "$tmp/scalar.tsv" "$moments/scalar.tsv"
"${CXX:-g++}" -std=c++17 -O3 -fopenmp orbits.cpp -o "$tmp/orbits"
python3 data.py 4 59 5 100 "$tmp/scalar.tsv" | "$tmp/orbits" 4 59 5 100 > "$tmp/all.tsv"
cmp "$tmp/all.tsv" all.tsv
python3 exception.py | diff -u exception.log -
python3 check.py "$tmp/all.tsv"
