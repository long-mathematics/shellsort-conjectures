# Shellsort conjectures

[Three-pass proof audit and extensions, 21 pages](reports/three-pass-audit.pdf) · [Original research report, 30 pages](reports/shellsort-conjectures.pdf) · [Fourteen research questions](QUESTIONS.md) · [Literature check](LITERATURE.md) · [Reproduce the results](REPRODUCE.txt)

These are AI-assisted research drafts. The audit is internal, and the proposed proofs need independent review. The papers linked in the [literature check](LITERATURE.md) establish the starting points. No priority claim is made.

## Three passes

For a uniform permutation, let $I_3$ count the inversions left after sorting first at gap $h$ and then at gap $g$. For coprime gaps define

$$
\psi(h,g)=\frac{1}{2}\sum_{d=1}^{g-1}\mathbb{E}\left\lvert \mathrm{Bin}(h-1,d/g)-\lfloor hd/g\rfloor\right\rvert.
$$

[Janson and Knuth, Section 10](https://arxiv.org/pdf/cs/9608105) ask two questions about the difference $D_n=n\psi(h,g)-\mathbb{E} I_3$.

* **Size of the error.** The [original argument](notes/three.tex) gives $|D_n|=O(g^3h^{3/2})$. A common random shift evaluates a sum of marginal expectations. Independent columns then give the variance bound. The [audit](audit/) found no substantive defect.
* **Sign of the error.** The general inequality $D_n\ge0$ remains unresolved here. The [supplement](reports/three-pass-audit.pdf) proves it in the cases below, subject to independent review.

| Sufficient condition | Method |
|---|---|
| $h\ge100000$, any positive coprime gaps with $g\ge2$ | [Binomial derivative and endpoint estimates](notes/threshold.tex) |
| $h\equiv1\pmod{g}$ and $n\bmod h$ equals 0 or 1 modulo $g$ | [Complete cycles](notes/cycles.tex), including all of the original admissible experimental family |
| $h\equiv-1\pmod{g}$ and $h$ divides $n$ | [Uniform deletion](notes/cycles.tex) |
| $g=2$ or $g=3$ | [Pairing](notes/three.tex) and [an integer certificate](notes/g3.tex) |
| $(h,g)=(5,4)$ or $(7,4)$ | [A second coefficient certificate](notes/g4.tex) |
| Every coprime pair with $h\le11$ for sufficiently large $n$ | [A finite equation with an explicit error](notes/fixed.tex) |

Except where indicated, the table assumes $n>h>g>1$. Exact enumeration also covered all 852 such coprime triples through $n=22$. The [leading cost](notes/full.tex) and [separation argument](notes/separation.tex) concern optimization over all decreasing triples. The approximate constant 0.60827 is numerical. The [400-cell certificate](checks/certify.py) addresses coprimality.

## Further results and open problems

* [Two interleaved sorted chains](notes/nonattainment.tex) gives a proposed proof that every finite odd block can be improved. The exact infimum remains unknown here.
* [One infinite sequence](notes/infinite.tex) gives optimal mean order at a density-one set of lengths under Yu’s spectral theorem. [Deterministic selection](directions/construction.txt) covers several explicitly supplied input laws.
* [Average comparisons](directions/mean.txt), [worst cases and Tokuda gaps](directions/worst.txt), and [practical gap choices](directions/practical.txt) record additional attempts. These working notes have had less review than the three-pass audit.
* The [paired experiment](experiment/) compares 644 and 701 with the larger gaps held fixed, using continuations from [Dokken’s tables](https://hexagonmath.org/2612.00739v1). All trial data come from our own runs.

For the remaining questions, including the sharp unrestricted worst case and polynomial-time selection for uniform inputs, see the [problem list](QUESTIONS.md).
