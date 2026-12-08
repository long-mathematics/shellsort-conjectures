"""Exact small-size tests starting from actual comparisons with a tagged key.

No calls to the proof verifiers. A word has a unique tag 1, k smaller keys
0, and n-1-k larger keys 2. Sorting these words preserves all comparisons
with the tag, even though the keys on either side have been collapsed.
"""
from fractions import Fraction
from itertools import product
from math import comb, gcd


def delta(v):
    return [v[i-1] + v[(i+1) % len(v)] - 2*x for i, x in enumerate(v)]


def linear(n, h, g, v, slopes):
    """Coefficients of n L times g^(h-1), from (1) of unequal.tex."""
    m, b = divmod(n, h)
    f = [sum(s*(g*(1 <= z <= d) - d) for d, s in enumerate(slopes, 1))
         for z in range(g)]

    def H(u, w):
        return [sum(f[(v[j]-v[i]+z) % g] for i in range(u)
                    for j in range(w) if i != j) for z in range(g)]

    aa, ca, cc = H(h, h), H(b, h), H(b, b)
    # Constant and linear terms inside T^(m-1), with a = t(1-t).
    poly = [[m*x+y for x, y in zip(aa, ca)],
            [m*x+y for x, y in zip(delta(cc), delta(ca))]]
    for _ in range(m-1):
        poly.append([0]*g)
        for j in range(len(poly)-1, 0, -1):
            poly[j] = [x+y for x, y in zip(poly[j], delta(poly[j-1]))]
    # Expand a^j after multiplying by (t+(1-t))^(n-1-2j).
    return [sum(row[0]*comb(n-1-2*j, k-j) for j, row in enumerate(poly)
                if j <= k <= n-1-j) for k in range(n)]


def check(n, h, g):
    v = [(i*pow(h, -1, g)) % g for i in range(h)]
    q = [h*d//g for d in range(1, g)]
    slopes = []
    bench = 0
    for d, cut in enumerate(q, 1):
        def weight(l, j):
            return comb(l, j)*d**j*(g-d)**(l-j)
        slopes.append(g**(h-2)-2*sum(weight(h-2, j) for j in range(cut)))
        bench += sum(abs(j-cut)*weight(h-1, j) for j in range(h))

    total, observed = [0]*n, [0]*n
    for other in product((0, 2), repeat=n-1):
        k = other.count(0)
        for tag in range(n):
            word = list(other)
            word.insert(tag, 1)
            phases = [(v[i]+word[i::h].count(0)) % g for i in range(h)]
            for gap in (h, g):
                for start in range(min(n, gap)):
                    word[start::gap] = sorted(word[start::gap])
            pos = word.index(1)
            total[k] += word[:pos].count(2) + word[pos+1:].count(0)
            if n < h:
                continue
            J = phases[tag % h]
            assert pos % g == h*J % g
            for d, cut in enumerate(q, 1):
                hits = sum(1 <= (x-J) % g <= d for x in phases)
                residue = (pos+h*d) % g
                cost = word[residue:pos:g].count(2)
                start = pos + (residue-pos) % g
                cost += word[start::g].count(0)
                assert cost == abs(hits-cut), (n, h, g, other, tag, d)
                observed[k] += slopes[d-1]*(g*hits-(h-1)*d)
    assert total == total[::-1]
    if n >= h:
        assert observed == linear(n, h, g, v, slopes), (n, h, g)

    # Conditional on k, each site and subset has the same probability.
    # Average over k and divide by two for double counting inversions.
    mean = sum(Fraction(x, 2*n*comb(n-1, k)) for k, x in enumerate(total))
    deficit = Fraction(n*bench, 2*g**(h-1)) - mean
    assert deficit >= 0, (n, h, g)
    return deficit == 0


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O. The tests use assertions.')
    cases = words = directions = coefficients = 0
    equal = []
    for h in range(3, 12):
        for g in range(2, h):
            if gcd(h, g) != 1:
                continue
            for n in range(1, 12):
                if check(n, h, g):
                    equal.append((n, h, g))
                cases += 1
                words += n*2**(n-1)
                if n >= h:
                    directions += n*2**(n-1)*(g-1)
                    coefficients += n
    assert equal == [(2, 3, 2)]
    print('All coprime 2 <= g < h <= 11, 1 <= n <= 11')
    print(cases, 'triples,', words, 'tagged words')
    print(directions, 'direction checks,', coefficients, 'linear coefficients')
    print('Equality in this sample (n,h,g):', equal)
