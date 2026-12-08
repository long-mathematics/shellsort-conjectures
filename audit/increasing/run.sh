#!/usr/bin/env bash
# Additional increasing-gap certificates. The main runner also checks
# the earlier linear, envelope and first-gap-three inputs.
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-8}
export PYTHONDONTWRITEBYTECODE=1
python3 -c 'if not __debug__: raise RuntimeError("Enable assertions")'
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mom=../third/moments
python3 "$mom/scalar.py" 4 18 | diff -u orbits/small.tsv -
python3 "$mom/scalar.py" 19 59 | diff -u "$mom/scalar.tsv" -
python3 "$mom/scalar.py" 60 67 | diff -u dispersion/extra.tsv -
python3 dispersion/dispersion.py "$mom/scalar.tsv" | diff -u dispersion/dispersion.log -
python3 circle/cutoff.py | diff -u circle/cutoff.log -
python3 window/constants.py
python3 orbits/exception.py | diff -u orbits/exception.log -
echo "Scalar, dispersion and circle checks passed"
"${CXX:-g++}" -std=c++17 -O3 -fopenmp orbits/orbits.cpp -o "$tmp/orbits"
python3 orbits/data.py 4 59 5 100 "$mom/scalar.tsv" |
    "$tmp/orbits" 4 59 5 100 > "$tmp/small"
cmp "$tmp/small" orbits/all.tsv
python3 orbits/check.py "$tmp/small"
# Bound memory by splitting the middle calculation into 50-gap batches.
# Generate dyadic inputs concurrently with at most eight processes.
starts=(101 151 201 251 301 351 401 451)
pids=()
for g in "${starts[@]}"; do
    python3 orbits/data.py 4 48 "$g" "$((g+49))" "$mom/scalar.tsv" > "$tmp/$g.in" &
    pids+=("$!")
done
failed=0
for pid in "${pids[@]}"; do wait "$pid" || failed=1; done
test "$failed" = 0
for g in "${starts[@]}"; do
    "$tmp/orbits" 4 48 "$g" "$((g+49))" < "$tmp/$g.in" > "$tmp/$g.tsv"
done
{
    head -1 "$tmp/101.tsv"
    awk 'FNR>1' "$tmp"/*.tsv | LC_ALL=C sort -k1,1n -k2,2n
} > "$tmp/all"
cmp "$tmp/all" window/all.tsv
python3 window/check.py "$tmp/all"
python3 circle/fixed-circle.py | diff -u circle/fixed-circle.log -
python3 dispersion/direct.py "$mom/scalar.tsv" dispersion/extra.tsv | diff -u dispersion/direct.log -
echo "The alternative circle and dispersion calculations passed"
