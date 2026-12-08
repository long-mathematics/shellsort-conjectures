"""Independent checks of the three-column coefficient certificate.

Place beside check_g3.py and run with Python 3 and NumPy. Each polynomial
evaluation is checked against a direct count using arbitrary-precision integers.
This tests the two arithmetic transformations. It supplements the full coefficient
check in check_g3.py, which is needed for the inequality at every parameter.
"""
from itertools import product
from math import comb
from random import Random

import check_g3 as g


def check_phi(H, k):
    masses = [comb(3*k, z) * 2**(3*k-z) for z in range(3*k+1)]
    imbalance = sum(masses[k+1:]) - sum(masses[:k])
    atom = masses[k]
    assert -atom <= 9*imbalance <= 0
    offset = min(k, H)
    phi = g.phi(H, offset)
    L = max(H//3, H-1-H//3) - 1
    assert all(type(i) is int for i in phi.flat)
    den = 9
    for j in range(L):
        den *= (2*k+j+1)*(2*k+2*j+2)
    for s in range(H):
        vals = [sum(c*(k-offset)**a for a, c in enumerate(phi[s, i]))
                for i in (0, 1)]
        # Interpolate linearly at the true imbalance/atom, then clear atom.
        estimate = vals[1]*(atom+9*imbalance) - vals[0]*(9*imbalance)
        direct = den * sum(mass * (abs(z-k+s-H//3)-abs(z-k))
                           for z, mass in enumerate(masses))
        assert estimate == direct, (H, k, s)
    return H


def check_pref(H, b, A, rng):
    mat = g.pref(H, b, A)
    assert all(type(i) is int for i in mat.flat)
    B, C, V = (rng.randrange(1, 8) for _ in range(3))
    D = 6*(1+B+C)*(1+V)**2

    def dist(k, tag):
        # Iterate individual Bernoulli additions on the three cyclic phases.
        p = [2 + 6*B*(j == 0) + 3*C*(j != A) for j in range(3)]
        f = 1 + (k < b) - (k == tag)
        for _ in range(f):
            p = [p[z] + V*p[(z-1) % 3] for z in range(3)]
        return [p[(z-k*H) % 3]*(1+V)**(2-f) for z in range(3)]

    weights = [B**x * C**y * V**z
               for x, y, z in product(range(H+1), range(H+1), range(2*H+1))]
    for i in range(H):
        full = [0]*H
        prob = [dist(j, i) for j in range(H)]
        for z in range(3):
            for flags in product((0, 1), repeat=H-1):
                it = iter(flags)
                count = prob[i][z] + prob[i][(z-1) % 3]
                for j in range(H):
                    if j == i:
                        continue
                    r = prob[j][z]
                    count *= r if next(it) else D-r
                full[sum(flags)] += count
        assert sum(full) == 2*D**H
        for s in range(H):
            estimate = sum(w*c for w, c in zip(weights, mat[i, :, s]))
            direct = sum(full)*comb(H-1, s)*2**(H-1-s) - 3**(H-1)*full[s]
            assert estimate == direct, (H, b, A, i, s)
    return H*H


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O so all arithmetic assertions are checked.')
    sizes = (4, 5, 7, 8, 10)
    rng = Random(1234)
    costs = sum(check_phi(H, k) for H in sizes for k in range(30))
    comparisons = sum(check_pref(H, b, A, rng) for H in sizes
                      for b, A in [(0, 1), (H//2, 2), (H, 2)])
    print(f'Passed {costs} cleared cost checks against direct binomial sums.')
    print(f'Passed {comparisons} tag-count checks in 15 parameter cases against direct bit-pattern enumeration.')
