#!/bin/sh
set -eu
cd "$(dirname "$0")/notes"
for name in unequal remainders cutoff convex sign increasing; do
    for pass in 1 2; do
        pdflatex -interaction=batchmode -halt-on-error "$name.tex"
    done
done
cp unequal.pdf ../reports/unequal-linear.pdf
cp remainders.pdf ../reports/remainders.pdf
cp cutoff.pdf ../reports/unequal-cutoff.pdf
cp convex.pdf ../reports/quantitative-equalization.pdf
cp sign.pdf ../reports/decreasing-gaps.pdf
cp increasing.pdf ../reports/increasing-gaps.pdf
