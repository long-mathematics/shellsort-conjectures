# Proof audit for Worst-Case Shellsort with a Fixed Pass Budget

Reviewed 8 December 2026. The [manuscript](main.tex) incorporates the [earlier audit](../../audit/fixed-budget/README.md) and replaces the polynomial search with explicit gaps. See also the [reference and overlap checks](references.md). This AI-assisted internal review found no remaining gap in the stated claims. External review remains outstanding.

## What is optimized

For each input size the table is chosen before seeing the permutation. The cost counts all key comparisons in straight insertion, including unsuccessful tests. Theorem 1 gives $W_p(n)=\Theta_p(n^{1+a_p})$ for **at most** $p$ passes with $p$ fixed. The lower bound applies to every shorter table because $x_p(a)\le x_s(a)$ for $s\le p$. For budgets 1 and 2 the upper bound uses just insertion sort. The strict positivity of earlier exponents at the root is used only for $p\ge3$.

## Lower bound

* In Lemma 3 the box count uses $q=\lfloor Q\rfloor$. Each constrained coordinate corresponds to a **table gap** in the half-open interval $[Q/B,Q)$. The construction also works for an empty product, nonintegral $Q$, a final partial block and the exceptional frequency $2k=q$.
* The better of the two signs gives at least $3q^2/64$ inversions per full block. The same sign works in every block. The count is at least $3nQ/256$ after both rounding losses. Order preservation keeps all exchanges shorter than $Q/B$, so the comparison count exceeds $nT$.
* With $D=8\pi+1$ and $Q=3DBh_j$, a single contributing gap would be both at most $2D$ and at least $3Dh_j$. For two or more gaps, taking the appropriate root costs at most $2D^2$. The case $Q>n$ uses the cap $F_{j-1}\le n$. These estimates give the uniform lower constant $1/(18000D^3)$ in (2).

## Explicit upper bound

For each prefix with $j<p$ and $e_j<1$, equation (3) makes the multiplication map square. The derivative test in Lemma 5 imposes exactly $D$ zeros with multiplicities at distinct nodes on a polynomial of degree below $D$. All its coefficients vanish, forcing the annihilating functional to vanish on the monomial basis.

The same multiple $t$ of the product of determinants works for every required prefix. Hence the modulus $m=h_j$ is 1 modulo the relevant determinant $\Delta$. Choosing $r$ congruent to $v$ modulo $\Delta$ makes $(v-rm)/\Delta$ an integer of magnitude below $t^D$. The adjugate yields bounded signed coefficients. The translation to nonnegative coefficients is independent of the target residue and therefore permutes all classes. Adding copies of the prefix gap $m$ covers the tail. The constants here may grow with $p$.

Lemma 4 also applies when the realized gaps change order. At each pass the largest unused gap dominates the gap at the smallest surviving unused index. Every gap before that index is already ordered or vacuous. A discarded gap of size at least $n$ cannot occur in a nonnegative representation of a distance below $n$.

## Growing budgets

Proposition 7 estimates the collision probability under independent prime draws **before** excluding duplicates. A nonzero difference selects a coordinate independently of the draws, and its absolute value is below the prime modulus. Markov's inequality and a union bound then enforce the prefix estimates and distinctness simultaneously. The chosen table works for every input.

In Lemma 8 the integral of each point's contribution is at most $1/2$. In the reverse direction the counting error costs at most one over a unit interval, and clipping at $R-1$ leaves contributing points strictly above $t-1$. These give $\sqrt{p+3}-2\le1/a_p\le\sqrt p$ for $p\ge7$. The logarithmic loss from Proposition 7 is negligible for Theorem 2 only in the stated range. This argument leaves the unrestricted worst-case problem open.

## Reproduction

Run from the repository root with Python 3, with assertions enabled.

```sh
python3 audit/fixed-budget/check_lower.py
python3 audit/fixed-budget/check_deterministic.py --paper
python3 audit/fixed-budget/check_random.py
```

* The recurrence checks use rational arithmetic through budget 40 and enumerate subsets through 12. The 2,256 floating-point block examples are illustrative.
* The paper option implements the exact rounding rule with $n=(t-1)^N+1$ and $t=M(p+1)^N$. For budgets 3 through 8 it checks prefix dimensions. It skips large matrix inversions at budget 7. The other budgets give 14 matrix checks against an independent confluent Vandermonde determinant formula and 728 target residue tests. The small four-pass construction is checked at every even $t$ from 2 through 40. Without the option the script exercises the earlier alternative rounding.
* The finite box tests cover 33,728 boxes, including 27,632 generating examples. They check the collision and diameter arguments shared with the earlier construction. They do not validate asymptotic estimates for primes.

None of these finite tests is needed as a premise of the theorems.
