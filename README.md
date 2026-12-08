# Shellsort conjectures

[Read the original 30-page report](reports/shellsort-conjectures.pdf) · [Reproduce the calculations](REPRODUCE.txt)

This repository contains AI-assisted mathematical research drafts. The proposed proofs need independent review. No priority claim is made.

The [three-pass note](notes/three.tex) studies the two conjectures in [Janson and Knuth, Section 10](https://arxiv.org/pdf/cs/9608105). Its main observation is that the expectation of the sum of the column counters can be computed using a common random shift. This bounds the bias without assuming the counters are uniform. The original note gives a proposed proof of the error estimate and a partial result for the sign.

The [limiting cost](notes/full.tex) and [separation argument](notes/separation.tex) address the best choice of three gaps. The approximate constant 0.60827 is numerical. The [integer certificate](checks/certify.py) addresses coprimality only.

Other notes cover [periodic gap catalogues](notes/yu.tex) and [worst-case pass budgets](notes/worst.tex). The [paired experiment](experiment/) holds the larger gaps fixed while comparing gaps 644 and 701 using continuations from [Dokken's tables](https://hexagonmath.org/2612.00739v1). All data here come from our own runs.
