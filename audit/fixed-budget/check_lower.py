"""Exact recurrence audit with direct subset replay, Python 3.10+."""

if not __debug__:
    raise RuntimeError("Run with Python assertions enabled")
from fractions import Fraction as F
from itertools import combinations
from math import cos, pi


def active(p, a):
    """Select one supporting affine α−βa per x_j via suffix sums."""
    lines = []
    for j in range(p):
        opts = [(F(1), F(1))]
        s = t = F(0)
        for k, (u, v) in enumerate(reversed(lines), 1):
            s += u
            t += v
            if k >= 2:
                opts.append((s / (k - 1), 1 + t / (k - 1)))
        lines.append(min(opts, key=lambda line: (line[0] - line[1] * a, line[1])))
    return lines


def root(p):
    # x_p is a minimum of finitely many affine functions of negative slope.
    # Starting to the right, each supporting line's zero gives a new upper
    # bound on the root. A line with a strictly negative value cannot recur.
    a = F(1)
    while True:
        lines = active(p, a)
        u, v = lines[-1]
        assert u > 0 and v >= 1 and u / v <= a
        if u / v == a:
            return a, [u - v * a for u, v in lines]
        a = u / v


def subset_replay(p, a):
    x = []
    e = F(1)
    for j in range(1, p + 1):
        x.append(e - a)
        e = min(
            [F(1)]
            + [sum(S) / (k - 1) for k in range(2, j + 1) for S in combinations(x, k)]
        )
        if j < p and e < 1:
            assert sum(max(0, e - w) for w in x) == e > x[-1]
    return x


def audit():
    table = [
        (1, 1, [0]),
        (1, 1, [0, 0]),
        (2, 3, [1, 1, 0]),
        (4, 7, [3, 3, 2, 0]),
        (12, 23, [11, 11, 10, 4, 0]),
        (9, 19, [10, 10, 10, 6, 3, 0]),
    ]
    last = F(2)
    for p in range(1, 41):
        a, x = root(p)
        assert F(0) < a <= last and (p <= 2 or a < last)
        last = a
        assert x[-1] == 0 and x == sorted(x, reverse=True)
        assert p <= 2 or x[-2] > 0
        assert (1 / a) ** 2 <= p and (p < 7 or (1 / a + 2) ** 2 >= p + 3)
        if p <= len(table):
            u, v, coords = table[p - 1]
            assert a == F(u, v) and x == [F(w, v) for w in coords]
        if p <= 12:
            assert x == subset_replay(p, a)
            print(p, a, " ".join(map(str, x)))
    print(
        "All reported roots, all subsets through p=12, interval bounds and ordering through p=40 checked."
    )


def waves():
    # Floating-point smoke test only, no numerical step enters the proof.
    count = 0
    for q in range(2, 49):
        for k in range(1, q):
            c = [cos(2 * pi * ((i * k) % q) / q) for i in range(q)]
            for Q in (q, q + 0.5):
                best = 0
                for s in [1, -1]:
                    scores = [i + s * 2 * Q * c[i] for i in range(q)]
                    for h in range(1, q):
                        d = min((k * h) % q, (-k * h) % q)
                        if 8 * pi * Q * d <= h * q:
                            assert all(scores[i + h] > scores[i] for i in range(q - h))
                    best = max(
                        best,
                        sum(scores[i] > scores[j] for j in range(q) for i in range(j)),
                    )
                assert 64 * best >= 3 * q * q
                count += 1
    print(count, "finite cosine checks including q even and k=q/2")


if __name__ == "__main__":
    audit()
    waves()
