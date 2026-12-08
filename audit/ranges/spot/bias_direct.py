"""Exact independent spot checks for identity (1) of the linear-term note.

The two sides are polynomials of degree at most 2m+1. Compare 2m+2 points.
No imports from the certificate, no floating-point arithmetic.
"""
from math import comb, gcd


def kernel(h, g):
    # Work in raw site residues. Sum forward differences of the absolute
    # value directly, avoiding the cumulative-binomial formula for s_d.
    coeff = [0] * g
    arc = set()
    for d in range(1, g):
        q = h * d // g
        arc.add(h*d % g)
        slope = sum(comb(h-2, j) * d**j * (g-d)**(h-2-j)
                    * (abs(j+1-q) - abs(j-q)) for j in range(h-1))
        for x in range(g):
            coeff[x] += slope * (g * (x in arc) - d)
    assert sum(coeff) == 0
    return coeff


def aggregates(h, g, b, coeff):
    def total(left, right):
        return [sum(coeff[(j-i+h*z) % g] for i in range(left)
                    for j in range(right) if i != j) for z in range(g)]
    return total(h, h), total(b, b), total(b, h)


def laplace(f):
    return [f[i-1] + f[(i + 1) % len(f)] - 2*v for i, v in enumerate(f)]


def check_intervals(h, g, b, aa, cc, ca):
    # Sum actual discrete second differences, without telescoping or
    # incremental prefix updates. Scale at both a=0 and a=1/4 by four.
    dcc, dca = laplace(cc), laplace(ca)
    for r in range(g//2):
        for endpoint in (0, 1):
            slope = sum(4*aa[z] + endpoint*dcc[z] for z in range(-r, r+1))
            intercept = sum(4*ca[z] + endpoint*dca[z] for z in range(-r, r+1))
            assert slope <= 0 and slope + intercept <= 0, (h, g, b, r)
    return 4*(g//2)


def check_identity(h, g, b, m, coeff, aa, cc, ca):
    lengths = [m + (i < b) for i in range(h)]
    den = 2*m + 1
    for num in range(den+1):
        # Numerators of the laws of all possible column lengths.
        laws = {j: [comb(j, x) * num**x * (den-num)**(j-x) for x in range(j+1)]
                for j in (m-1, m, m+1)}
        # Sum all ordered pairs directly. The tag has one fewer trial.
        lhs = 0
        for i, left in enumerate(lengths):
            for j, right in enumerate(lengths):
                if i == j:
                    continue
                weight = left * den**(2*m + 1 - (left - 1 + right))
                lhs += weight * sum(u*v*coeff[(j-i+h*(y-x)) % g]
                                    for x, u in enumerate(laws[left-1])
                                    for y, v in enumerate(laws[right]))
        # Right side of (1) at scale den^(2m+1).
        a = num*(den-num)
        f = [den**2*(m*u + v) + a*(m*w + z) for u, v, w, z in
             zip(aa, ca, laplace(cc), laplace(ca))]
        for _ in range(m-1):
            f = [den**2*v + a*w for v, w in zip(f, laplace(f))]
        assert lhs == den*f[0] and lhs <= 0, (h, g, b, m, num)
    return den + 1


def main():
    pairs = intervals = polynomials = values = 0
    for h in range(3, 13):
        for g in range(2, h):
            if gcd(h, g) != 1:
                continue
            pairs += 1
            coeff = kernel(h, g)
            for b in range(h):
                aa, cc, ca = aggregates(h, g, b, coeff)
                intervals += check_intervals(h, g, b, aa, cc, ca)
                for m in range(1, 5):
                    values += check_identity(h, g, b, m, coeff, aa, cc, ca)
                    polynomials += 1
    print(f"{pairs} coprime pairs with 2 <= g < h <= 12")
    print(f"{intervals} sign checks from direct interval sums")
    print(f"{polynomials} polynomial identities at {values} exact rational points")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Keep assertions enabled")
    main()
