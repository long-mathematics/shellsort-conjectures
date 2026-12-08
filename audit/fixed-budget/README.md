# Fixed-pass worst-case Shellsort audit

Reviewed 8 December 2026 against the [original TeX](../../notes/worst.tex) at [revision 2caf3e6](https://github.com/long-mathematics/shellsort-conjectures/blob/2caf3e6526bfd47eed1f6480e866067ac9e15b63/notes/worst.tex).

**Verdict.** The internal reviews found no substantive defect in the fixed-budget exponent. The local lower bound and each of the two upper arguments give the stated result. This note supplies the quantifiers and estimates we would add before publication and an explicit replacement for the polynomial search. The review used AI assistance. Independent refereeing and a priority assessment remain outstanding.

## Statement and qualifications

For $n\ge2$, take the minimum worst-case comparison count $W_p(n)$ over strictly decreasing tables of **at most** $p$ positive integer gaps below $n$ ending in 1. Fix the table before seeing the permutation. The budget $p$ is a fixed positive integer. Set $e_0=1$ and

$$
x_j=e_{j-1}-a,\qquad
e_j=\min\left(\{1\}\cup\left\{
\frac{\sum_{i\in S}x_i}{\lvert S\rvert-1}
\;\middle|\;S\subseteq\{1,\ldots,j\},\ \lvert S\rvert\ge2
\right\}\right).
$$

Writing $a_p$ for the root of $x_p(a)=0$, the claim is $W_p(n)=\Theta_p(n^{1+a_p})$. Constants with subscript $p$ may depend on the budget. The six rows of the original table are correct. The additional two rows below come from exact rational arithmetic.

| Maximum passes | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Exponent | 2 | 2 | 5/3 | 11/7 | 35/23 | 28/19 | 179/125 | 7/5 |

* State $n\ge2$ and $F_0=n$. For one or two allowed passes the matching upper bound uses insertion sort alone. The two-pass entry would require different wording for exactly two passes.
* The constructive appendix is for $p\ge3$ and only prefixes $1\le j<p$ with $e_j<1$. The last gap has zero exponent and never needs a polynomial. The original appendix leaves this restriction implicit. Read every choice of a common denominator as clearing $a_p$ as well as all $x_i$.
* The collision computation uses the independent product law before imposing coprimality. Select all good events simultaneously by a union bound. Conditioning on pairwise coprimality at the outset would invalidate the displayed independence argument.
* The result is asymptotic for each fixed budget. It does not decide whether the unrestricted optimum improves upon Pratt's order.

## Lower bound

**Root and monotonicity.** The available subsets grow with $j$, so the exponents are nonincreasing in $j$. Each $x_j$ is a minimum of finitely many affine functions of $a$ with rational coefficients and slopes at most $-1$. This follows inductively by distributing the finite minima through the positive sums. At $a=0$ each equals 1, while at $a=1$ all are nonpositive. Thus the zero is unique and rational. For $p\ge3$, $x_3(1)=-1$ implies $a_p<1$. If an earlier $x_j$ vanished at this root then $e_{j-1}=a_p<1$ would have a minimizing subset. Adjoining the zero term strictly decreases its positive quotient, forcing $x_{j+1}<0$, a contradiction.

**Order preservation.** At a gap $h$, opposite endpoint padding by $h$ sentinels compares two shifted copies coordinatewise. The sentinels stay fixed and every order statistic is monotone, so later passes preserve this ordering. This is [Poonen, Propositions 1–2 and Lemma 1](https://math.mit.edu/~poonen/papers/shell.pdf). The same paper's Proposition 5 bounds the change of ordinary inversions from an exchange. A chain insertion can be realized by adjacent chain exchanges with one successful comparison per exchange.

**Phase test.** If the worst count for a table is $nT$, put $B=1000(T+1)$ and $D=8\pi+1$. For real $2\le Q\le n$, let $q=\lfloor Q\rfloor$. If the product of the quantities $\lceil8\pi Q/h\rceil$ over $Q/B\le h<Q$ is smaller than $q$, there are two of the $q$ fractional-part vectors in one box. Subtract their indices to get $0<k<q$ with $\operatorname{dist}(kh/q,\mathbb Z)\le h/(8\pi Q)$ for every such gap. Compare the equal-width approximation argument in [Zang, Lemma 2](https://arxiv.org/pdf/2607.08997v3). Here the widths vary with the gaps.

Rank each full block by the scores $i\pm2Q\cos(2\pi ki/q)$ with ties broken by index. Give successive blocks increasing disjoint sets of keys and the final increasing remainder the largest keys. The cosine perturbation changes by at most $h/2$ over each tested gap. Any gap at least $Q$ crosses a block boundary. The input is ordered at all table gaps at least $Q/B$.

The cosines sum to zero and their squared sum is $q/2$, or $q$ if $2k=q$. The squared differences over unordered pairs therefore sum to at least $q^2/2$. Pairs with absolute difference at most $1/2$ contribute at most $q^2/8$. The remaining pairs each contribute at most 4, so at least $3q^2/32$ pairs have absolute difference greater than $1/2$. Each gives an inversion for one sign. Choose that better sign for every block. There are at least $n/(2q)$ full blocks and $q\ge Q/2$, giving at least $3nQ/256$ inversions. Every actual exchange has distance below $Q/B$, so the required comparison count is at least $3nB/512>nT$. This contradiction proves the product inequality for real $Q$, including the case of an empty product.

**From products to gaps.** Let $F_j$ be the minimum of $n$ and the geometric products in the original draft over subsets of the first $j$ gaps. For $Q=3DBh_j\le n$, every contributing gap is at least $3Dh_j$ and precedes $j$. The product bound and $q\ge Q/2$ imply that the product of the $k$ contributing gaps is at most $2D^k Q^{k-1}$. The case $k=0$ is impossible, and $k=1$ would force a gap at most $2D$. For $k\ge2$ taking the $(k-1)$st root gives $F_{j-1}\le2D^2Q$. For $Q>n$ the cap suffices. Thus $h_j\ge F_{j-1}/(6D^3B)$.

Induction in logarithms to base $n$ gives $\log_n h_j\ge x_j(a)$ with $a=\log_n(6D^3B)$, even for $a>1$. If the actual number of passes is $s\le p$, the final gap gives $x_p(a)\le x_s(a)\le0$. Consequently $n^{a_p}\le6D^3B$. Since $T\ge(n-1)/n\ge1/2$, one may use $W_p(n)\ge n^{1+a_p}/(18000D^3)$.

## Upper bound by polynomial specialization

Take $a=a_p$. Every prefix with $j<p$ and $e_j<1$ satisfies

$$
\sum_{i\le j}(e_j-x_i)_+=e_j,\qquad e_j>x_j.
$$

Indeed a minimizing subset gives equality without truncation, and no other subset of size at least two can do better. Singletons give strictly less since all these $x_i$ are positive. At least two indices contribute and the last one is among them.

Clear denominators with $N$ and put $d_i=Nx_i$ for $i<p$, $D=Ne_j$ and $J=\{i\le j:d_i<D\}$. Then $D$ is an integer because $e_j=x_{j+1}+a_p$. For the space $V_s$ of rational polynomials of degree below $s$, the map

$$
\Phi_j:\bigoplus_{i\in J}V_{D-d_i}\longrightarrow V_D,\qquad
(A_i)\longmapsto\sum_{i\in J}A_iP_i
$$

is square. The original existence proof is sound. Tiling $D$ slots by lengths $D-d_i$ gives starts at most $d_i$, so each prefix determinant has its own monomial witness. A product of nonzero polynomials is nonzero even if the witnesses differ. Including the constant coefficients as factors, then rescaling the polynomials, justifies fixing constant terms to 1. Including differences of equal-degree leading coefficients preserves nonvanishing. A nonzero polynomial cannot vanish on the entire positive integer grid.

### An explicit choice found in this audit

The following choice avoids any search for admissible coefficients.

$$
c_i=p-i,\qquad P_i(X)=(1+c_iX)^{d_i}\quad(1\le i<p).
$$

Suppose a linear functional $L$ on $V_D$ annihilates the image of $\Phi_j$. Set $f(y)=L((1+yX)^{D-1})$. At $y=c_i$, derivatives of order $0\le k<D-d_i$ vanish. Indeed the differentiated polynomial is a scalar multiple of $X^k(1+c_iX)^{D-1-k}$, divisible by $P_i$ with quotient of degree below $D-d_i$. The distinct roots have total multiplicity at least $D$. Since $\deg f<D$, it vanishes identically. The coefficient of $y^k$ is $\binom{D-1}{k}L(X^k)$, so $L=0$. This proves invertibility simultaneously for all needed prefixes. The positive $d_i$ decrease weakly and the $c_i$ decrease strictly, giving strictly decreasing evaluated gaps.

### Passing to integers

Let $\Delta_j$ be the absolute determinant in the monomial bases. Take $t$ to be the least multiple of their product at least $n^{1/N}$, with an empty product equal to one. For fixed $p$, $t\sim n^{1/N}$. Set $h_i=P_i(t)$ for $i<p$ and $h_p=1$. For large enough $n$ these are legal since $0<d_i<N$. In a needed prefix write $m=h_j$, $\Delta=\Delta_j$. Then $m\equiv1\pmod\Delta$ and $m<t^D$ eventually since $d_j<D$.

For each $0\le v<m$ choose $0\le r<\Delta$ congruent to $v$ modulo $\Delta$. The integer $u=(v-rm)/\Delta$ satisfies $|u|\le m<t^D$. Expand $u$ as a signed base-$t$ digit polynomial using $D$ digits of magnitude below $t$. The sign-adjusted adjugate times the coefficient vector gives coefficients of size $O_p(t)$. Evaluation at $t$ yields

$$
\Delta u=\sum_{i\in J}b_i h_i,\qquad |b_i|\le C_p t^{D-d_i}.
$$

Here the factor $t$ from the digits is already included by summing the geometric series for degrees below $D-d_i$. Shifting each coefficient by a fixed integer upper bound on its magnitude translates the entire residue group, preserving coverage and making the coefficients nonnegative. Every residue has a representative of size $O_p(t^D)$. Adding copies of $m$ represents every larger integer. This proves the threshold $O_p(n^{e_j})$.

An alternative rounding, also checked below, takes $t$ divisible by the product of primes up to $\max(N,p)$. The argument with $L$ works over every field of prime order greater than this cutoff since the nodes remain distinct and the binomial coefficients remain units. Every prime factor of $\Delta$ is therefore at most the cutoff. This guarantees $\gcd(m,\Delta)=1$, which suffices when $r\equiv v m^{-1}\pmod\Delta$ (take $r=0$ for $\Delta=1$). One cannot assume $m\equiv1\pmod\Delta$ for this alternate rounding.

## Independent upper bound by random gaps

For a needed prefix put $H_i=n^{x_i}$, $I=J\setminus\{j\}$ and $L_i=\lceil n^{e_j-x_i}\rceil$ for $i\in I$. The product of the unrounded lengths is $H_j$ and $2\le L_i\le\lceil H_j\rceil$. Sample each gap before the final one independently from the integers in $[H_i,2H_i]$. The chance of pairwise coprimality is bounded below for fixed $p$. For primes up to a fixed cutoff use the Chinese remainder theorem. The product of the probabilities that at most one gap is divisible by each prime stays positive since the deficits are $O_p(\ell^{-2})$. For a larger prime $\ell$, divisibility has probability at most $6/\ell$ in each interval, or zero if $\ell>2H_i$. A union bound over pairs and the convergent tail finishes the argument.

When $I$ has one index, coprimality gives all residues modulo $m=h_j$ from the first $m$ multiples, bounded by $4n^{e_j}$. Otherwise consider the sum modulo $m$ of the independent uniform box digits in $[0,L_i)$ weighted by $h_i$. For the difference vector $\delta$ of two independent digit draws, the event $\delta=0$ has probability at most $1/H_j$. Given $m$ and nonzero $\delta$, each weight has maximal residue probability at most $6/m$, since $H_i\ge H_j$. The kernel of the sum map on $k=|I|$ coordinates has size $m^{k-1}\gcd(m,\delta_1,\ldots,\delta_k)$ after relabeling. The conditional collision probability is at most $6^k$ times that gcd divided by $m$.

Bound the gcd by the sum of its divisors, average over $m$, and use $\Pr(d\mid m)\le6/d$. The resulting sum over $d\le2H_j$ of probabilities that $\delta\ne0$ and all digits are divisible by $d$ is bounded. For $d\le L_*=\min L_i$ two independent coordinates give at most $4/d^2$. For $d>L_*$ one shortest coordinate must vanish, of probability $1/L_*$. Another coordinate is a nonzero multiple with probability at most $2/d$ for each choice. The sum is $O_p(1+\log(2H_j)/L_*)=O_p(1)$ since the fixed positive powers defining the lengths are bounded away from zero for fixed $p$. The expected collision probability is therefore $O_p(1/H_j)$.

Markov's inequality over the finite list of prefixes gives simultaneous success with positive probability after intersecting with coprimality. Cauchy–Schwarz forces a positive fraction $\eta$ of all residues in the image $A$, and $A$ contains zero and a unit. In the Cayley graph with steps $A-A$, the translates of $A$ at alternate vertices along a shortest path are disjoint. Otherwise two vertices at distance at least two are equal or adjacent. Hence the diameter is at most $\lceil2/\eta\rceil$. Translating signed representations as above gives the required nonnegative threshold.

## Converting either construction to comparisons

The selected gaps are sorted decreasingly. At each pass let $j+1$ be the smallest original index still unused, with gaps at least $n$ discarded and treated as vacuously ordered. The actual gap is at least $h_{j+1}\ge n^{x_{j+1}}$. All first $j$ gaps remain ordered. Every nonnegative sum of them is ordered by following forward steps between the endpoints. A discarded gap cannot occur in such a sum for a distance below $n$. Take threshold $U=n$ if $j=0$ or $e_j=1$, and the prefix bound otherwise. Every inversion within a chain has distance below $U$, giving at most $nU/h$ successful comparisons at gap $h$ plus at most $n$ stopping tests. Use $e_j-x_{j+1}=a_p$ and sum at most $p$ passes. This completes the fixed-budget argument independently by either construction.

## Scope of the growing-budget calculation

The fixed-budget collision constants are unsuitable for varying $p$. The separate prime construction uses $K=\lceil(\log n)^6\rceil$. Uniformly for $p\le(\log n)^2$ each interval $[KH_i,2KH_i]$ contains at least a constant times $KH_i/\log n$ primes by the prime number theorem. Duplicate probability is $O(p^2\log n/K)=o(1)$. Given $m$ and nonzero $\delta$, select one nonzero coordinate before revealing the other gaps. Its magnitude is below $H_j\le m$, hence invertible modulo this prime. Collision requires one residue, of probability $O(\log n/m)$. The zero vector contributes at most $2K$ to the expected collision probability multiplied by $m$. Simultaneously one gets inverse density $O(pK)$, thresholds $O(p^2K^2n^{e_j})$ and total cost $O(p^3K^2n^{1+a_p})$.

The integral bounds on $R_p=1/a_p$ in the original recurrence lemma also check out. At the root each point contributes at most $1/2$ to the integral of the triangular weights, giving $R_p\le\sqrt p$. For $p\ge7$, the trial value $R=\sqrt{p+3}-2$ satisfies $R^2+4R=p-1$. The unclipped counting integral is $t+4/3$ before losing at most one to rounding. Clipping at $R-1$ leaves every contributing point above $t-1$. Thus $R_p\ge R$. The extra logarithm of the prefactor is negligible when $p\to\infty$ and $p=o((\log n/\log\log n)^2)$. The argument gives no matching estimate at the transition. Compare [Poonen, Theorem 1 and Section 11](https://math.mit.edu/~poonen/papers/shell.pdf) and [Plaxton and Suel, Theorem 4.1 and Section 5](https://research.engineering.nyu.edu/~suel/papers/shell2.pdf).

## Reproducible diagnostics

Run these with Python 3.10 or later from the repository root. They use the standard library and reject disabled assertions.

```sh
python3 audit/fixed-budget/check_lower.py
python3 audit/fixed-budget/check_random.py
python3 audit/fixed-budget/check_deterministic.py
```

* The lower-bound checker compares exact rational supporting-line roots against all subsets through 12 passes. It checks ordering and reciprocal bounds through 40 passes. The 2,256 floating-point cosine examples are illustrative.
* The collision checker treats 33,728 residue boxes, of which 27,632 generate the group. It compares direct integer counts with the kernel formula and checks the diameter consequence.
* The polynomial checker verifies dimensions through eight passes. It tests 14 matrices and 715 target residues with the alternative rounding. The large matrices at seven passes are omitted from inversion tests. The direct four-pass example checks every even parameter from 2 to 40.

The finite checks are diagnostics. The arguments above address arbitrary fixed budgets.
