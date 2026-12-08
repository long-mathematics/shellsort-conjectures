Independent checks of the three-pass sign calculations
7 December 2026

1. Complementary cost at a quadrature node

Run python3 spot.py /path/to/all_sizes.cpp
If the C++ file is in this directory or its parent, python3 spot.py suffices.
Use Python 3.9 or later and a C++17 compiler with unsigned 128-bit integers.
The default compiler is g++. Set CXX to another executable if necessary.
The script builds a temporary driver around the original evaluator and leaves
the source untouched. All test data are embedded. See spot.log for the output.

Let P=2^46 and t=(x/P) min(1/2,g²/(3k)), with the minimum taken as 1/2
when k=0. Write t=a/z in lowest terms and n=h(k+1)+b. For a column of
length L, tabulate the integer weights

    choose(L,j) a^j (z−a)^(L−j)

in buckets hj mod g. These are the displacements of the column counter in
raw array residues. For a tag in column i use L_i−1 trials there, enumerate
the raw tag residue, and treat each direction d=1,...,g−1 separately.
In each other column sum weights in the d raw residues reached by successive
steps h from the tag. The resulting hit and miss weights give a polynomial
of degree one. Multiply the h−1 polynomials and read off the weights of Q.
Multiply by h−1−|Q−floor(hd/g)|, the tag's weight, and L_i. Sum over tags
and divide by n z^(n−1).

This calculation uses direct binomial coefficients, with separate passes for
each tag and direction. It avoids the production implementation's cyclic
squaring, modular inverse, arc pairing, and simultaneous tag recurrence.
The check compares exact rationals. The recorded error column is the ceiling
of 10^12 times the difference between the exact answer and the C++ result.
All 60 differences lie in [0,7230·10^−12]. Cases include both sides of the
switch in t, an even modulus with a self-complementary direction, small and
large column remainders, and the extreme gap pair (18,17). This tests the
one-node evaluator. It does not certify the quadrature or the infinite cover.

2. Linear-term identity and interval signs

Run python3 bias_direct.py
Only the Python standard library is required. See bias_direct.log.

This check uses raw residue arcs, integer forward differences of the absolute
value, and direct sums over ordered pairs. It imports no certificate code.
For 2≤g<h≤12 with gcd(h,g)=1 it builds the three aggregate arrays afresh
for each remainder b. It sums their discrete second differences on each
centered interval and tests the slope in m and the value at m=1 at both
endpoints of a=t(1−t). All 2,932 sign inequalities hold.

For each pair and remainder it also checks equation (1) of the linear-term
note for m=1,2,3,4. On the left it enumerates the tag and partner counts
independently. For two long columns at most (m+1−1)+(m+1)=2m+1 Bernoulli
trials occur, so the degree in t is at most 2m+1. On the right each of m
operator factors has degree at most two. Equality at t=j/(2m+1) for
j=0,...,2m+1 therefore proves polynomial equality for that case. Clearing
denominators gives integer comparisons at all 8,316 points, establishing
1,188 identities. The separate all-m argument is in the linear-term note.
The sign of the linear term alone does not bound the nonlinear remainder.
