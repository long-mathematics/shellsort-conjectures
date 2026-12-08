"""Exact coefficient certificate for (h,g) = (5,4), (7,4). See g4.tex.
Requires Python 3 and NumPy. Polynomial arithmetic uses Python integers.
"""
from functools import lru_cache
from itertools import product
from math import comb
import numpy as np


@lru_cache(None)
def idx(h):
    # First barycentric variable suppressed by homogeneity.
    return [(a, b, c) for a, b, c in product(range(h + 1), repeat=3)
            if a + b + c <= h]


@lru_cache(None)
def table(h):
    lookup = {v: k for k, v in enumerate(idx(h + 1))}
    return [np.array([lookup[tuple(x + y for x, y in zip(v, d))]
                      for v in idx(h)])
            for d in [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]]


def sectors():
    # Entries of each vertex sum to 12.
    for a in (1, 3):
        for order in [(0, a, 4 - a, 2), (0, a, 2, 4 - a)]:
            v0, v1, v2, v3 = [
                [12 // size if j in order[:size] else 0 for j in range(4)]
                for size in (4, 1, 2, 3)]
            if order[-1] == 2:
                yield [v0, v1, v2, v3]
            else:
                w = [(x + 3 * y) // 4 for x, y in zip(v1, v3)]
                yield [v0, v1, v2, w]
                yield [v0, w, v2, v3]


def phase(vertices, offset, residues, f):
    # Coefficients for a selected set of phases, times the common denominator.
    ans = np.zeros((4, 3), dtype=object)
    for z in residues:
        for i in range(f + 1):
            r = (z - offset - i) % 4
            for j in range(3 - f):
                for k, row in enumerate(vertices):
                    ans[k, i + j] += comb(f, i) * comb(2 - f, j) * row[r]
    return ans


def multiply(P, F, level):
    # The last axis holds the degree in the success-count variable.
    out = np.zeros((len(idx(level + 1)), 2 * level + 3, level + 2), dtype=object)
    for k, indices in enumerate(table(level)):
        for r in range(3):
            if F[k, r]:
                out[indices, r:r + 2 * level + 1, :level + 1] += P * F[k, r]
    return out


def certificate(h, b, vertices):
    den = np.array([[12, 24, 12]] * 4, dtype=object)
    out = np.zeros((2, len(idx(h)), 2 * h + 1), dtype=object)
    for d in (1, 2):
        q = h * d // 4
        ref = sum(comb(h - 1, r) * d**r * (4 - d)**(h - 1 - r) * abs(r - q)
                  for r in range(h))
        cost = np.array([ref - 4**(h - 1) * abs(r - q) for r in range(h)],
                        dtype=object)
        for start in range(4):
            arc = [(start + j) % 4 for j in range(1, d + 1)]
            # Direction three uses the complement at the phase of the tag.
            tags = [start, (start + 1) % 4] if d == 1 else [start]
            coeff = np.zeros((h, len(idx(h)), 2 * h + 1), dtype=object)
            for i in range(h):
                P = np.ones((1, 1, 1), dtype=object)
                for j in range(h):
                    if j == i:
                        continue
                    F = phase(vertices, h * j, arc, 1 + (j < b))
                    level = j - int(j > i)
                    failure = multiply(P, den - F, level)
                    success = multiply(P, F, level)
                    failure[:, :, 1:] += success[:, :, :-1]
                    P = failure
                wt = phase(vertices, h * i, tags, int(i < b))
                Q = multiply(P, wt, h - 1)
                coeff[i] = Q[:, :, :h] @ cost
            out[0] += coeff.sum(axis=0)
            out[1] += coeff.sum(axis=0) + coeff[:b].sum(axis=0)
    return out


if __name__ == '__main__':
    total = 0
    for h in (5, 7):
        count = 0
        for b in range(h):
            for case, vertices in enumerate(sectors()):
                scores = certificate(h, b, vertices)
                if not all(type(x) is int and x >= 0 for x in scores.flat):
                    raise ValueError((h, b, case, min(scores.flat)))
                count += scores.size
        expected = 2 * h * 6 * comb(h + 3, 3) * (2 * h + 1)
        if count != expected:
            raise ValueError((count, expected))
        print(f'h={h}. All {count} coefficient slots passed.', flush=True)
        total += count
    print(f'All {total} coefficient slots nonnegative.')
