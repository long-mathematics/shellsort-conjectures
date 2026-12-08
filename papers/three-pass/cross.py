if not __debug__:
    raise RuntimeError("Run with Python assertions enabled")
from math import gcd
from itertools import product


def chain_sort(keys, gap):
    x = list(keys)
    for i in range(gap):
        x[i::gap] = sorted(x[i::gap])
    return x


def check(n, u, v):
    c = gcd(u, v)
    h, g = u // c, v // c
    inv = pow(h, -1, g)
    counts = 0
    inputs = 0
    for bits in product((0, 2), repeat=n - 1):
        for tag in range(n):
            x = bits[:tag] + (1,) + bits[tag:]
            y = chain_sort(chain_sort(x, u), v)
            A = tag % c
            entry = tag // c
            s = entry % h
            Ys = x[A + s * c :: u].count(0)
            j = (s + h * Ys) % g
            i = y.index(1)
            S = y[A + j * c :: v].count(0)
            assert i == A + c * (j + g * S)
            for B in range(c):
                z = [x[B + c * k :: u].count(0) for k in range(h)]
                for l in range(g):
                    nless = sum(
                        (q + g - 1 - (l - k) * inv % g) // g for k, q in enumerate(z)
                    )
                    column = list(range(B + c * l, n, v))
                    assert nless == sum(y[q] == 0 for q in column)
                    if A == B:
                        continue
                    before = S + int(l < j or (l == j and B < A))
                    assert sum(q < i for q in column) == before
                    assert abs(before - nless) == sum(
                        (q - i) * (y[q] - 1) < 0 for q in column
                    )
                    counts += 1
            inputs += 1
    return inputs, counts


if __name__ == "__main__":
    tables, inputs, counts = 0, 0, 0
    for n in range(2, 14):
        for u in range(3, n):
            for v in range(2, u):
                if gcd(u, v) == 1 or u % v == 0:
                    continue
                a, b = check(n, u, v)
                tables += 1
                inputs += a
                counts += b
    print(
        "Tables, tagged threshold arrays, cross-column checks:", tables, inputs, counts
    )
