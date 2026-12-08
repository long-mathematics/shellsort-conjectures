# Audit of The Optimal Average Cost of Three-Pass Shellsort

8 December 2026. This is an internal AI-assisted mathematical and bibliographic review. It gives no assurance of priority or independent peer review.

## Claims and proof dependencies

Theorem 1 optimizes over **decreasing triples** chosen before a uniform permutation. Theorem 2 bounds the absolute error for **both orders of all positive coprime gaps**, including vacuous passes. Its proof uses no sign inequality. Proposition 3 gives the coprime cost and Proposition 4 handles the common divisor. Section 7 replaces the earlier 400-cell calculation with three rational substitutions and one polynomial inequality. The paper is self-contained apart from standard mathematical results. The programs below check specific steps or illustrate the constant.

## Source checks

| Reference | What was checked |
|---|---|
| [Janson and Knuth](https://arxiv.org/pdf/cs/9608105v1) | The [Wiley record](https://doi.org/10.1002/%28SICI%291098-2418%28199701/03%2910%3A1/2%3C125%3A%3AAID-RSA6%3E3.0.CO%3B2-X) confirms volume 10, issues 1–2, pp. 125–142 (1997). Equations (0.2)–(0.3) give the coefficient and uniform error. Sections 1–2 supply the counter method. Theorem 2, (9.2), has an error of order hn. Use the Section 9 corollary, not the inconsistent power in the preprint abstract, for the two gap scales. Section 10 on p. 15 poses two distinct conjectures. |
| [Vitányi](https://arxiv.org/pdf/1501.06461v4) | Corollary 1, pp. 10–11, treats specified scales and discusses the conditional consequence of the conjectured upper bound. It gives no minimum over all triples. The [author's institutional record](https://ir.cwi.nl/pub/27188) confirms volume 52, issue 2, pp. 354–363 and the DOI. |
| [Sedgewick](https://sedgewick.io/wp-content/themes/sedgewick/papers/1996Shellsort.pdf) | Section 6 asks about the best mean with a fixed number of increments above two. Checked [proceedings volume 1136](https://link.springer.com/book/10.1007/3-540-61680-2) and [chapter details](https://collaborate.princeton.edu/en/publications/analysis-of-shellsort-and-related-algorithms/). |
| [Wei Pang](https://arxiv.org/pdf/2612.04763v1) | Theorem 1.1 allows at most a specified number of passes. Page 3 separates the small-pass benchmark from that theorem. The byline on this paper reads Wei Pang. The two-chain paper prints Pang Wei. |
| [Shell](https://api.crossref.org/works/10.1145/368370.368387) and [Yao](https://www.sciencedirect.com/science/article/pii/0196677480900036) | Historical attribution. Checked titles, journals, years and pages against the publication records. No unverified formula from Yao is required. Janson and Knuth give a separate account of the earlier results on pp. 1 and 14. |
| [Repository revision](https://github.com/long-mathematics/shellsort-conjectures/tree/2caf3e6526bfd47eed1f6480e866067ac9e15b63) | Both cited numerical scripts exist in that revision. The main theorem does not use numerical optimization. |

Fresh versioned copies of Janson–Knuth, Pang and the author's Sedgewick PDF matched the files used for the review. SHA-256 in that order, followed by Vitányi v4, is recorded below.

```text
8bd6d6b2d33c3d2ee10d0255ff6b1a2c42998acf79ecfacacc4950e15df42d53
39c9b146a8b46eeb8a5b88cb6568f1b506e9560b3da9a02d5337f877d1538ff2
a851568bfab936a0b5dbe5b924f70ddda5e75f23ecdddf39e990225fc7252093
fc9d0245d8bab9e784281a333cfe75ce89079eda1c56bc361d5feab2ed6affc8
```

## Mathematical checks

1. **Counter and error.** Coprimality ensures that all other second-pass columns occur exactly once. The offset for a smaller column label is one. Every inversion has two tags. The common shift computes the sum of the marginals only. The centered difference bound uses conditional independence across columns. When the first gap exceeds the length, the unit bias and variance bound suffice without a mixing estimate. Unit gaps give zero on both sides.
2. **First and second passes.** For two equal sorted samples the off-diagonal contribution counts both orientations. Inserting one new observation in either sample or both brackets each old rank between itself and its predecessor. The probability widths telescope in two directions. The error of order $n^{5/4}$ is relative to the exact finite two-sample quantity, before replacing it by its limit.
3. **Fourier limit.** A unit translation changes membership at two phase boundaries. The nonzero Fourier coefficients are paired, with any unpaired middle mode negligible. The limiting absolute first moments use uniform integrability. Zero limiting variance uses Cauchy–Schwarz. The sequential argument on the compact square allows tags and directions to vary with the length.
4. **Compactness.** The second and third passes together must remove the first-pass inversions. This forces the second gap to be at least a constant times the square root of the first. The phase variance lower bound comes from the exact symmetric difference of two arcs. If the variance scale stays bounded on a subsequence, both passes have bounded dependency sets and bounded reverse multiplicities, forcing quadratically many expected inversions. Thus the normalized scales stay away from zero and infinity. Rounding the first gap to 1 modulo the second realizes every positive limiting pair.
5. **Common divisors.** Sorting within each preserved class can only reduce total inversions. The lower bound after sorting these classes bounds the gcd. When the reduced second gap is one, the second pass alone violates the cost bound. For other reduced gaps the within-class costs are charged once and each unordered class pair is charged once.
6. **Cross-class limit.** The ordinary phase variance excludes finite-size corrections before averaging the linear ramps. The tagged contribution uses a fresh full column at fixed offset. Its replacement error is bounded after averaging over the tagged count at fixed key value. Uniform fourth moments give the Lyapunov condition whenever the limiting variance is positive. The exact slot offset for unequal classes was also tested directly.
7. **Strict separation.** The integral triangle inequality is used in the lower-bound direction. The normalized weight of modes after the first exceeds 0.32. The integral of the loss after substitution is twice one minus twice the natural logarithm of two. The exact polynomial value at 0.6 is 190323/156250000. The minimum of the derivative divided by the cube of the argument is 86667596/42281640625. Both are positive. This proves the strict separation without relying on the legacy grid.

## Reproduction

From the repository root, with Python 3.10 or later and assertions enabled, run

```sh
python3 papers/three-pass/check_short.py
python3 papers/three-pass/cross.py
python3 audit/combinatorics.py
OPENBLAS_NUM_THREADS=1 python3 checks/numerical.py
OPENBLAS_NUM_THREADS=1 python3 audit/quadrature.py
```

The first three scripts use only the standard library. The last two use NumPy and the first numerical program also uses SciPy. The rational comparisons all passed. The cross-class test checked 28 tables, 715,712 tagged threshold arrays and 2,569,344 cross-column counts through length 13. The combinatorial checks included 1,869,485 tagged arc identities. The 512-point Gauss–Legendre evaluation gave 0.608269920 at its candidate optimum. The transformed midpoint evaluation at 0.47244 gave 0.608269906. These figures lack certified error bounds. The proof gives an exact variational formula and makes no claim of uniqueness.
