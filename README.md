# Shellsort conjectures

[Standalone preprints, source archives and audits](papers/README.md) · [Two sorted chains](papers/two-chains/two-chains.pdf) · [Exceptional gaps](papers/exceptional-gaps/exceptional-gaps.pdf) · [Optimal three-pass mean](papers/three-pass/three-pass.pdf) · [Fixed-budget worst case](papers/fixed-budget/fixed-budget.pdf)

[Decreasing gaps](reports/decreasing-gaps.pdf) · [Increasing gaps](reports/increasing-gaps.pdf) · [Report guide](reports/README.md) · [Fifteen research questions](QUESTIONS.md) · [Literature](LITERATURE.md) · [Reproduction instructions](REPRODUCE.txt)

Our proposed computer-assisted proof of the second Janson–Knuth conjecture covers **both orders of every coprime gap pair**, including unequal column lengths. It also gives the equality cases and a positive limiting deficit for fixed nonunit gaps.

These AI-assisted research drafts need external review. See the [decreasing-gap audit](audit/decreasing/README.txt) and [increasing-gap proof and verification guide](audit/increasing/README.txt) for the scope of the internal checks. We make no priority claim.

## Hexagon submissions

Last checked 08 December 2026 at 07:39 UTC. The identifiers below refer to the submitted versions. Hexagon reserves each identifier on receipt. [Moderation](https://hexagonmath.org/about) precedes public release and is separate from peer review.

| Paper and source | Hexagon ID | Received (UTC) | Status |
|---|---|---|---|
| [Nonattainment of the Optimal Two-Chain Shellsort Coefficient](https://github.com/long-mathematics/shellsort-conjectures/blob/1a9ee6152752749946a55efdf44721c640708c69/papers/two-chains/two-chains.pdf) · [TeX](https://github.com/long-mathematics/shellsort-conjectures/blob/1a9ee6152752749946a55efdf44721c640708c69/papers/two-chains/main.tex) | [2612.00779v1](https://hexagonmath.org/2612.00779v1) | 2026-12-08 06:52:01 | Published |
| [Sharp Coefficients for Shellsort with Exceptional Gaps](https://github.com/long-mathematics/shellsort-conjectures/blob/1a9ee6152752749946a55efdf44721c640708c69/papers/exceptional-gaps/exceptional-gaps.pdf) · [TeX](https://github.com/long-mathematics/shellsort-conjectures/blob/1a9ee6152752749946a55efdf44721c640708c69/papers/exceptional-gaps/main.tex) | [2612.00780v1](https://hexagonmath.org/2612.00780v1) | 2026-12-08 06:52:33 | Published |
| [The Optimal Average Cost of Three-Pass Shellsort](https://github.com/long-mathematics/shellsort-conjectures/blob/1a9ee6152752749946a55efdf44721c640708c69/papers/three-pass/three-pass.pdf) · [TeX](https://github.com/long-mathematics/shellsort-conjectures/blob/1a9ee6152752749946a55efdf44721c640708c69/papers/three-pass/main.tex) | [2612.00781v1](https://hexagonmath.org/2612.00781v1) | 2026-12-08 06:52:51 | Published |
| [Worst-Case Shellsort with a Fixed Pass Budget](https://github.com/long-mathematics/shellsort-conjectures/blob/3a1e03e472cf97bdd7e3b3025d75a97213df526a/papers/fixed-budget/fixed-budget.pdf) · [TeX](https://github.com/long-mathematics/shellsort-conjectures/blob/3a1e03e472cf97bdd7e3b3025d75a97213df526a/papers/fixed-budget/main.tex) | `2612.00783v1` | 2026-12-08 07:02:49 | Under review |

The deposits use **CC BY 4.0** and **cs.DS**. Christopher D. Long is the sole contributor. The declarations identify OpenAI Codex, primarily AI-generated text, and no claimed human verification. The uploaded sources matched the committed files, and the private compile previews matched the local PDFs in extracted text and rendered pages at 104 dpi.

## Three passes

For a uniform permutation of $n$ distinct keys, let $I_3$ count the inversions left after sorting first at gap $h$ and then at gap $g$. For coprime gaps define

$$
\psi(h,g)=\frac{1}{2}\sum_{d=1}^{g-1}\mathbb{E}\left\lvert \mathrm{Bin}(h-1,d/g)-\lfloor hd/g\rfloor\right\rvert.
$$

[Janson and Knuth, Section 10](https://arxiv.org/pdf/cs/9608105) ask two questions about the difference $D_n=n\psi(h,g)-\mathbb{E} I_3$.

* **Size of the error.** For every positive coprime pair in either order, [Theorem 2 of the standalone paper](papers/three-pass/three-pass.pdf) gives $|D_n|=O(g^3h^{3/2})$. A common random shift evaluates a sum of marginal expectations. Independent columns then give the variance bound. The [audit](audit/) found no substantive defect.
* **Sign of the error.** For coprime $h,g>1$ the [decreasing](reports/decreasing-gaps.pdf) and [increasing](reports/increasing-gaps.pdf) arguments give $D_n\ge0$ for every $n\ge1$, with equality exactly at $(n,h,g)=(2,3,2)$. A unit gap always gives equality.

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

### How the increasing-gap argument works

The [companion paper](reports/increasing-gaps.pdf) treats the order $g>h$. Section 8 of the [decreasing-gap paper](reports/decreasing-gaps.pdf) supplies the case $n\le g$. Earlier arguments cover [first gap two](reports/remainders.pdf), [first gap three](audit/third/h3/three.txt) and [first gaps at least 1000](reports/sign-ranges.pdf).

| Remaining range for $n>g>h$ | Proof |
|---|---|
| $4\le h\le48$, $g\le100$ | [Group frequencies before taking absolute values](audit/increasing/orbits/proof.txt). The [new table](audit/increasing/orbits/all.tsv) also covers first gaps up to 59, including all 217 inconclusive pairs from the [old survey](audit/third/moments/survey.tsv). |
| $4\le h\le48$, $101\le g\le500$ | [Initial interval and Fourier tail](audit/increasing/window/proof.txt). All [10,911 pairs](audit/increasing/window/all.tsv) pass with the omitted terms charged to the first frequency. |
| $4\le h\le48$, $g\ge501$ | [Circle comparison](audit/increasing/circle/circle.txt). A counting identity gives an estimate uniform in the second gap and column length. |
| $49\le h\le999$, $g>h$ | [Dispersion estimate](audit/increasing/dispersion/dispersion.txt). A separate [arithmetic check](audit/increasing/dispersion/audit.txt) recomputes the bounds. |

### Fixed gaps and optimal cost

For fixed coprime gaps $h,g>1$, the [finite equation](notes/fixed.tex) gives a rational limit for $D_n$ with error $O_{h,g}(1/n)$. [Section 9 for decreasing gaps](reports/decreasing-gaps.pdf) and [Section 8 for increasing gaps](reports/increasing-gaps.pdf) give strict positivity in both orders.

The [leading cost](notes/full.tex) and [separation argument](notes/separation.tex) concern optimization over all decreasing triples. The approximate constant 0.60827 is numerical. Section 7 of the [standalone paper](papers/three-pass/three-pass.pdf) proves eventual coprimality with three elementary bounds and a polynomial inequality. The [400-cell certificate](checks/certify.py) is an alternative check. Older reports record the state of the research when written.

## Further results and open problems

The [fixed-pass worst-case audit](audit/fixed-budget/README.md) checks the lower bound, the exponent recurrence and two matching constructions. It also gives an explicit polynomial choice for every fixed budget. The unrestricted worst-case order remains open.

* [Exceptional gaps](papers/exceptional-gaps/exceptional-gaps.pdf) gives a matching lower bound for Yu’s coefficient for every fixed exception list.
* [Two interleaved sorted chains](papers/two-chains/two-chains.pdf) gives a proposed proof that every finite odd block can be improved. The [second audit](audit/second/two/audit.txt) checked both perturbation cases and [reproduced the witness](audit/second/two/independent_two.log) by direct insertion passes. The exact infimum remains unknown here.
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
