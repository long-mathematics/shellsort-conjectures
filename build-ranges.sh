#!/bin/sh
set -eu
cd "$(dirname "$0")/notes"
for pass in 1 2; do
    pdflatex -interaction=batchmode -halt-on-error equal.tex
    pdflatex -interaction=batchmode -halt-on-error ranges.tex
done
cp ranges.pdf ../reports/sign-ranges.pdf
cp equal.pdf ../reports/equal-columns.pdf
