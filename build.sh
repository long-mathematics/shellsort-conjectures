#!/bin/sh
set -eu
cd "$(dirname "$0")"
(cd notes
for x in review three full separation yu worst; do
  pdflatex -interaction=batchmode -halt-on-error "$x.tex"
  pdflatex -interaction=batchmode -halt-on-error "$x.tex"
done)
python3 assemble.py "${1:-shellsort.pdf}"
