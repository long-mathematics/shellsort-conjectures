if not __debug__:
    raise RuntimeError("Run with Python assertions enabled")
from fractions import Fraction as R
from math import factorial


def d(y):
    return R(str(y))


a, b = d(3.1415), d(3.1416)
assert (
    b / 128 < d(0.396) ** 4
    and b / 64 < d(0.2216) ** 2
    and d(0.396) + d(0.2216) < d(0.618)
)
assert a / 64 > d(0.618) ** 2 / 8
assert a / 64 > d(0.47) ** 4 and d(0.8) ** 2 * a / 64 > d(0.1772) ** 2
assert d(0.874) ** 2 > 2 * d(0.618) ** 2
assert 2 * (R(1, 6) - 1 / a**2) / (b / 8) > d(0.32)
assert a**3 / 2048 > d(0.123) ** 2
assert a * a > d(9.86)
for l, r, v1, v2, B, w in [
    (0, 0.02, 2.99, 5.22, 0.45, 0.897),
    (0.02, 0.06, 2.72, 3.88, 0.37, 0.945),
    (0.06, 0.13, 2.35, 2.76, 0.30, 0.889),
]:
    l, r, v1, v2, B, w = map(d, [l, r, v1, v2, B, w])
    for j, v in [(1, v1), (2, v2)]:
        z = d(9.86) * j * j * r
        lb = 1 - 1 / sum(z**i / factorial(i) for i in range(9))
        print(j, r, "v margin", float(lb - r * v * v))
        assert lb > r * v * v
    print(
        r,
        "B margin",
        float(d(0.123) * (d(0.68) * v1 + d(0.32) * v2) - B),
        "P margin",
        float(d(0.47) * float(l) ** 0.25 + d(1.6) * B + d(0.1772) - w),
    )
    assert d(0.123) * (d(0.68) * v1 + d(0.32) * v2) > B
    assert max(R(0), w - d(1.6) * B - d(0.1772)) ** 4 <= d(0.47) ** 4 * l
    assert w > d(0.874)
log2 = 2 * (R(1, 3) + R(1, 81) + R(1, 1215))
assert 2 * (1 - log2) / a**2 < R(1, 16)
assert (d(0.68) + d(0.32) / 4) / 16 == d(0.0475)
assert a / 128 > d(0.1566) ** 2 and d(0.1566) * d(1.6) == d(0.25056)
assert d(0.13) > d(0.6) ** 4 > d(0.0475) and d(0.874) - d(0.1772) == d(0.6968)
x = d(0.6)
P = d(0.47) * x**7 - d(0.6968) * x**6 + d(0.25056) * x**4 - d(0.25056) * d(0.0475)
print("P(0.6)", P, float(P))
assert P > d(0.0012)
A, G, C = 7 * d(0.47), 6 * d(0.6968), 4 * d(0.25056)
assert A == d(3.29) and G == d(4.1808) and C == d(1.00224)
u = 2 * G / (3 * A)
m = A * u**3 - G * u**2 + C
print("Cubic minimum", m, float(m))
assert m > d(0.002)
