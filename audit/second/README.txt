Internal review of bf2a83d and follow-up work, 7–8 December 2026

The two-chain audit is in two/audit.txt. It checks the original cost
model, the two inequalities behind Wei's variational formula, the
repetition identity and both strict endpoint perturbations. The separate
insertion program checks the witness without computing balanced quotients.
The same review covers the two entropy arguments.

The earlier Janson–Knuth certificates and threshold are reviewed in
sign/audit.txt. The current proofs are notes/equal.tex and notes/ranges.tex
in the root repository. Sections 8–10 of the latter give the fixed-gap
limit and finite reduction. For the equal-column proof, read interlace.txt,
equal.txt, nonlinear.txt and linear.txt in sign/ alongside the PDF.
The more general bias.txt covers the linear term through h=100 with the
actual length weights. Its nonlinear analogue is still missing.
The all-length calculation for h<=18 is in the sibling audit/ranges tree.

The first version of our reciprocal-length estimate could undercount a
wrapped phase change. That version is discarded. The published estimate
uses full oscillations over the cycle for every affected column. The
generator and evaluator were rerun on the resulting grid, and a separate
rational implementation checked the evaluator. See ranges/spot under audit.

The construction, infinite-sequence, worst-case and practical arguments
are reviewed in other/audit.txt. The four suggested clarifications there
were applied in the directions directory. The Tokuda script already used
ordinary gcd and its numerical output did not change.

These are internal, AI-assisted checks. They do not establish priority,
formal verification or independent peer review. See REPRODUCE.txt for
commands, dependencies and a distinction between certificates and tests.
