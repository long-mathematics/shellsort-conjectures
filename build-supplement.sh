#!/bin/sh
set -eu
cd "$(dirname "$0")"
(cd notes
for x in audit threshold cycles g3 g4 fixed infinite nonattainment; do
  pdflatex -interaction=batchmode -halt-on-error "$x.tex"
  pdflatex -interaction=batchmode -halt-on-error "$x.tex"
done)
python3 assemble.py "${1:-reports/three-pass-audit.pdf}" supplement
