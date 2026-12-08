# Audit of Sharp Coefficients for Shellsort with Exceptional Gaps

Checked on 8 December 2026. This is an internal AI-assisted review. It establishes no claim of priority and provides no external peer review or formal verification.

## Scope and attribution

The paper proves a lower bound for **every** input-independent legal table with a given list of exceptions, including interleaved multiples of the tail divisor. The matching upper bound is an application of Yu's construction. The two bounds determine the minimum separately for each list, then over all lists. No assertion is made about the coefficient of the remainder, primitive catalogues, adaptive tables or worst-case complexity.

| Source | Check and use |
|---|---|
| [Miaozhen Yu, arXiv:2612.04444v1](https://arxiv.org/pdf/2612.04444v1) | Page 1 defines the model and Theorem 1.1. Pages 11–12, equation (5.1) and its proof, give a prefix of multiples of the tail divisor for **each** fixed suffix, including the suffix consisting only of 1. The constructed prefix can be chosen above every exception. Lemma 5.1 on page 12 uses a local displacement bound. Corollary 5.2 on page 13 treats nested divisors. Section 6 asks about arbitrary finite exceptions. The date in the bibliography is the arXiv submission date, 2 December, distinct from the manuscript date, 26 November. The proof takes equation (5.1) as an external theorem. The spectral construction and Yu's Lean material were not independently verified here. |
| [Svante Janson and Donald E. Knuth, arXiv:cs/9608105v1](https://arxiv.org/pdf/cs/9608105v1) | Page 14, Theorem 2, equation (9.2) with $(c,h,g)=(1,a,1)$ yields the two-pass count, also Yu (5.2). The second pass has gap one and the redundant final pass has no effect on the second count. The remainder is $O_a(m)$ at fixed $a$. The [Wiley record](https://onlinelibrary.wiley.com/doi/10.1002/%28SICI%291098-2418%28199701/03%2910%3A1/2%3C125%3A%3AAID-RSA6%3E3.0.CO%3B2-X) confirms the title, authors, pages, issue year and DOI. |
| [Bjorn Poonen, Propositions 1–2](https://math.mit.edu/~poonen/papers/shell.pdf) | The original padding proof compares shifted copies of one ordered list. Lemma 2 here couples two overlapping samples. The [journal record](https://www.sciencedirect.com/science/article/abs/pii/S0196677483710321) confirms volume 15, issue 1, July 1993, pages 101–124. |
| [D. L. Shell, A high-speed sorting procedure](https://api.crossref.org/works/10.1145/368370.368387) | The publisher-deposited Crossref record confirms the original algorithm citation, volume 2, issue 7, pages 30–32. The model of the present paper follows Yu. |
| [Andrew Chi-Chih Yao, An analysis of (h, k, 1)-Shellsort](https://www.sciencedirect.com/science/article/pii/0196677480900036) | The publisher record confirms the earlier fixed-gap analysis, journal, pages and DOI. The Janson–Knuth proof of Theorem 2 specifically credits Yao's work for the second pass. We use the stated Janson–Knuth estimate directly. |

The [Yu](https://arxiv.org/abs/2612.04444) and [Janson–Knuth](https://arxiv.org/abs/cs/9608105) histories each listed v1 as the latest version. Fresh downloads of the two versioned PDFs matched the copies used for the equation checks. Their SHA-256 digests, in order, were

```text
276aeaf39dc9ab2fb474ef31e9b53a74be392a7bef1a7ca73b6bdf5b6959f4e7
8bd6d6b2d33c3d2ee10d0255ff6b1a2c42998acf79ecfacacc4950e15df42d53
```

Targeted searches for periodic Shellsort catalogues and mixed exceptions returned Yu's preprint. The [Hexagon Shellsort query](https://hexagonmath.org/api/v1/works?q=Shellsort&limit=100) returned Dokken's two empirical and finite-optimization papers. Searches cannot rule out recent, unpublished or unindexed work.

## Proof checks

1. **Stochastic order.** For arrays of length $m+1$, the coordinatewise larger copy has its extra maximum at the end. The other copy has its extra minimum at the beginning. Removing these sentinels leaves exactly the length-$m$ runs because translating the positions by one relabels every gap class. This includes empty and singleton chains. The comparison of common slots gives the stated direction.
2. **Independence and discrepancy.** Distinct classes are independent in the i.i.d. continuous representation. The ordering of the comparison probabilities follows by conditioning on the key in the first class. For a compatible second class, the indices selected by a gap $h$ form one congruence class modulo $b=h/e$ because $D/e$ is invertible there, with the case $b=1$ selecting everything. A progression differs from its expected fraction by at most one on each initial segment. Every ordered pair of positions $i<j$ is counted once. The within-class contribution is exactly $I_{\mathrm{lcm}(D,h)}$.
3. **Sorting inside classes.** Only intervening keys in different compatible classes can change the cross count when an inverted pair is exchanged. Each such change is zero or a decrease by two. A key outside the interval has unchanged total contribution. The prefix preserves each class's multiset.
4. **Descent and uniformity.** The running divisor divides every preceding gap, including intervening multiples of $d$. Zero decreases have zero coefficient and can be discarded. The first strict decrease exists even for $H=(1)$. All relevant divisors and all exception lists belong to fixed finite sets. In equation (4), the factors $e/h$, $e$ and $(n/e)^{3/2}$ account for sampling, class count and class length. Rounding each class length costs $O_D(\sqrt n)$ in the main term, absorbed by the linear remainder.
5. **No double counting.** The argument sums only the cross-class lower estimates at strict decreases. The entire prefix before the first decrease and the within-class component at that decrease remain available. An auxiliary comparison sort spends both of these terms plus at most $Ln$ further comparisons, with $L$ uniformly bounded because the first decrease occurs at a fixed exceptional gap or 1. Its comparison tree gives the additive lower bound. The arithmetic comparison in the example reduces to $\sqrt 3>9/7$.

## Exact finite diagnostic

The standard-library Python check below enumerated all input permutations for $2\le n\le8$, every $2\le D\le n$, every decreasing prefix made of multiples of $D$ below $n$, and every $1\le h<n$. It passed for 69 prefix choices, 951,620 input and prefix combinations, and 374 parameter quadruples. It checks marginal order at integer rank thresholds, class preservation, cross-count monotonicity and the two-sided discrepancy before the final sorting step. The check is diagnostic only.

```python
import itertools, math
def sweep(x,h):
    y=list(x)
    for j in range(min(h,len(x))):
        y[j::h]=sorted(y[j::h])
    return tuple(y)
def count(x,h):
    return sum(a > b for i,a in enumerate(x) for b in x[i+h::h])
cases=prefixes=pairs=0
for n in range(2,9):
    pi=list(itertools.permutations(range(n)))
    for D in range(2,n+1):
        gaps=list(range(D,n,D))[::-1]
        for bits in range(1<<len(gaps)):
            prefixes+=1
            P=[g for j,g in enumerate(gaps) if bits>>j&1]
            Z=pi
            for g in P: Z=[sweep(x,g) for x in Z]
            pairs+=len(Z)
            assert all(sweep(x,D)==sweep(y,D) for x,y in zip(pi,Z))
            for j in range(n-D):
                for k in range(n):
                    assert sum(x[j]>k for x in Z)<=sum(x[j+D]>k for x in Z)
            def s(h): return sum(count(x,h) for x in Z)
            M={h:s(h) for h in range(1,n+1)}
            for h in range(1,n):
                e=math.gcd(D,h); L=math.lcm(D,h); b=h//e
                C=M[e]-M[D]
                assert all(count(z,e)-count(z,D)>=count(sweep(z,D),e) for z in Z)
                assert abs(b*(M[h]-M.get(L,0))-C)<=b*n*(D//e-1)*len(Z)
                cases+=1
print('n<=8 prefixes, inputs with prefixes, (n,D,P,h) cases:',prefixes,pairs,cases)
```

## Source and rendering

The source built in an isolated directory with three passes of `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex`. The last log contained no warnings or box diagnostics. All four rendered pages were inspected. The six external PDF link targets were extracted with `pdfinfo -url` and matched to their bibliographic records.
