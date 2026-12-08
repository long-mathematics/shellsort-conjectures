THIRD AUDIT AND UNEQUAL COLUMNS   |   8 DECEMBER 2026

Read reports/decreasing-gaps.pdf first. Theorem and code are research
drafts. The parallel reviews were internal and AI-assisted. They do not
supply external peer review or a formal verification in a proof assistant.
REPRODUCE.txt gives commands for every certificate used here.

Review of the prior drafts at 01eabde

The analytic and equal directories contain the reviews of the uniform
bounds, reciprocal grid, equal-length argument and Hibbard deduction.
No substantive flaw was found in those statements. The initial review
reran a subset of the 66 grid jobs. A subsequent full build and run of
audit/ranges/run.sh matched every row of audit/ranges/final.log. The
separate check of all grid inputs and 60 rational evaluations also passed.
The alternative proof in equal/algebra.txt removes a subdivision check
from the equal-length argument. None of the new middle-range comparisons
requires the equal-length compression argument.

Proof for decreasing gaps

1. At second gaps 2 and 3 use the earlier pairing and coefficient
   arguments. For 4≤g<h≤18 and for h≥1000, g≥4 use sign-ranges.pdf.
2. The linear directory proves the first-order comparison with true tag
   weights for all coprime 2≤g<h≤1000. The detailed arithmetic review
   is equal/unequal-audit.txt. The full check includes 37,984,888,984
   combinations. See reports/unequal-linear.pdf.
3. For 19≤h≤59 use moments/scalar.txt, moment.txt and implementation.txt.
   The first bounds the gain over an arbitrary independent Bernoulli
   vector of a fixed mean. The second sums the resulting quadratic
   estimates over directions. The third gives the fixed-point error
   and width bounds. The signed prefixes cover unbounded column lengths.
   A separate numerical test compares the identity with direct conditioning
   in 320 examples. The proof uses the integer and fixed-point checks.
4. For 60≤h≤1000 use reports/quantitative-equalization.pdf. The two
   certificates and an independent audit are in convex. The overlap
   at 1000 checks consistency. Both nonlinear verifiers also passed
   with undefined-behavior sanitization and assertions enabled.
5. For n<h, analytic/below.txt proves the interleaving formulas used in
   Section 7. The companion program checks 100 two-column identities
   and 51,987 short-input comparisons by exact arithmetic.

Increasing gaps

Section 8 covers idle passes. The first-gap-two proof is in the cycle
note. The h3 directory treats first gap three by an analytic split and
31 grid jobs reproduced in full. For the other first gaps, reverse
contains a finite and a polynomial certificate for the linear term.
Only the combinations with a separate nonlinear argument give a sign
result. The --reverse mode in moments covers 213 more pairs as specified
in Section 8. Here q=0 or N means an affine loss, so the quadratic
coefficients are zero. The same arithmetic bounds apply since g≤58.
Larger reverse-order tests can fail the sufficient prefix condition.
For example at (h,g,b)=(19,23,4) our coarse bound did not certify the
sign. Such a failure says nothing about the sign of the original deficit.

Additional results and failed extensions

The cycle proof in reports/remainders.pdf handles several residue classes.
The last page gives an exact obstruction for (13,12,23). The full paired
law has positive deletion residues yet its roots fail to bracket the
restored parameter. See linear/failure.py. Two separate examples in
equal/phase_obstruction.txt rule out conditioning shortcuts.
The direct small-column comparison in linear/small.txt and the comparison
with equal columns in reports/unequal-cutoff.pdf are independent partial
routes. The latter yields a cutoff below 10^10 before using the stronger
proof. They are retained to make those methods available for review.
