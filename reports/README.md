# Guide to the Shellsort reports

The proposed sign proof has two parts. [Decreasing gaps](decreasing-gaps.pdf) gives the conditional comparison, the decreasing order and the equality case. [Increasing gaps](increasing-gaps.pdf) covers the reverse order. Each paper begins with a map of the cases and ends with the fixed-gap limit.

[Decreasing source](../notes/sign.tex) · [Increasing source](../notes/increasing.tex) · [Reproduction](../REPRODUCE.txt) · [Decreasing audit](../audit/decreasing/README.txt) · [Increasing certificates](../audit/increasing/README.txt)

The claims are AI-assisted research drafts awaiting independent review. Older reports retain the status of the problems when they were written. The [current research questions](../QUESTIONS.md) and [literature notes](../LITERATURE.md) distinguish our proposals from the cited results.

## Reading the sign proof

| Part of the argument | Report and evidence |
|---|---|
| Why the chance of tagging a column depends on its length | [The linear term for unequal columns](unequal-linear.pdf) · [Source](../notes/unequal.tex) · [Integer calculation](../audit/third/linear/unequal.cpp) |
| How to control the nonlinear term for first gaps 19–59 | [Main proof, Sections 3–6](decreasing-gaps.pdf) · [Scalar constants](../audit/third/moments/scalar.txt) · [Fourier calculation and rounding bounds](../audit/third/moments/implementation.txt) |
| How the comparison changes for first gaps 60–1000 | [Quantitative equalization](quantitative-equalization.pdf) · [Source](../notes/convex.tex) · [Audit](../audit/third/convex/audit.txt) |
| Where the small and large ranges enter | [Theorems A and B](sign-ranges.pdf) · [Source](../notes/ranges.tex) · [Grid calculation](../audit/ranges/) · [Second gap two](../notes/three.tex) · [Second gap three](../notes/g3.tex) |
| Which increasing pairs use signed Fourier sums | [Increasing gaps, Sections 3–4](increasing-gaps.pdf) · [Full spectrum](../audit/increasing/orbits/proof.txt) · [Truncated spectrum](../audit/increasing/window/proof.txt) |
| How to treat unbounded second gaps | [Circle comparison](../audit/increasing/circle/circle.txt) · [Dispersion](../audit/increasing/dispersion/dispersion.txt) |
| Where the earlier estimates enter | [First gap two](remainders.pdf) · [First gap three](../audit/third/h3/three.txt) · [Linear estimates](../audit/third/reverse/reverse.txt) |
| Why a positive Fourier margin yields a positive limiting deficit | [Main proof, Section 9](decreasing-gaps.pdf) · [Finite equation](../notes/fixed.tex) · [Theorem C](sign-ranges.pdf) |

The [earlier survey](../audit/third/moments/survey.tsv) remains available for comparison. Its 217 inconclusive rows all pass the [new calculation](../audit/increasing/orbits/all.tsv). The old table uses units of $2^{-38}$ and the new one uses $2^{-39}$. The [full runner](../audit/verify-sign.sh) reproduces both.

## Other arguments and earlier results

| Report | What it contributes |
|---|---|
| [Cycle decompositions](remainders.pdf) · [Source](../notes/remainders.tex) | Alternative proofs for several remainder classes and an exact example showing where a proposed bracketing argument fails. |
| [Equal columns](equal-columns.pdf) · [Source](../notes/equal.tex) | The interlacing and compression proof for equal column lengths. |
| [A smaller finite cutoff](unequal-cutoff.pdf) · [Source](../notes/cutoff.tex) | An intermediate reduction to input lengths below ten billion. The current decreasing-gap proof avoids enumerating those lengths. |
| [Earlier proof audit and extensions](three-pass-audit.pdf) · [Build](../build-supplement.sh) | The fixed-gap equation, small-gap arguments, an infinite sequence and the two-chain problem. |
| [Original research report](shellsort-conjectures.pdf) · [Build](../build.sh) | The literature review, three-pass error and cost bounds, optimization, worst-case questions and experiments. |
