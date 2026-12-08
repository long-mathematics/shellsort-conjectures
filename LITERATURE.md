# Literature check

Checked on 7 December 2026 in New York, already 8 December UTC. This is a dated assessment of the sources found. It cannot establish priority or rule out an unpublished proof.

## How the records were checked

The arXiv web catalogue and Atom query for `all:shellsort` each returned 19 records. I also checked spelling variants, the names Ciura and Tokuda, and the original papers cited by recent authors. The 4 December record [ShuffleSnap](https://arxiv.org/abs/2612.06808v1) concerns grid layout. It does not supersede the Shellsort complexity results below. The Hexagon catalogue returned two works for `Shellsort`. I cross-checked `Shell sort`, `Shell-sort`, `Ciura`, `Tokuda`, `Janson Knuth` and `gap sequences`. An OpenAlex title search and broader web searches served as cross-checks. OpenAlex had the 6 December Dokken paper but missed the newer one at the time of the check. A DBLP request returned no usable JSON and a filtered Crossref query produced no useful matches.

The list below gives the specific versions relevant to the conclusions. Later versions may change the statements. The most recent items are preprints. Reading their statements and checking how we use them is distinct from independently refereeing all their proofs.

## Recent sources in reverse chronological order

| Record and date | Result used and its scope |
|---|---|
| [Michael Dokken, Hexagon 2612.00739v1](https://hexagonmath.org/2612.00739v1), 8 Dec UTC | Tables 2–5 and the conclusion address uniform mean key comparisons. The 644 and 701 families are separately tuned. The search does not certify global optimality. The catalogue timestamp is 01:15:46 on 8 Dec, corresponding to 7 Dec in New York. The supplied PDF and live version have identical SHA-256, `12589ea8edd168c2391a602619fa257c9589738552c18445c5b7faac3d8463e0`. |
| [Michael Dokken, Hexagon 2612.00609v1](https://hexagonmath.org/2612.00609v1), 6 Dec | Sections 3–6 give exact worst-case optimization through 47 keys. Larger examples through 512 are search results. This does not rank mean-optimal tables. |
| [Wei Pang, arXiv 2612.04763v1](https://arxiv.org/pdf/2612.04763v1), 3 Dec | Theorems 1.1–1.3 and 2.8 bound the pass tradeoff, approximate mean comparisons within one and give deterministic subexponential selection. Section 7 leaves polynomial selection and the general exponent unsettled. Reference [1], *Optimal Expected Comparisons in Classical Shellsort with Random Gaps*, is described as a project archive. I could not independently locate a public text and draw no priority conclusion. |
| [Miaozhen Yu, arXiv 2612.04444v1](https://arxiv.org/pdf/2612.04444v1), 2 Dec | Theorems 1.1–1.3 and 4.1, Sections 5–7. A primitive periodic tail permits optimal mean order. A common divisor in the tail changes the order. The mixed-exception coefficient, deterministic polynomial selection and infinite truncation questions are distinct. Our concentration note assumes Theorem 4.1. The stated Lean coverage in Section 7 does not extend to our drafts. |
| [Pang Wei, arXiv 2611.40195v1](https://arxiv.org/pdf/2611.40195v1), 30 Nov | Theorems 7.1 and 7.5. Input is already sorted on residue classes. The two-chain unrestricted coefficient is an infimum over odd blocks. The preprint leaves attainment and the exact value open. Quotient 7 is optimal in its divisibility model. The supplement addresses attainment and improves the upper bound. |
| [Cheng Du and Zongqi Wan, arXiv 2611.27671v1](https://arxiv.org/pdf/2611.27671v1), 20 Nov | Theorem 1.1, Corollary 1.2 and Theorem 1.3 give random-table expected cost on each input, a fixed table for each size by averaging, and randomized polynomial-time selection. A single infinite list, deterministic polynomial selection and a single table with optimal worst-case cost have different quantifiers. |
| [Zhenghan Zang, arXiv 2607.08997v3](https://arxiv.org/pdf/2607.08997v3), revised 14 Oct | Theorem 3 and the discussion on pp. 5–6 give the rational-geometric lower bound including Tokuda. This is a worst-case result. |
| [Bo Liu, arXiv 2609.29881v1](https://arxiv.org/pdf/2609.29881v1), 24 Sep | Section 4, especially Lemma 4.3, uses additional gaps in an asymptotic completion. Its matching exponent applies to that construction. The empirical criterion mixes operations. The Tokuda note adapts the carry argument, with no added gaps. |
| [Ziqi Zhao and Qingjian Ni, arXiv 2608.10696v2](https://arxiv.org/pdf/2608.10696v2), revised 15 Aug | Theorem 3.1 and Section 5 treat full product grids subject to size hypotheses. The result does not settle unrestricted gap optimization. Appendix B gives a related phase obstruction. |

## Older primary arguments that matter here

* [Janson and Knuth, equations (0.2)–(0.3), Sections 10–11](https://arxiv.org/pdf/cs/9608105v1) give the two conjectures and the four-pass direction. The paper concerns inversions remaining after the first two passes. It states coprimality without imposing a decreasing-order restriction in Section 10.
* [Yao](https://doi.org/10.1016/0196-6774%2880%2990003-6) supplies the earlier three-pass analysis. [Jiang, Li and Vitányi](https://arxiv.org/abs/cs/9906008v2) give a pass-sensitive encoding lower bound. [Vitányi](https://arxiv.org/abs/1501.06461v4) treats specified gap sequences. Our route argument for general pass budgets is written out independently.
* [Poonen, Section 11](https://math.mit.edu/~poonen/papers/shell.pdf) and [Plaxton and Suel, Sections 4–6](https://research.engineering.nyu.edu/~suel/papers/shell2.pdf) distinguish the unrestricted problem from the tradeoff at a fixed pass budget. [Sedgewick, Section 6](https://sedgewick.io/wp-content/themes/sedgewick/papers/1996Shellsort.pdf) records historically open questions. Several of the average-case questions now have announced solutions.
* [Corvaja and Zannier, Lemma 3](https://arxiv.org/pdf/math/0403522v1) is the external Diophantine input to the Tokuda argument. We checked its rational-field specialization. It provides finiteness without an effective search limit.
* [Ciura](https://doi.org/10.1007/3-540-44669-9_12) is the starting point for the finite prefix question. Empirical preference under one rule for filling in the larger gaps can reverse with a different rule.

See the [original review and experiments](reports/shellsort-conjectures.pdf), [supplement](reports/three-pass-audit.pdf) and [question-by-question status](QUESTIONS.md). A reproducible search should rerun both primary catalogues and compare version numbers before relying on these status labels.

## Follow-up on Pratt and Hibbard, 8 December 2026

[Pratt’s optimality question](QUESTIONS.md) concerns the best possible worst-case order over all tables. The open gap in [Poonen, Section 11](https://math.mit.edu/~poonen/papers/shell.pdf) is distinct from average cost on a particular sequence.

[Weiss, 1991](https://doi.org/10.1093/comjnl/34.1.88) presents empirical evidence. [Vitányi, Corollary 2 and the paragraph on Hibbard](https://arxiv.org/pdf/1501.06461v4) explicitly identifies the conjectured $O(n^{5/4})$ average inversion count for the gaps $2^k-1$. The follow-up arXiv query for Shellsort again returned 19 records, with no match for the conjunction with Hibbard. Hexagon returned two Shellsort works and no Hibbard match. [Liu, Section 3.2 and Table 2](https://arxiv.org/pdf/2609.29881v1) includes Hibbard as an experimental baseline. [Pang, Lemmas 3.2, 5.3 and 5.4](https://arxiv.org/pdf/2612.04763v1) supplies the estimates used in our [partial deduction](directions/hibbard.txt). I found no proof or disproof of the proposed Hibbard upper bound in these searches.
