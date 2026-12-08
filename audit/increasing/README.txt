INCREASING GAPS   |   8 DECEMBER 2026

Proposed result. For n>=1, 1<h<g and gcd(h,g)=1, the expected third-pass
exchange count is strictly below n psi(h,g). The limit of the deficit
for each fixed such pair is strictly positive. This is an AI-assisted
research draft with internal checks. No external review or formal
verification is claimed.

Start at reports/increasing-gaps.pdf. Its TeX source is notes/increasing.tex.
The detailed arguments in this directory are part of the proof. The
common counter identity and quadratic comparison are in notes/ranges.tex,
notes/convex.tex and notes/sign.tex. The reduction for the linear term
is equation (1) in notes/unequal.tex. The equal-column interlacing
theorem and the old 522-pair survey are unnecessary for this proof.

Coverage

  n<=g, 4<=h<g             notes/sign.tex Section 8
  h=2,3                    notes/remainders.tex and audit/third/h3/three.txt
  h>=1000                  notes/ranges.tex Theorem A

For n>g the remaining cases are as follows.

  4<=h<=48, h<g<=100       orbits/proof.txt, orbits/all.tsv
  4<=h<=48, 101<=g<=500    window/proof.txt, window/all.tsv
  4<=h<=48, 501<=g         circle/circle.txt, circle/cutoff.log
  49<=h<=999, h<g          dispersion/dispersion.txt, dispersion/dispersion.log

These ranges are exhaustive. The first calculation also includes every
pair with 49<=h<=59 and h<g<=100. The finite arithmetic varies gaps,
remainders, directions or proof parameters. It does not assume a maximum
input length. In particular, the last two methods each have a separate
bound for all g>1000. The proof uses the finite reverse linear certificate
only for g<=1000. The separate linear theorem for unbounded g at h<=18
is retained as an earlier result.

What changed from the earlier survey

Taking absolute values separately can lose the cancellation between
ordered pairs with the same three Fourier frequencies. The new proof
groups them first and compares their common complex power to a signed
real radial power. It also retains the actual linear contribution.
Both Fourier runs use orbits/orbits.cpp. Above g=100 it restricts the
spectrum and includes an explicit bound for everything omitted. The
initial interval in window/proof.txt is essential in this range.

The first and second tables have 2,336 and 10,911 pairs, respectively.
The columns give h, g, number of prefix inequalities, largest certified
upper bound in units of 2^(-39), and a remainder attaining it. These
are bounds on the normalized prefixes, not measured inversion counts.
Every upper bound is negative. The old survey used a different inequality
and units of 2^(-38). Its 217 inconclusive rows all occur in orbits/all.tsv.
The signed comparison does not infer anything from a positive upper
bound in the old calculation.

At (4,7) the q=1 value c=1/5 is justified only jointly with the sharpened
curvature estimate. The proof gives the quadratic table, checked by orbits/exception.py. A second
derivation and the arithmetic audit are in window/review.txt. The
dispersion estimate uses an earlier bound on the deleted probability,
including the envelope in audit/third/convex. The additional rows for
60<=h<=67 use the same scalar verifier as the decreasing paper.

Reproduction

From the repository root with assertions enabled, run

    bash audit/verify-sign.sh increasing

This also checks the earlier certificates for first gap three, the
finite reverse linear term and the deleted-probability envelope. It
preserves the old survey as a regression test. The default command
without an argument also checks decreasing gaps. See REPRODUCE.txt.

To run just the new arithmetic with those shared results assumed, use

    bash audit/increasing/run.sh

This rebuilds the scalar tables, compares the dispersion and circle
outputs, checks the initial and omitted-frequency constants, and
recomputes both Fourier tables including their pair lists and counts.
It finally runs the separate circle and dispersion calculations in
circle/fixed-circle.py and dispersion/direct.py. These use different
enclosures, so compare each one with its own log. The reasons they
suffice are in circle/fixed-circle.txt and dispersion/audit.txt.
The scripts use Python 3.10+, NumPy and C++17 with OpenMP and signed
128-bit integers. Bash, cmp, diff, awk and sort are used by the runner.
The inherited first-gap-three grid additionally uses SciPy.

Limits of these checks

The programs test explicit sufficient inequalities, using integer
bounds. They cannot certify the mathematical reductions or their own
implementation. The Fourier runs share a program. The independent
calculations for dispersion and the circle share mathematical inputs.
An external review should pay particular attention to the time split,
the two treatments of unequal tag weights, and the passage from finite
cells to unbounded second gaps and input lengths.
