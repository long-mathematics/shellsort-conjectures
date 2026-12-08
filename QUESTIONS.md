# Fifteen questions about ordinary Shellsort

This is the research agenda as of 8 December 2026 in New York. The first six are ranked by potential impact. We fix strictly decreasing gaps below the input length before seeing a uniform random permutation, finish with 1, and charge every key comparison in straight insertion. Exceptions to the input model and worst-case questions are identified below. A **draft result** is a claim in this repository awaiting external review. See the [dated sources and their scope](LITERATURE.md).

## Major questions

### 1. Can any gap table improve on Pratt’s worst-case order?

**Open.** Does some family of tables have worst-case cost $o(n\log^2 n)$? Close the gap between $\Omega(n(\log n/\log\log n)^2)$ and $O(n\log^2 n)$. [Poonen, Section 11](https://math.mit.edu/~poonen/papers/shell.pdf) favors the upper order. Our [local obstruction](directions/worst.txt) forces a specific limiting density of log gaps if the smallest constant from that argument is attained. We also construct profiles satisfying that obstruction. A stronger lower bound needs more information about the actual exchanges.

### 2. Can a single infinite list give optimal mean order at every length?

**Partial.** [Du and Wan](https://arxiv.org/abs/2611.27671v1) allow the table to depend on the length. Assuming [Yu’s Theorem 4.1](https://arxiv.org/pdf/2612.04444v1), fix any prescribed set with at most polylogarithmically many lengths per dyadic band. Our [infinite sequence draft](notes/infinite.tex) gives a sequence, which may depend on that set, with mean $O(n\log n)$ on a density-one set of lengths containing every prescribed length. Its exceptional fraction decays faster than any inverse power of the logarithm. Even one missed length per band would defeat the all-length claim.

### 3. Is deterministic polynomial-time selection possible?

**Open for the uniform law.** [Pang](https://arxiv.org/abs/2612.04763v1) gives deterministic preprocessing in $\exp(n^{2/3+o(1)})$ time. Our [construction note](directions/construction.txt) handles a polylogarithmic number of explicitly represented input laws simultaneously and reduces the single-law problem to coarse estimates of prefix squared displacement. Listing all permutations loses polynomial time.

### 4. What is the optimal mean for each pass budget?

**Partial.** Four passes are the next test for our three-pass methods. Let $r=\min(p,\lceil\log n\rceil)\ge2$. The [route entropy argument](directions/mean.txt) gives a proposed lower bound $\Omega(nr\cdot n^{1/(r-1/2)})$. For four passes this is $\Omega(n^{9/7})$. A three-pass table remains eligible for a budget of four, giving $O(n^{3/2})$ from the [three-pass draft](notes/three.tex). The [recent pass tradeoff](https://arxiv.org/abs/2612.04763v1) is important for larger budgets. For four passes the remaining counters share an intermediate state, so an independence assumption at that step would need proof.

### 5. Does the optimal mean divided by n log₂ n converge, and can it approach 1?

**Partial.** Our [entropy bounds](directions/mean.txt) exclude coefficient 1 with fewer than $c\log_2 n$ passes for fixed $c<1/2$. A second argument compares local permutations with an inversion-weighted law and excludes 1 when the number of gaps per dyadic interval is uniformly bounded. It leaves the possibility of increasingly dense groups of gaps, and does not establish a limit.

### 6. Does the second Janson–Knuth inequality hold when the larger gap comes second?

**Draft result for decreasing gaps.** For coprime $h>g>1$ the [new argument](reports/decreasing-gaps.pdf) gives $D_n=n\psi(h,g)-\mathbb{E} I_3\ge0$ at every input length, with equality only at $(n,h,g)=(2,3,2)$. It accounts for the different chances of tagging long and short columns. The proof combines [a linear estimate](reports/unequal-linear.pdf), [Fourier prefix sums](audit/third/moments/), [quantitative equalization](reports/quantitative-equalization.pdf) and the [earlier ranges](reports/sign-ranges.pdf). It awaits independent review.

**Open in the wider formulation.** [Janson and Knuth, Section 10](https://arxiv.org/pdf/cs/9608105) impose coprimality without specifying the gap order. The remaining case here is $n>g>h$ with $4\le h\le999$, excluding the [305 certified pairs](audit/third/moments/survey.tsv) in $19\le h<g\le59$. The other 217 rows are inconclusive. The [reverse-order argument](audit/third/reverse/reverse.txt) controls the linear term for every $g>h$ when $h\le18$, and through $g=1000$ for the other first gaps in this range. A general nonlinear comparison is missing. The [bracketing example](reports/remainders.pdf) shows why directly extending an equal-column proof can fail.

## Other questions

### 7. What happens at the worst-case pass transition?

**Partial.** Put $p\sim c(\log n/\log\log n)^2$. The [transition argument](directions/worst.txt) proposes an upper exponent $\min(3+1/\sqrt{c},2+\sqrt{2/c})+o(1)$ on $\log n$ in the cost per key. The lower exponent from the [earlier draft](notes/worst.tex) is $\max(2,1/\sqrt{c})$ up to a vanishing error. [Zhao and Ni](https://arxiv.org/abs/2608.10696v2) study a restricted class of grids.

### 8. What are the actual rates for unmodified Tokuda gaps?

**Partial on the worst case.** The [arithmetic reduction](directions/worst.txt) expresses the upper limiting polynomial exponent in terms of runs of common divisors. Matching [Zang’s lower exponent](https://arxiv.org/abs/2607.08997v3) reduces to excluding sufficiently long runs of multiples of 2, 3, 5 or 7. The [finite check](directions/tokuda_blocks.log) cannot bound the limiting run length. For the mean, geometric separation excludes coefficient 1 by our Q5 argument. The mean order is undetermined here.

### 9. Is 644, 701 or neither the optimal successor to 301?

**Open at finite sizes.** Distinguish unrestricted optimization from fixing the first seven small gaps. With that prefix fixed, either successor admits a mean within $O(n\log n/\log\log n)$ of the unrestricted optimum if all larger gaps are free. This [prefix argument](directions/practical.txt) explains why a first-order estimate will not decide the winner. Our [controlled trials](experiment/) show why a fixed continuation matters.

### 10. Do the middle ratios converge?

**Partial.** Require the same limit along all positions whose distances from both ends diverge. The [structural argument](directions/practical.txt) excludes both 1 and infinity in any family of optimal mean order. Convergence and the value of any common limit remain unsettled.

### 11. Is there a simple rule for the largest gaps?

**Partial.** Any membership pattern in the top $L$ possible slots, with $L=o(\sqrt{\log n})$, permits relative error tending to zero if the smaller gaps are free. The [transposition argument](directions/practical.txt) leaves macroscopic gaps such as $0.6n$ and exact finite choices open. Questions 9–11 are motivated by [Dokken’s conclusions](https://hexagonmath.org/2612.00739v1).

### 12. For two interleaved sorted chains, is the optimum attained by a finite block?

**Proposed negative answer to attainment.** In the odd-block formulation of [Pang Wei, Theorem 7.5](https://arxiv.org/pdf/2611.40195v1), repeat any block and change its odd radix by two. The [proof](notes/nonattainment.tex) shows that one choice strictly improves the ratio. A [second audit](audit/second/two/audit.txt) checked both branches and reconstructed the witness by insertion on an explicit array. The [integer witness](directions/check_block.py) gives $\gamma<25240/(6574\log 3287)$, approximately 0.474129 with natural logarithms. The exact infimum is still unknown here. This is a different input law from questions 2–6.

### 13. How do periodic gap catalogues change construction and truncation?

**Partial.** For primitive periodic tails our [concentration](notes/infinite.tex) and [deterministic selection](directions/construction.txt) arguments apply. Combining [Yu’s menus](https://arxiv.org/pdf/2612.04444v1) with Pang’s support extraction gives a subexponential deterministic construction. Polynomial-time uniform selection and a truncation guarantee for every length remain open. For nonprimitive tails our [earlier draft](notes/yu.tex) addresses the separate mixed-exception coefficient.

### 14. Is the limiting three-pass deficit positive for every fixed coprime pair with both gaps greater than one?

**Partial.** For either order, the [finite equation](notes/fixed.tex) gives a rational limit with error $O_{h,g}(1/n)$. [Theorem C](reports/sign-ranges.pdf) proves strict positivity for every fixed coprime $h>g>1$. [Section 9 of the main report](reports/decreasing-gaps.pdf) extends positivity to the increasing pairs covered for every length in Question 6. For the 305 certified pairs in the [table](audit/third/moments/survey.tsv), the strict Fourier margins give a positive lower bound independent of $n$ once $n\ge h$. For the other increasing pairs, strict positivity of the limit would reduce Question 6 to a finite check for each fixed pair. A unit gap always gives zero deficit.

### 15. What is the mean cost of Hibbard’s Shellsort?

**Open in the literature checked.** Is the mean $O(n^{5/4})$? Use all gaps $2^k-1<n$ for positive integers $k$, in decreasing order. [Weiss’s experiments](https://doi.org/10.1093/comjnl/34.1.88) motivated the exponent. [Vitányi, Corollary 2 and its discussion](https://arxiv.org/pdf/1501.06461v4) records the conjecture for shifts. Comparisons add at most $O(n\log n)$ stopping tests, so the same upper-bound question applies. Our [partial bound](directions/hibbard.txt) gives $O(n^{4/3})$ by combining [Pang’s displacement and covariance estimates](https://arxiv.org/pdf/2612.04763v1) with consecutive coprime Hibbard gaps. Whether the exponent can be lowered to $5/4$, and whether that order is sharp, remain separate questions.
