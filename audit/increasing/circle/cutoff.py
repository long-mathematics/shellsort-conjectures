"""Integer threshold certificate for the circular comparison.

Run with Python 3.10+ and NumPy, with assertions enabled.
"""
from fractions import Fraction as F
from math import comb, factorial
from functools import cache

import numpy as np

if not __debug__:
    raise RuntimeError('Enable assertions')

P = 10**6
K = 1 << 17
N = 400
PI_LO, PI_HI = F(314159265, 10**8), F(314159266, 10**8)


def atan(q, n):
    return sum(F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(n))


assert PI_LO < 16*atan(5, 10)-4*atan(239, 3)
assert PI_HI > 16*atan(5, 11)-4*atan(239, 4)
assert 4*PI_HI**2/(1-(PI_HI/150)**2) < F(79, 2)
for j in (1, 2):
    x = PI_LO*j/100
    assert 4*100**2*(x-x**3/6)**2 >= 39*j
assert sum(F(39, 2)**j/factorial(j) for j in range(30)) > 10**8


def ceil(x):
    return -(-x.numerator//x.denominator)


def loss_tables():
    """Outward lattice bounds on exp(-39.5s), 1/(exp(39s)-1)."""
    scale = 1 << 48
    power = inverse = scale
    pos, neg = [P], [0]
    for _ in range(K):
        power = power*(2*K-79)//(2*K)
        inverse = (inverse*K+K+38)//(K+39)
        pos.append(power*P//scale)
        neg.append(-(-inverse*P//(scale-inverse)))
    assert max(neg) < 10**10
    return np.array(pos, dtype=np.int64), np.array(neg, dtype=np.int64)


def cells():
    pos, neg = loss_tables()
    grid = np.arange(N+1, dtype=np.int64)
    # y in [0,1] and x=y*u. For y>=1 the last row uses x in [0,1].
    a = grid[:, None]*(grid*(2*N-grid))
    lo = a[:-1, :-1]*K//(2*N**3)
    hi = (a[1:, 1:]*K+2*N**3-1)//(2*N**3)
    lo = np.vstack((lo, grid[:-1]*(2*N-grid[:-1])*K//(2*N**2)))
    hi = np.vstack((hi, (grid[1:]*K+N-1)//N))
    return pos[hi], neg[lo]


POS, NEG = cells()


def mass(n, q, p):
    return comb(n, q)*p**q*(1-p)**(n-q)


@cache
def inputs(h):
    gain = jump = modes = F(0)
    for q in range(1, h):
        p = F(q, h)
        x = PI_LO*min(p, 1-p)
        sine = sum((-1)**i*x**(2*i+1)/factorial(2*i+1) for i in range(6))
        assert sine > 0
        gain += 2*mass(h, q, p)*sine**2/PI_HI**2
        jump += abs(1-2*sum(mass(h-1, j, p) for j in range(q)))
        if q <= h-2:
            modes += F(h-2, h-1)*mass(h-3, q-1, F(q-1, h-3))
    residual = 2*sum(abs(F(j, h)-F(1, 2)) for j in range(1, h))
    return gain, jump, modes, residual


def margin(h, g, linear):
    """Lower bound scaled by N P^2, uniform for all second gaps >= g
    when the chosen linear-term assumption is valid.
    """
    r = g//h
    assert g >= 150 and r >= 3
    gain, jump, modes, residual = inputs(h)
    C = gain*(1-(PI_HI/g)**2)
    error = (residual+F(h-1,2))/g + F(1, 2*(r-1))
    error += jump/(2*g)+F((h-1)**2, 4*g*g)
    beta = 2*(F(1, h)+F(1, g))*modes if linear else F(4)
    c, e, b = int(P*C), ceil(P*error), ceil(P*beta)
    assert 0 < c < P and 0 < e < 2*P and 0 < b < 6*P
    early = c*POS-e*P
    tail = np.where(NEG==0, -3*P*P, -b*NEG)
    bounds = np.maximum(early, tail).sum(axis=1)
    bounds[-1] -= N*P*P//10**8
    return int(bounds.min())


if __name__ == '__main__':
    print('h margin_501_to_1000 margin_above_1000')
    for h in range(4, 49):
        a, b = margin(h, 501, True), margin(h, 1001, False)
        assert min(a, b) > 0
        print(h, a, b)
