"""Independent integer regression checks. They are not used by the general argument."""

if not __debug__:
    raise RuntimeError("Run with Python assertions enabled")
from collections import Counter
from itertools import product
from math import gcd, ceil

total = covered = diffs = 0
for m in range(2, 19):
    for a, b in product(range(2, 6), repeat=2):
        collisions = expected = 0
        for u, v in product(range(m), repeat=2):
            freq = Counter((i * u + j * v) % m for i in range(a) for j in range(b))
            collisions += sum(x * x for x in freq.values())
            total += 1
            if gcd(u, v, m) != 1:
                continue
            covered += 1
            r = ceil(2 * m / len(freq))
            left = {i * u % m for i in range(min(2 * r * (a - 1) + 1, m))}
            right = {j * v % m for j in range(min(2 * r * (b - 1) + 1, m))}
            assert len({(x + y) % m for x in left for y in right}) == m
        for A, B in product(range(1 - a, a), range(1 - b, b)):
            diffs += 1
            expected += (a - abs(A)) * (b - abs(B)) * m * gcd(A, B, m)
        assert expected == collisions
print(
    "residue boxes:",
    total,
    "generating boxes:",
    covered,
    "weighted difference terms:",
    diffs,
)
