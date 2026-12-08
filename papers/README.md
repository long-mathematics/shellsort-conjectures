# Shellsort preprints

Prepared 8 December 2026. These AI-assisted manuscripts have received internal mathematical and reference checks. External review is pending. The numbers below follow the research plan.

| Paper | Manuscript | Hexagon source | Review |
|---|---|---|---|
| 1. Nonattainment of the Optimal Two-Chain Shellsort Coefficient | [PDF, 4 pages](two-chains/two-chains.pdf) | [ZIP](two-chains/two-chains.zip) · [TeX](two-chains/main.tex) | [Proof and citations](two-chains/audit.md) |
| 2. Sharp Coefficients for Shellsort with Exceptional Gaps | [PDF, 4 pages](exceptional-gaps/exceptional-gaps.pdf) | [ZIP](exceptional-gaps/exceptional-gaps.zip) · [TeX](exceptional-gaps/main.tex) | [Proof and citations](exceptional-gaps/audit.md) |
| 3. The Optimal Average Cost of Three-Pass Shellsort | [PDF, 11 pages](three-pass/three-pass.pdf) | [ZIP](three-pass/three-pass.zip) · [TeX](three-pass/main.tex) | [Proof and citations](three-pass/audit.md) |
| 5. Worst-Case Shellsort with a Fixed Pass Budget | [PDF, 8 pages](fixed-budget/fixed-budget.pdf) | [ZIP](fixed-budget/fixed-budget.zip) · [TeX](fixed-budget/main.tex) | [Proof](fixed-budget/audit.md) · [Citations](fixed-budget/references.md) |

Paper 4 in the research plan concerns the second Janson–Knuth conjecture. Its [two research reports](../reports/README.md) remain separate from these submissions.

## Scope

1. Every finite odd block in Pang Wei's variational formula admits a strict improvement. The paper gives a smaller upper bound and proves that approaching the optimum requires a growing number of gaps. The exact coefficient is unknown.
2. Yu's coefficient is sharp for each fixed list of exceptions, including when other passes intervene. The upper bound uses Yu's construction. The lower bound and the order of the remainder are proved here.
3. The minimum mean over decreasing triples has an exact variational formula. Its approximate constant 0.60827 is illustrative. The first Janson–Knuth conjecture is proved for either order of positive coprime gaps. The separate [sign proof](../reports/README.md) is unnecessary for this paper.

**Paper 5.** A recurrence determines the optimal worst-case exponent for every fixed budget. The proof gives explicit decreasing gaps. Its separate growing-budget result stops below the transition to the unrestricted problem.

## Packaging and validation

Each archive contains only a root-level `main.tex` with an inline bibliography. The PDFs are previews. Each source builds independently without code, external figures, bibliographic tools, or shell escape. The [Hexagon guidelines](https://hexagonmath.org/about) request pdfLaTeX source. Keep the archives separate. The public research repository contains the optional checks.

Run `python3 papers/build.py` from the repository root with Python 3.10 or newer and a full TeX Live installation. The builder extracts each archive in a temporary directory, compiles it three times and checks the final log and the cited and defined bibliography keys. It prints SHA-256 digests. PDF bytes may vary across TeX installations.

All 27 rendered pages were inspected. For the initial three papers, the 14 unique external PDF targets were extracted from the annotations and checked. Eleven returned HTTP 200. The DOI records for Shell, Janson–Knuth and Vitányi redirected to the expected ACM or Wiley pages, which denied automated access with HTTP 403. The author, institutional, bibliographic and preprint records used for verification are detailed in the audits. The fixed-budget paper has a separate [source review](fixed-budget/references.md).

The byline follows the existing research byline of Christopher D. Long. Each manuscript discloses substantial AI assistance. The contributor controls authorship, the license, the account declarations about AI use and human understanding, and the decision to deposit. See the [submission log](../README.md#hexagon-submissions) for receipts and current status.
