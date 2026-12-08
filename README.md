# Shellsort conjectures

[Decreasing gaps, 8 pages](reports/decreasing-gaps.pdf) · [Third audit and certificates](audit/third/) · [Earlier sign bounds, 9 pages](reports/sign-ranges.pdf) · [Equal columns, 7 pages](reports/equal-columns.pdf) · [Earlier proof audit, 21 pages](reports/three-pass-audit.pdf) · [Original research report, 30 pages](reports/shellsort-conjectures.pdf) · [Fifteen research questions](QUESTIONS.md) · [Literature check](LITERATURE.md) · [Reproduce the results](REPRODUCE.txt)

These are AI-assisted research drafts. The audit is internal, and the proposed proofs need independent review. The papers linked in the [literature check](LITERATURE.md) establish the starting points. No priority claim is made.

## Three passes

For a uniform permutation, let $I_3$ count the inversions left after sorting first at gap $h$ and then at gap $g$. For coprime gaps define

$$
\psi(h,g)=\frac{1}{2}\sum_{d=1}^{g-1}\mathbb{E}\left\lvert \mathrm{Bin}(h-1,d/g)-\lfloor hd/g\rfloor\right\rvert.
$$

[Janson and Knuth, Section 10](https://arxiv.org/pdf/cs/9608105) ask two questions about the difference $D_n=n\psi(h,g)-\mathbb{E} I_3$.

* **Size of the error.** The [original argument](notes/three.tex) gives $|D_n|=O(g^3h^{3/2})$. A common random shift evaluates a sum of marginal expectations. Independent columns then give the variance bound. The [audit](audit/) found no substantive defect.
* **Sign of the error.** Our [new computer-assisted proof](reports/decreasing-gaps.pdf) gives $D_n\ge0$ for **every coprime pair $h>g>1$ and every input length**. It gives the strict inequality $D_n>0$ for $n\ge h$. At shorter lengths equality is possible, for example $(n,h,g)=(2,3,2)$. The original wording only asks for coprimality. **The full conjecture remains open here for increasing gaps.**

### How the decreasing-gap argument works

Write $n=mh+b$ with $0\le b<h$. A random site selects any particular long column with probability $(m+1)/n$ and any particular short column with probability $m/n$. The [linear certificate](reports/unequal-linear.pdf) retains these weights. For the nonlinear comparison the key is to quantify how much the variation in the individual hit probabilities saves in expected absolute loss. Summing over directions then pays for the error caused by shifting the mean.

| Range for $n\ge h>g>1$ | Proof |
|---|---|
| $g=2$ or $g=3$ | [Pairing](notes/three.tex) and [the three-residue certificate](notes/g3.tex) |
| $g\ge4$ and $h\le18$ | [Theorem B](reports/sign-ranges.pdf) and [the grid calculation](audit/ranges/) |
| $g\ge4$ and $19\le h\le59$ | [Fixed-mean extremizers and Fourier prefix sums](reports/decreasing-gaps.pdf), with [integer and fixed-point verifiers](audit/third/moments/) |
| $g\ge4$ and $60\le h\le1000$ | [Quantitative equalization](reports/quantitative-equalization.pdf) and [the two certificates](audit/third/convex/) |
| $g\ge4$ and $h\ge1000$ | [Theorem A](reports/sign-ranges.pdf), also valid for $g>h$ |

For $n<h$ a [two-chain calculation](audit/third/analytic/below.txt) reduces the question to the result at $n=h$. No enumeration up to a cutoff on $n$ is needed. For every fixed coprime $h>g>1$ the earlier [Theorem C](reports/sign-ranges.pdf) and [limit formula](notes/fixed.tex) also give $\lim_{n\to\infty}D_n>0$.

The [cycle argument](reports/remainders.pdf) gives another proof for several remainder classes and an exact obstruction at $(h,g,n)=(13,12,23)$. The restored parameter can lie outside the entire root interval of the marked polynomial. The sign inequality holds in that example. The [third audit](audit/third/README.txt) distinguishes the checks of existing results from the new proofs.

### What remains when $g>h$

The [last page of the new report](reports/decreasing-gaps.pdf) covers $n\le g$, the [two-column case](reports/remainders.pdf) $h=2$ and [three-column case](audit/third/h3/three.txt) $h=3$, and 213 further coprime pairs with $19\le h<g\le58$ and $2g\le3h-12$. A unit gap gives equality. Any counterexample must have $n>g>h$ with $4\le h\le999$ outside these additional cases. The [reverse-order linear estimates](audit/third/reverse/reverse.txt) cover more pairs than the full inequality.

The [leading cost](notes/full.tex) and [separation argument](notes/separation.tex) concern optimization over all decreasing triples. The approximate constant 0.60827 is numerical. The [400-cell certificate](checks/certify.py) addresses coprimality. Older reports record the state of the research when written.

## Further results and open problems

* [Two interleaved sorted chains](notes/nonattainment.tex) gives a proposed proof that every finite odd block can be improved. The [second audit](audit/second/two/audit.txt) checked both perturbation cases and [reproduced the witness](audit/second/two/independent_two.log) by direct insertion passes. The exact infimum remains unknown here.
* [One infinite sequence](notes/infinite.tex) gives optimal mean order at a density-one set of lengths under Yu’s spectral theorem. [Deterministic selection](directions/construction.txt) covers several explicitly supplied input laws.
* [Average comparisons](directions/mean.txt), [worst cases and Tokuda gaps](directions/worst.txt), and [practical gap choices](directions/practical.txt) record additional attempts. See the [second audit](audit/second/) for checks and limitations. The [Hibbard note](directions/hibbard.txt) gives a partial mean bound using Pang’s lemmas.
* The [paired experiment](experiment/) compares 644 and 701 with the larger gaps held fixed, using continuations from [Dokken’s tables](https://hexagonmath.org/2612.00739v1). All trial data come from our own runs.

For the remaining questions, including the sharp unrestricted worst case and polynomial-time selection for uniform inputs, see the [problem list](QUESTIONS.md).
