# Guide to the Shellsort reports

Start with [The sign inequality for decreasing gaps](decreasing-gaps.pdf). The nine-page draft states the proposed result on page 1, treats short inputs on page 7, and separates the open increasing-gap case from the fixed-gap limit on pages 8–9. [Source](../notes/sign.tex) · [Reproduction instructions](../REPRODUCE.txt) · [Decreasing-gap audit](../audit/decreasing/README.txt) · [Earlier review](../audit/third/README.txt)

The claims are AI-assisted research drafts awaiting independent review. Older reports retain the status of the problems when they were written. The [current research questions](../QUESTIONS.md) and [literature notes](../LITERATURE.md) distinguish our proposals from the cited results.

## Reading the sign proof

| Part of the argument | Report and evidence |
|---|---|
| Why the chance of tagging a column depends on its length | [The linear term for unequal columns](unequal-linear.pdf) · [Source](../notes/unequal.tex) · [Integer calculation](../audit/third/linear/unequal.cpp) |
| How to control the nonlinear term for first gaps 19–59 | [Main proof, Sections 3–6](decreasing-gaps.pdf) · [Scalar constants](../audit/third/moments/scalar.txt) · [Fourier calculation and rounding bounds](../audit/third/moments/implementation.txt) |
| How the comparison changes for first gaps 60–1000 | [Quantitative equalization](quantitative-equalization.pdf) · [Source](../notes/convex.tex) · [Audit](../audit/third/convex/audit.txt) |
| Where the small and large ranges enter | [Theorems A and B](sign-ranges.pdf) · [Source](../notes/ranges.tex) · [Grid calculation](../audit/ranges/) · [Second gap two](../notes/three.tex) · [Second gap three](../notes/g3.tex) |
| What changes when the larger gap comes second | [First gap two](remainders.pdf) · [First gap three](../audit/third/h3/three.txt) · [Linear estimates](../audit/third/reverse/reverse.txt) · [All 522 survey outcomes](../audit/third/moments/survey.tsv) |
| Why a positive Fourier margin yields a positive limiting deficit | [Main proof, Section 9](decreasing-gaps.pdf) · [Finite equation](../notes/fixed.tex) · [Theorem C](sign-ranges.pdf) |

In the survey, each row covers one coprime pair. The fourth column gives the largest upper bound in units of 2⁻³⁸. A negative entry proves the required comparison for every remainder. The fifth column identifies a remainder attaining that maximum. An inconclusive entry leaves the sign undecided. The [table checker](../audit/third/moments/check_survey.py) verifies coverage and labels. The [full runner](../audit/verify-sign.sh) recomputes the bounds.

## Other arguments and earlier results

| Report | What it contributes |
|---|---|
| [Cycle decompositions](remainders.pdf) · [Source](../notes/remainders.tex) | Alternative proofs for several remainder classes and an exact example showing where a proposed bracketing argument fails. |
| [Equal columns](equal-columns.pdf) · [Source](../notes/equal.tex) | The interlacing and compression proof for equal column lengths. |
| [A smaller finite cutoff](unequal-cutoff.pdf) · [Source](../notes/cutoff.tex) | An intermediate reduction to input lengths below ten billion. The current decreasing-gap proof avoids enumerating those lengths. |
| [Earlier proof audit and extensions](three-pass-audit.pdf) · [Build](../build-supplement.sh) | The fixed-gap equation, small-gap arguments, an infinite sequence and the two-chain problem. |
| [Original research report](shellsort-conjectures.pdf) · [Build](../build.sh) | The literature review, three-pass error and cost bounds, optimization, worst-case questions and experiments. |
