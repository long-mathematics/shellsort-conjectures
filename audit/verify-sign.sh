#!/usr/bin/env bash
# Recompute the finite checks in reports/decreasing-gaps.pdf.
set -euo pipefail
cd "$(dirname "$0")"
mode=${1:-all}
case "$mode" in
    decreasing|increasing|all) ;;
    *) echo "Usage: bash audit/verify-sign.sh [decreasing|increasing|all]" >&2; exit 2 ;;
esac
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-8}
export PYTHONDONTWRITEBYTECODE=1
python3 -c 'if not __debug__: raise RuntimeError("Enable Python assertions")'
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
compile() {
    "${CXX:-g++}" -std=c++17 -O3 -fopenmp "$1" -o "$work/$2"
}
compare() {
    diff -u "$1" -
    echo "Matched $1"
}
echo "Fixed-mean loss constants"
python3 third/moments/scalar.py 19 59 | compare third/moments/scalar.tsv
compile third/moments/fourier.cpp fourier

if [[ $mode != increasing ]]; then
    echo "Decreasing gaps, including the three-residue calculation"
    python3 check_g3.py | compare check_g3.log
    sh ranges/run.sh > "$work/grid.log"
    head -2 "$work/grid.log"
    # The rule generator checks exact moments. Rounded nodes may vary with SciPy.
    tail -n +3 "$work/grid.log" > "$work/rows"
    cmp -s "$work/rows" ranges/final.log || echo "Grid transcript differs. See REPRODUCE.txt." >&2
    python3 ranges/grid.py 5 18 | python3 third/analytic/check.py "$work/rows"
    compile third/linear/unequal.cpp unequal
    "$work/unequal" 3 1000 | compare third/linear/unequal-check.log
    python3 third/convex/envelope.py | compare third/convex/envelope.log
    compile third/convex/bounds.cpp bounds
    "$work/bounds" 60 1000 | compare third/convex/bounds.log
    python3 third/moments/inputs.py | "$work/fourier" | compare third/moments/fourier.log
    python3 third/analytic/below_check.py | compare third/analytic/below_check.log
fi

if [[ $mode != decreasing ]]; then
    echo "Increasing gaps, including first gap three"
    python3 third/h3/constants.py
    python3 third/h3/grid3.py 4 49 > "$work/grid.in"
    compile third/h3/all3.cpp all3
    "$work/all3" < "$work/grid.in" > "$work/fresh.log"
    (cd "$work" && python3 "$OLDPWD/third/h3/verify.py" fresh.log)
    cmp -s "$work/fresh.log" third/h3/all3.log || echo "First-gap-three transcript differs. See REPRODUCE.txt." >&2
    compile third/reverse/reverse.cpp reverse
    "$work/reverse" 4 999 | compare third/reverse/reverse-all.log
    python3 third/reverse/infinite.py 2 18 | compare third/reverse/verified.log
    python3 third/moments/inputs.py --reverse | "$work/fourier" --reverse | compare third/moments/reverse.log
    python3 third/moments/inputs.py --survey | "$work/fourier" --survey > "$work/survey.tsv"
    python3 third/moments/check_survey.py "$work/survey.tsv"
    compare third/moments/survey.tsv < "$work/survey.tsv"
    if [[ $mode == increasing ]]; then
        python3 third/convex/envelope.py | compare third/convex/envelope.log
    fi
    bash increasing/run.sh
fi
echo "Completed the selected checks ($mode)."
