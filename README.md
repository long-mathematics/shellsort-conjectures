# Shellsort conjectures

[Main proof, 9 pages](reports/decreasing-gaps.pdf) · [Report guide](reports/README.md) · [Fifteen research questions](QUESTIONS.md) · [Literature](LITERATURE.md) · [Reproduction instructions](REPRODUCE.txt)

Our proposed proof of the second Janson–Knuth conjecture covers **every decreasing coprime gap pair**, including unequal column lengths. For increasing gaps the general question remains open. The [complete increasing-gap table](audit/third/moments/survey.tsv) records 305 certified pairs and 217 inconclusive outcomes in the range tested.

The [latest internal audit](audit/decreasing/README.txt) covers the decreasing-gap proof. These AI-assisted drafts still need independent review. We make no priority claim.

## Three passes

For a uniform permutation of $n$ distinct keys, let $I_3$ count the inversions left after sorting first at gap $h$ and then at gap $g$. For coprime gaps define

$$
\psi(h,g)=\frac{1}{2}\sum_{d=1}^{g-1}\mathbb{E}\left\lvert \mathrm{Bin}(h-1,d/g)-\lfloor hd/g\rfloor\right\rvert.
$$

[Janson and Knuth, Section 10](https://arxiv.org/pdf/cs/9608105) ask two questions about the difference $D_n=n\psi(h,g)-\mathbb{E} I_3$.

* **Size of the error.** For $n>h>g>1$ the [original argument](notes/three.tex) gives $|D_n|=O(g^3h^{3/2})$. A common random shift evaluates a sum of marginal expectations. Independent columns then give the variance bound. The [audit](audit/) found no substantive defect.
* **Sign of the error.** For $h>g>1$ the [computer-assisted argument](reports/decreasing-gaps.pdf) gives $D_n\ge0$ for every $n\ge1$, with equality exactly at $(n,h,g)=(2,3,2)$.

### How the decreasing-gap argument works

Write $n=mh+b$ with $0\le b<h$. A uniformly chosen site belongs to each particular long column with probability $(m+1)/n$ and each particular short column with probability $m/n$. The [linear certificate](reports/unequal-linear.pdf) retains these weights. Equalizing the individual hit probabilities can only increase the expected absolute loss. We bound that increase from below and sum over directions to control the error caused by shifting the mean.

| Range for $n\ge h>g>1$ | Proof |
|---|---|
| $g=2$ or $g=3$ | [Pairing](notes/three.tex) and [the three-residue certificate](notes/g3.tex) |
| $g\ge4$ and $h\le18$ | [Theorem B](reports/sign-ranges.pdf) and [the grid calculation](audit/ranges/) |
| $g\ge4$ and $19\le h\le59$ | [Fixed-mean extremizers and Fourier prefix sums](reports/decreasing-gaps.pdf), with [integer and fixed-point verifiers](audit/third/moments/) |
| $g\ge4$ and $60\le h\le1000$ | [Quantitative equalization](reports/quantitative-equalization.pdf) and [the two certificates](audit/third/convex/) |
| $g\ge4$ and $h\ge1000$ | [Theorem A](reports/sign-ranges.pdf), also valid for $g>h$ |

For $n<h$ a [two-chain calculation](audit/third/analytic/below.txt) reduces the question to the result at $n=h$. No enumeration up to a cutoff on $n$ is needed.

The [cycle argument](reports/remainders.pdf) gives another proof for several remainder classes and an exact obstruction at $(h,g,n)=(13,12,23)$. The restored parameter can lie outside the entire root interval of the marked polynomial. The sign inequality holds in that example. The [third audit](audit/third/README.txt) distinguishes the checks of existing results from the new proofs.

### What remains when $g>h$

[Janson and Knuth](https://arxiv.org/pdf/cs/9608105) specify coprimality without imposing the gap order. A unit gap gives equality. [Section 8](reports/decreasing-gaps.pdf) covers all $n\le g$ and, for every length, the cases [first gap two](reports/remainders.pdf), [first gap three](audit/third/h3/three.txt) and $h\ge1000$.

The [Fourier calculation](audit/third/moments/implementation.txt) tests all 522 coprime pairs with $19\le h<g\le59$. It proves strict positivity at every length for 305 pairs, including all 213 in the original calculation. For the other 217, the upper bound does not determine the sign. **Any counterexample would require $n>g>h$ with $4\le h\le999$, outside the 305 certified pairs.** The [linear estimates](audit/third/reverse/reverse.txt) cover a wider range.

### Fixed gaps and optimal cost

For fixed coprime gaps $h,g>1$, the [finite equation](notes/fixed.tex) gives a rational limit for $D_n$. [Section 9](reports/decreasing-gaps.pdf) proves strict positivity of this limit for every decreasing pair and every increasing pair for which we prove the sign at all lengths. In particular, the 305 increasing pairs satisfy $D_n\ge g\epsilon/4$ for $n\ge h$, where $\epsilon=8165417549\cdot2^{-38}$.

The [leading cost](notes/full.tex) and [separation argument](notes/separation.tex) concern optimization over all decreasing triples. The approximate constant 0.60827 is numerical. The [400-cell certificate](checks/certify.py) addresses coprimality. Older reports record the state of the research when written.

## Further results and open problems

* [Two interleaved sorted chains](notes/nonattainment.tex) gives a proposed proof that every finite odd block can be improved. The [second audit](audit/second/two/audit.txt) checked both perturbation cases and [reproduced the witness](audit/second/two/independent_two.log) by direct insertion passes. The exact infimum remains unknown here.
* [One infinite sequence](notes/infinite.tex) gives optimal mean order at a density-one set of lengths under Yu’s spectral theorem. [Deterministic selection](directions/construction.txt) covers several explicitly supplied input laws.
* [Average comparisons](directions/mean.txt), [worst cases and Tokuda gaps](directions/worst.txt), and [practical gap choices](directions/practical.txt) record additional attempts. See the [second audit](audit/second/) for checks and limitations. The [Hibbard note](directions/hibbard.txt) gives a partial mean bound using Pang’s lemmas.
* The [paired experiment](experiment/) compares 644 and 701 with the larger gaps held fixed, using continuations from [Dokken’s tables](https://hexagonmath.org/2612.00739v1). All trial data come from our own runs.

For the remaining questions, including the sharp unrestricted worst case and polynomial-time selection for uniform inputs, see the [problem list](QUESTIONS.md).

## Reproduce the sign calculations

Run the [verification script](audit/verify-sign.sh) from the repository root with Python 3.10 or later, NumPy, SciPy, Bash and a C++17 compiler supporting OpenMP and 128-bit integers.

```bash
bash audit/verify-sign.sh
```

Use `decreasing` or `increasing` as the argument to run one branch. The script uses temporary files and leaves the reference transcripts in place. The [additional audit](audit/decreasing/README.txt) includes alternative implementations and a [separate runner](audit/decreasing/run.sh). The [reproduction guide](REPRODUCE.txt) separates these calculations from the diagnostic examples and gives the PDF build commands.
