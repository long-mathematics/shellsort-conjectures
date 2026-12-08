"""Exhaustively check the finite comparison in Proposition 3, using integer counts.

Requires NumPy. The proof in yu.tex does not depend on these checks.
"""
from itertools import permutations, combinations
from math import gcd, lcm, factorial
import numpy as np


def subsets(gaps):
    return (v for size in range(len(gaps) + 1) for v in combinations(gaps, size))


def sort_gap(a, gap):
    a = a.copy()
    for j in range(gap):
        a[:, j::gap].sort(axis=1)
    return a


def inversions(a, gap):
    n = a.shape[1]
    return sum(int((a[:, :-s] > a[:, s:]).sum()) for s in range(gap, n, gap))


def check(n):
    inputs = np.asarray(list(permutations(range(n))), dtype=np.int16)
    tests = 0
    for d in range(2, n + 1):
        y = sort_gap(inputs, d)
        for h in range(1, n):
            e, ell = gcd(d, h), lcm(d, h)
            b = h // e
            base = inversions(y, e)
            for prefix in subsets([j for j in range(n - 1, h, -1) if j % d == 0]):
                z = inputs
                for k in prefix:
                    z = sort_gap(z, k)
                assert b * (inversions(z, h) - inversions(z, ell)
                            + n * (d // e - 1) * factorial(n)) >= base
                # Check stochastic ordering of each residue class.
                for t in range(1, n):
                    counts = (z < t).sum(axis=0)
                    assert np.all(counts[:-d] >= counts[d:])
                tests += 1
    return tests


if __name__ == '__main__':
    total = cases = 0
    for n in range(2, 9):
        cnt = check(n)
        print(f'n={n}   {cnt} cases over {factorial(n)} permutations each')
        cases += cnt
        total += cnt * factorial(n)
    print(f'All {cases} cases passed ({total} permutation and case pairs).')
