DECREASING-GAP AUDIT                                      8 December 2026
Reviewed revision 0bab4bcbc5c4d07224324a75b032b489943e3e0e

Verdict

We found no gap affecting the proposed inequality for uniform permutations
and coprime h > g > 1. The full decreasing verifier passed from a clean
archive of the reviewed revision. We checked the reductions and built the
alternative calculations below. These are internal AI-assisted checks.
External mathematical review and formal verification remain outstanding.
The unrestricted problem with g > h is outside this audit.

Changes following the review

* Section 7 of the main paper now characterizes equality for n >= 1.
  Only (n,h,g) = (2,3,2) gives equality.
* Section 9 integrates the full half interval in the Fourier estimate.
  Its decreasing-limit proof now uses the pointwise estimates already
  established in this paper and Theorems A and B of the ranges note.
  The older equal-column interlacing proof is unnecessary here.
* The quantitative note now specifies the binomial hypothesis for one
  Stirling upper bound and says "sums of squares" in the spread estimate.
  The two calculations already used these interpretations.
* None of the original verifier sources, thresholds or logs was changed.

Reproduce from the repository root

    bash audit/verify-sign.sh decreasing
    bash audit/decreasing/run.sh

See REPRODUCE.txt for the environment. Use C++20 for the second command.
It regenerates each additional log in a temporary build or pipeline and
stops on a failed assertion or difference. Keep Python assertions enabled.
The second run supplements the first. In particular it checks the small
grid at its 66 reported minima, while the first recomputes the full grid.
The logs for the two Fourier bounds differ because the arithmetic and
allowances differ. Each runner compares against its own reference values.

1. Basic identity, normalization and strictness

At fixed tag value t, a tag column i has probability M_i/n, where
M_i=m+[i<b] and n=mh+b. In physical residues let J be the marked counter
and J' = J+hd mod g. Initially the arc excluding J and including J' has
q+[J>J'] counters, q=floor(hd/g). This follows by telescoping the counts
of sites in [0,h) of the successive residues J+h,...,J+hd. Each smaller
key advances one counter. Only departures from J and J' change the count,
with signs + and - respectively. At the end the marked counter is outside
the arc. Thus Q-q is the number of slots in chain J' before the tag minus
the number of keys smaller than the tag in that chain. Sorting this chain
makes the absolute difference exactly the number of inverted partners.
There is no assumption that a last partial row is full.

Summing over directions and tags counts both ends of each inversion.
Reversing positions and complementing keys preserves this count and maps
t to 1-t. This gives D_n = n times the integral of B-F on [0,1/2].
A shared shift is valid for the sum of marginal probabilities. In the
loss calculation the remaining columns are independent given the tag
column and phase. Using the shared shift there would change the law.

At t=0 the tagged cost is i mod g. The weighted mean is a mixture of
the mean over all h columns and that over the prefix b (if nonempty).
The first is strictly below (g-1)/2 by coprimality, the second at most
(g-1)/2. Each reference loss is at least 1/2 by the neighboring masses
in Section 4 below. The finite polynomial F is continuous, so F<=B on
the half interval implies strictness of the integral. Theorems A and B
instead prove a strict integral bound directly.

counters.py exhausts all tagged comparison words at 1 <= n <= 11 and
2 <= g < h <= 11 with coprime gaps. Sorting the letters physically at
each gap does not use a counter formula. There were 634,911 tagged words
across 341 triples. For n >= h all 1,965,820 individual partner counts
agreed with the arc calculation. At each rank k, conditional on the tag
site, the smaller set is uniform among binom(n-1,k) choices. Hence if
T_k sums incident costs over sites and such sets, the expected inversion
count is sum_k T_k / (2n binom(n-1,k)). The program also checks the full
linear polynomial (993 coefficients). For each k, the unnormalized sum
over words is the coefficient of t^k(1-t)^(n-1-k) in nL. Expanding a^j
with a=t(1-t) contributes binom(n-1-2j,k-j) in that basis. Both sides
are multiplied by g^(h-1) to use integers. This is a finite diagnostic.

2. Second gaps two and three

For g=2, pairing within each run leaves one singleton since h is odd.
If the tag belongs to a pair, the two locations are equally likely even
for unequal runs. Its mate is then fair and independent of the others.
The rest apart from the singleton has a symmetric sum, so conditioning
on either singleton sign gives the same expectation of absolute value.
If the singleton is tagged it disappears. For an intact pair, the mass
at each of -2 and 2 is (1-mu^2)/4. Moving the missing mass from zero to
these endpoints equally increases convex expectations. The resulting
fair signs give the benchmark. No step needs m>1.

For g=3, removing complete triples preserves the initial phases of later
columns. For any marked type, select its retained representative before
partitioning the other columns. Every shortened run retains at least
three sites. The possible retained totals are 4,5 for the small cases
and 7,8,10 otherwise, since a total below seven is restored by a triple
and a multiple of three is excluded. The retained weights are m-1 all-one
vectors plus one vector doubling the long entries. Each removed triple
adds its run length in sites per column times the vector of one retained
triple in that run. This explains all four scenarios in check_g3.py.
Convolution gives the two differences in Section 3 of notes/g3.tex.
For k>=1 their ratio (3k-1)/(27k+15) lies in [0,1/9]. Summing to infinity
uses the central limit theorem and the vanishing central atom. At k=0
the imbalance vanishes directly. All these arguments allow n=h.

The original certificate checks 12,353,540 final coefficient slots.
triples.py checks its two input arrays before the final products.
For the cost polynomial, direct binomial sums subtract the true imbalance
term and insert each artificial endpoint. At every offset, 2L+1 distinct
evaluations determine each polynomial of degree at most 2L after clearing
denominators. All 4,920 evaluations agreed.

For the count table, set a=u=1 by homogeneity. Encode the three remaining
exponents (i,j,k) by ((H+1)i+j)(2H+1)+k in base 2^96. The degrees are
at most H,H,2H, so these positions are distinct. Two successive updates
of the three phase masses implement real and dummy trials. Multiplying
the success-count factors then gives a single integer per count and tag.
For either nonnegative side, the sum of coefficients is bounded by
2*72^H*3^(H-1) < 2^95, by setting all variables to one. Thus signed digits
fit in [-2^95,2^95), and adding the same bias gives unique ordinary base
digits. The conversion of the original table requires every biased digit
to fit in 12 bytes. All 8,083,944 entries matched, zeros included. The
original final products and degree elevation remain part of the proof.

3. Unequal-column linear term

The reflection F(x)=F(1-x) follows from opposite slopes in complementary
directions. Factoring the common m-1 trials on both columns gives
T=I+t(1-t) Delta to power m-1. For a mixed pair with phase difference
x=long-short, the two orders of equal tag weight sum to
(1-t)f(x)+f(x+1)+t f(x+2), with f=T^(m-1)F. Reflecting indices inside
both runs sends x to -1-x and exchanges the sums of f(x+2) and f(x).
The additional unit of long tag weight gives T H_CA inside the outer
power, including the ordered long-long terms. This is the term that
would be lost if tag columns were sampled uniformly.

The cyclic walk is symmetric decreasing in distance. Its successive
differences update with nonnegative coefficients, including the two-end
case g=2 where the multiplier is 1-4t(1-t). Peeling off centered intervals
leaves a uniform component annihilated by the zero mean. For the interval
expression m(-X+aD)+Y+aW, test the slope and the value at m=1 at both
ends of 0<=a<=1/4. These are precisely the four tests of unequal.tex.
In the original loop b=0 follows from X>=0 and b=h is an extra test.
The r=0 sum uses one center, while the Laplacian boundary uses it twice.

linear.cpp independently checks all legal remainders including zero.
For g=2 all slopes vanish exactly. For each other pair, let u=h^(-1)
modulo g. Solve 2P(z)-P(z+u)-P(z-u)=F(z) and set P(0)=0. In coordinates
iu, the first increment is sum_{i=1}^{g-1}(g-i)F(iu)/g. Subtract F(iu)
to get the next increment. Zero mean ensures cyclic consistency.
For prefix lengths b<=w, telescope twice to obtain

 H_[0,b),[0,w)(z) = P(z)+P(z+(w-b)u)-P(z+wu)-P(z-bu)-b F(z).

The last term deletes the diagonal. This formula gives all three sums
without the production running updates. For w=h use hu=1 modulo g.
The program checks 302,693 pairs and 37,984,638,985 remainder/interval
combinations. This differs from the production count by the g=2 cases.

Arithmetic. Set the binomial mode mass to M=2^66. The ratios away from
it are at most one. Each step loses less than one unit, so the total
mass error is at most h^2, including a tail stopped at zero. The signed
ratio has error at most 2h^2/M. At scale S=2^40 the slope error including
nearest rounding is at most 1/2+2h^2*S/M < 1. Centering suffix sums costs
at most 2g such units. The potential is solved exactly for these slopes,
then rounded once at scale S/2^13 if g<64 and S/2^17 otherwise. The
second difference adds at most two units, and 2g/2^13<1. Thus each
reconstructed F has error below three final units. Coarser rounding in
an exploratory run was inconclusive at (1000,3). The finer scale
resolves that loss of precision. The reconstructed vector still sums
to zero. Each H error is at most U=3h(h-1), an interval error at most
E=U min(2r+1,g-2r-1), and each summed Laplacian error at most 4U by
telescoping. These give the four explicit allowances in the program.

Mass products are below 2^87, totals at most 1000 M and the scaled
division numerator below 2^118. Centered slope numerators have absolute
value at most 2g^2 S < 2^61. The difference recurrence multiplies these
by at most g, sums over at most g sites and accumulates at most g steps,
all in signed 128 bits. Checked bounds |P|<2^46 and |F|<2^30 in final
units imply |H|<2^49. Interval sums have magnitude below 2^59, each
Laplacian sum below 2^51. Even four times a difference of two intervals
plus two Laplacian sums fits in signed 64 bits.

4. Short inputs and the fixed-gap limit

The two-chain derivation in audit/third/analytic/below.txt uses matching
of like labels in increasing order. A cut sees |floor(r/2)| crossings
at walk height r. The paired generating functions are z^2/(1-4z^2)^2
and 2z^3/(1-4z^2)^2. Extracting coefficients and summing over pairs of
columns gives strictly positive second differences on each block.
At n=mg<h, m>1, the central binomial inequality is strict after the
first step since (2m+1)^2-4m(m+1)=1. At m=1 each reference loss is at
least one minus the atom at q. This atom is maximized at q/N, where the
two adjacent ratios q/(q+1) and (N-q)/(N-q+1) sum to more than one
unless q=N-q=1. Therefore n=g is strict for h>3. There are no interior
equalities by strict convexity of the cost, and n=h is already strict.
At (2,3,2) the mean of the unaltered input is 1/2 and the benchmark is
also 1/2. These arguments prove uniqueness without a finite cutoff.

For fixed gaps, the centered Poisson equation of notes/fixed.tex has a
unique centered rational solution by irreducibility and rationality.
Differentiating one trial and restoring it leaves errors bounded by the
integrals of exp(-alpha t) and t exp(-alpha t) times b and 2n, with
alpha=4(m-1)/g^2. Thus the same limit holds for every remainder.
For pointwise branches, at n=mh the endpoint margin eta=B-F(0)>0
is fixed. With A=(h-1)(g-1), F(t)<=F(0)+Ant by a union bound. The
triangle up to eta/(An) gives D_n>=eta^2/(2A), enough on this subsequence.
The other decreasing branches have direct positive lower limits from
Theorems A and B. The main sign inequality does not require limit theory.

5. Nonlinear estimates and the two unbounded ranges

* ranges/audit.txt checks the proof of Theorems A and B. The full grid
  covered 66 pairs and 31,066 sampled lengths. The least saved slack was
  724999778843 / 2^46. A direct alternate evaluation checked all 66
  recorded minima at 5,136 quadrature nodes. The rational estimates for
  the h>=1000 argument have final margins above 0.05957 and 0.01771.
* middle/audit.txt checks 522,664 scalar configurations for 769 constants.
  Direct tag deletion at six rational points and exact interpolation
  weights give a second Fourier test. All 5,579,256 prefixes over 894
  pairs passed. The largest upper bound was -602463390363 / 2^39.
* convex/audit.txt checks the quantitative comparison for 60<=h<=1000.
  A different harmonic bound, integral estimate and rational envelope
  verify 301,068 pairs with 50,604,695 paired directions. The smallest
  certified average margin was at least 0.004230658826 at (60,37).

These margins have different normalizations. None is a global lower bound
on D_n. The overlap at h=1000 is deliberate. The proofs cover all m by
analytic bounds, interpolation or the cyclic interval reduction.
