# Audit of the two-chain paper

Checked December 8, 2026. This is an internal, AI-assisted mathematical and bibliographic review. The finite improvement proof stands on its own. Its interpretation as the optimal comparison coefficient for uniform two-chain input uses Pang Wei's Theorem 7.5. This audit does not independently establish that limit theorem.

## Primary sources and attribution

* [Pang Wei, arXiv:2611.40195v1](https://arxiv.org/abs/2611.40195v1) was the only version listed on the date checked. The byline, title and November 30 date agree with the record. The downloaded [PDF](https://arxiv.org/pdf/2611.40195v1) had SHA-256 `81db52ca8024136b6c518dcd204ec9c4f2ef41196ef0ffad3bb3008a36ca09ab`.
* Page 1 gives the input law and cost. Corollary 7.2 on p. 15 removes divisibility and pass restrictions and motivates the exponential weights in Lemma 3. Theorem 7.3 on pp. 15–16 explains the two endpoints of a shift. Corollary 7.4 on p. 16 supplies the comparison block with radix 387. Section 7.1 on pp. 16–17 defines the centered motion, the factor 1/2 in the shift cost and a second factor 1/2 in the coefficient. Theorem 7.5 uses natural logarithms, normalizes by 2m log m, and uses the same centered scaling identity. Page 18 explicitly leaves attainment open.
* [Shell's original algorithm](https://doi.org/10.1145/368370.368387) is cited for historical attribution only. Author, title, journal, July 1959 date, volume 2, issue 7, pages 30–32 and DOI agree with the [publisher-deposited Crossref record](https://api.crossref.org/works/10.1145/368370.368387).
* Searches for Shellsort in the [arXiv catalogue](https://arxiv.org/search/?query=shellsort&searchtype=all) and [Hexagon](https://hexagonmath.org/search?q=Shellsort), together with targeted searches for two-chain attainment, found no other resolution. This is a dated search with no guarantee of priority.

## Proof checks

1. The two centered routes for consecutive inputs agree up to their first unequal quotient. Final gap 1 guarantees such a step. Its two residues are negatives even when both vanish. The suffix costs agree by odd symmetry of centered division, so the absolute cost change is exactly 1/2.
2. Quotient vectors encode their starting integers because the last remainder vanishes. The exponential sum uses the factor 1/2 from the definition of the cost. Its one-coordinate sum is below 5, which is below the square of Euler's number. This proves the strict bound on the ratio used in the expansion case and the stronger estimate needed for Corollary 4.
3. The lower digits of a centered expansion fit in the interval required by the scaling identity, including the extreme digits. Strict descent between lists follows from the first gap being smaller than the radix. Repetition multiplies both the mean and the endpoint cost by the repetition count.
4. If the endpoint cost exceeds the mean, delete two endpoints after at least two repetitions and choose the repetition count so that its product with the excess exceeds twice the block coefficient. The numerator decrease then exceeds the corresponding logarithmic loss times twice the coefficient. Otherwise add two endpoints. The adjacent-cost estimate bounds the increase by the reciprocal of the new radix, strictly less than the logarithmic gain times twice the coefficient. The equality branch is genuine. For radix 25 and gaps (23, 13, 1), the endpoint and the mean are both 2.
5. Only finitely many odd blocks have bounded radix. The strict improvement rules out each one in a sequence converging to the infimum. The four-gap example places that infimum strictly below 1/2, so the lower and upper pass-count estimates in Corollary 4 have positive, bounded constants for all sufficiently large indices. The corollary concerns blocks in the variational formula. The exact infimum and the behavior of arbitrary input-dependent choices are outside the claim.

## Reproduction

The four-gap witness needs no external software. In Section 4, dividing the incoming lengths by their gaps gives successive remainders 134, then 15 and 16, then 1, 1 and 2, and finally zero. Each is in the nonnegative half of its centered interval. Applying the displayed period sum gives 2667, 3355, 3345 and 2725. Their sum is 12092. The two integer comparisons in the paper establish strict improvement without decimal rounding.

From the repository root, run the following with standard Python 3 and assertions enabled.

```sh
python3 directions/check_block.py
python3 audit/second/two/independent_two.py
```

Both programs were rerun. The first enumerates the centered quotients. The second counts shifts using actual insertion passes on a literal two-chain input, recovering the same four sums and the three earlier sums 315, 391, 321. Its rational logarithm bounds enclose the two ratios in [0.474128790679, 0.474128790680] and [0.474433013866, 0.474433013867]. Its output matched the [saved transcript](../../audit/second/two/independent_two.log). The script also checks endpoint and repetition identities on all 511 odd blocks through radix 19. These finite tests supplement the general proof.

The single-file source compiled in isolation with pdfLaTeX and shell escape disabled. All four rendered pages were visually checked. No unresolved references, citation warnings or overfull boxes remained.
