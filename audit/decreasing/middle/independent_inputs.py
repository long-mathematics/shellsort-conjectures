"""Produce independent dyadic data for the direct tag/sampling calculation."""
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path
from sys import argv
if not __debug__:
    raise RuntimeError("Enable Python assertions")


def atan_inv(z):
    return sum(F((-1)**i,(2*i+1)*z**(2*i+1)) for i in range(34))


# atan(1/2)+atan(1/3)=pi/4. Alternating error below 2^-68 per series.
pi0 = 4*(atan_inv(2)+atan_inv(3))
Q = 1<<47
assert 4**48 * (1<<64) < factorial(48)
for g in range(4,59):
    print(g)
    for i in range(g):
        x = 2*pi0*(i if i<=g//2 else i-g)/g
        print(*(round(Q * sum((-1)**j*x**(2*j+r)/factorial(2*j+r)
                         for j in range(24))) for r in (0,1)))

tab = {(h,q):F(c,1000) for h,q,c in (map(int,l.split()) for l in Path(argv[1]).read_text().splitlines()[1:])}
for h in range(19,60):
    n = h-1
    print(h)
    for q in range(1,n):
        c = tab[h,min(q,n-q)]
        k, l = q-1,n-q-1
        m = F((n-1)*comb(n-2,k)*k**k*l**l,n*(n-2)**(n-2))
        assert 0<c<1 and 0<m+c/n<=1
        print(round(Q*(m+c/n)),round(Q*c))
