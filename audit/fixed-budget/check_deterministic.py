"""Exact small examples of the polynomial construction. Python 3.10+."""

if not __debug__:
    raise RuntimeError("Run with Python assertions enabled")
from fractions import Fraction as Q
from itertools import combinations
from math import comb, prod, gcd
from random import Random
import sys

rng = Random(4411)
# Each row specifies a scaled recurrence root and the initial scale.
rows = [(2, 3), (4, 7), (12, 23), (9, 19), (108, 250), (12, 30)]


def dimensions(p, A, N):
    d = []
    E = N
    for j in range(1, p + 1):
        d.append(E - A)
        if j == p:
            break
        E = min(
            [Q(N)]
            + [Q(sum(S), k - 1) for k in range(2, j + 1) for S in combinations(d, k)]
        )
        assert E.denominator == 1
        E = int(E)
        if E == N:
            continue
        assert E > d[-1] > 0
        J = [i for i in range(j) if d[i] < E]
        assert sum(E - d[i] for i in J) == E
        yield j, E, d[:], J
    assert d[-1] == 0


def inverse(M):
    n = len(M)
    A = [[Q(x) for x in row] + [Q(i == j) for j in range(n)] for i, row in enumerate(M)]
    det = Q(1)
    for j in range(n):
        k = next(i for i in range(j, n) if A[i][j])
        if k != j:
            A[j], A[k] = A[k], A[j]
            det = -det
        x = A[j][j]
        det *= x
        A[j] = [y / x for y in A[j]]
        for i in range(n):
            if i != j and (x := A[i][j]):
                A[i] = [a - x * b for a, b in zip(A[i], A[j])]
    assert det and det.denominator == 1
    Delta = abs(int(det))
    B = [[v * Delta for v in row[n:]] for row in A]
    assert all(a.denominator == 1 for row in B for a in row)
    return Delta, [[int(a) for a in row] for row in B]


paper = "--paper" in sys.argv


def determinant(p, D, d, J):
    # Absolute determinant from the confluent Vandermonde formula, an
    # independent check of the matrix inverse. Here c_i-c_k = k-i.
    w = {i: D - d[i] for i in J}
    top = prod(comb(D - 1, r) for r in range(D))
    top *= prod((k - i) ** (w[i] * w[k]) for i, k in combinations(J, 2))
    bottom = prod(comb(D - 1, r) for i in J for r in range(w[i]))
    quotient, remainder = divmod(top, bottom)
    assert not remainder and quotient > 0
    return quotient


cases = tests = 0
for p, (A, N) in enumerate(rows, 3):
    primes = [v for v in range(2, 1 + max(p, N)) if all(v % d for d in range(2, v))]
    if paper:
        M_product = prod(determinant(p, D, d, J) for j, D, d, J in dimensions(p, A, N))
        # Take n = (t-1)^N+1. The least multiple of M_product
        # at least the positive Nth root of n is exactly t.
        t = M_product * (p + 1) ** N
        n = (t - 1) ** N + 1
        assert (t - M_product) ** N < n <= t**N
    else:
        t = prod(primes)
    for j, D, d, J in dimensions(p, A, N):
        if p == 7:
            continue  # dimensions up to 250, omit large inversions
        h = [(1 + (p - i - 1) * t) ** r for i, r in enumerate(d)]
        assert all(g > k > 1 for g, k in zip(h, h[1:]))
        cols = [(i, s) for i in J for s in range(D - d[i])]
        M = [
            [
                comb(d[i], r - s) * (p - i - 1) ** (r - s) if 0 <= r - s <= d[i] else 0
                for i, s in cols
            ]
            for r in range(D)
        ]
        Delta, adj = inverse(M)
        assert Delta == determinant(p, D, d, J)
        if paper:
            assert t % Delta == 0 and h[0] < n and (h[-1] - 1) % Delta == 0
            assert all(n**r <= v**N for v, r in zip(h, d))
        for u in range(D):
            for v in range(D):
                assert sum(M[u][w] * adj[w][v] for w in range(D)) == Delta * (u == v)
        m = h[-1]
        f = Delta
        for ell in primes:
            while f % ell == 0:
                f //= ell
        assert f == 1 and gcd(m, Delta) == 1 and m < t**D
        C = 2 * max(sum(abs(v) for v in row) for row in adj)
        shifts = {i: C * t ** (D - d[i]) for i in J}
        translate = sum(shifts[i] * h[i] for i in J)
        for target in (
            list(range(min(20, m)))
            + [m // 2, m - 1]
            + [rng.randrange(m) for _ in range(30)]
        ):
            v = (target - translate) % m
            r = v % Delta if paper else v * pow(m, -1, Delta) % Delta
            u, rem = divmod(v - r * m, Delta)
            assert not rem and abs(u) < t**D
            coeff = [(1 if u >= 0 else -1) * (abs(u) // t**k % t) for k in range(D)]
            b = {i: 0 for i in J}
            for row, (i, s) in zip(adj, cols):
                b[i] += sum(a * y for a, y in zip(row, coeff)) * t**s
            assert sum(b[i] * h[i] for i in J) == Delta * u
            assert all(abs(b[i]) <= shifts[i] for i in J)
            R = sum((b[i] + shifts[i]) * h[i] for i in J)
            assert R >= 0 and R % m == target and R <= 2 * translate
            tests += 1
        cases += 1
        print("p", p, "j", j, "D", D, "delta", Delta, "t", t)
print("prefixes", cases, "target residue tests", tests)
for t in range(2, 42, 2):
    assert gcd(t**3 + t, t**3 + 1) == 1
    assert (
        len(
            {
                (a * (t**3 + t) + b * (t**3 + 1)) % t**2
                for a in range(t)
                for b in range(t)
            }
        )
        == t**2
    )
print("checked four-pass concrete example at all even t from 2 to 40")
