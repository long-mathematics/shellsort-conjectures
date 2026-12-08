# Shellsort conjectures

[Sign bounds and finite reduction, 9 pages](reports/sign-ranges.pdf) · [Equal columns, 7 pages](reports/equal-columns.pdf) · [Earlier proof audit, 21 pages](reports/three-pass-audit.pdf) · [Original research report, 30 pages](reports/shellsort-conjectures.pdf) · [Fifteen research questions](QUESTIONS.md) · [Literature check](LITERATURE.md) · [Reproduce the results](REPRODUCE.txt)

These are AI-assisted research drafts. The audit is internal, and the proposed proofs need independent review. The papers linked in the [literature check](LITERATURE.md) establish the starting points. No priority claim is made.

## Three passes

For a uniform permutation, let $I_3$ count the inversions left after sorting first at gap $h$ and then at gap $g$. For coprime gaps define

$$
\psi(h,g)=\frac{1}{2}\sum_{d=1}^{g-1}\mathbb{E}\left\lvert \mathrm{Bin}(h-1,d/g)-\lfloor hd/g\rfloor\right\rvert.
$$

[Janson and Knuth, Section 10](https://arxiv.org/pdf/cs/9608105) ask two questions about the difference $D_n=n\psi(h,g)-\mathbb{E} I_3$.

* **Size of the error.** The [original argument](notes/three.tex) gives $|D_n|=O(g^3h^{3/2})$. A common random shift evaluates a sum of marginal expectations. Independent columns then give the variance bound. The [audit](audit/) found no substantive defect.
* **Sign of the error.** The general inequality $D_n\ge0$ remains unresolved here. The latest drafts give a **finite reduction for decreasing gaps**. Any counterexample in that model must have $19\le h\le999$, $4\le g<h$, a nonzero remainder $n\bmod h$ and $n<4.5\cdot10^{22}$. This range is too large for direct enumeration. The argument does not bound all cases with $g>h$.

**The fixed-gap limit.** For every fixed coprime $h>g>1$ we obtain $\lim_{n\to\infty}D_n>0$. See [Theorem C and the explicit cutoff](reports/sign-ranges.pdf) and the [rational limit formula](notes/fixed.tex). The proof combines a uniform analytic estimate with a [spectral argument for equal column lengths](reports/equal-columns.pdf) and [integer certificates](audit/second/sign/). The earlier reports are snapshots. The table below gives the current coverage.

| Sufficient condition | Method |
|---|---|
| $h\ge1000$ and $g\ge4$, even when $g>h$ | [Uniform estimate, Theorem A](reports/sign-ranges.pdf) |
| $h\le18$ | [All-length certificate, Theorem B](reports/sign-ranges.pdf) and the small-gap results below |
| $h$ divides $n$ | [Equal columns](reports/equal-columns.pdf), Theorem A and the small-gap results |
| $n\ge h(1+45h^2g^4)$ | [Finite reduction, Sections 8–10](reports/sign-ranges.pdf) |
| $h\equiv1\pmod{g}$ and $n\bmod h$ equals 0 or 1 modulo $g$ | [Complete cycles](notes/cycles.tex), including all of the original admissible experimental family |
| $h\equiv-1\pmod{g}$ and $h$ divides $n$ | [Uniform deletion](notes/cycles.tex) |
| $g=2$ or $g=3$ | [Pairing](notes/three.tex) and [an integer certificate](notes/g3.tex) |

Except where indicated, the table assumes $n>h>g>1$. Exact enumeration also covered all 852 such coprime triples through $n=22$. The [leading cost](notes/full.tex) and [separation argument](notes/separation.tex) concern optimization over all decreasing triples. The approximate constant 0.60827 is numerical. The [400-cell certificate](checks/certify.py) addresses coprimality.

## Further results and open problems

* [Two interleaved sorted chains](notes/nonattainment.tex) gives a proposed proof that every finite odd block can be improved. The [second audit](audit/second/two/audit.txt) checked both perturbation cases and [reproduced the witness](audit/second/two/independent_two.log) by direct insertion passes. The exact infimum remains unknown here.
* [One infinite sequence](notes/infinite.tex) gives optimal mean order at a density-one set of lengths under Yu’s spectral theorem. [Deterministic selection](directions/construction.txt) covers several explicitly supplied input laws.
* [Average comparisons](directions/mean.txt), [worst cases and Tokuda gaps](directions/worst.txt), and [practical gap choices](directions/practical.txt) record additional attempts. See the [second audit](audit/second/) for checks and limitations. The [Hibbard note](directions/hibbard.txt) gives a partial mean bound using Pang’s lemmas.
* The [paired experiment](experiment/) compares 644 and 701 with the larger gaps held fixed, using continuations from [Dokken’s tables](https://hexagonmath.org/2612.00739v1). All trial data come from our own runs.

For the remaining questions, including the sharp unrestricted worst case and polynomial-time selection for uniform inputs, see the [problem list](QUESTIONS.md).
