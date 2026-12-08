"""Integer residual bounds for the fixed-gap limit of n*psi - E I_3.

The floating-point iteration only proposes a potential. Each lower bound is
verified with Python integers against the entire finite state space.
"""
from fractions import Fraction as F
from math import comb, factorial, gcd, prod
import numpy as np


def occupancies(n, k):
    if k == 1:
        yield (n,)
        return
    for x in range(n+1):
        for tail in occupancies(n-x, k-1):
            yield (x,) + tail


def canonical(x):
    return min(x[j:]+x[:j] for j in range(len(x)))


def certificate(h, g):
    assert gcd(h, g) == 1 and h > g >= 2
    states = [x for x in occupancies(h, g) if x == canonical(x)]
    index = {x: i for i, x in enumerate(states)}
    # Coprimality makes every rotation orbit have g members.
    weights = [g*factorial(h)//prod(map(factorial, x)) for x in states]
    den = g**h
    assert sum(weights) == den
    twice_psi = sum(comb(h-1, k)*d**k*(g-d)**(h-1-k)*abs(k-h*d//g)
                    for k in range(h) for d in range(1, g))*g
    rhs, edges = [], []
    for x in states:
        outgoing = []
        total = 0
        for j, count in enumerate(x):
            if not count:
                continue
            y = list(x)
            y[j] -= 1
            y[(j+1) % g] += 1
            outgoing.append((count, index[canonical(tuple(y))]))
            arc = 0
            for d in range(1, g):
                arc += x[(j+d) % g]
                total += count * abs(arc - h*d//g)
        edges.append(outgoing)
        rhs.append(h*twice_psi - den*total)
    assert sum(w*b for w, b in zip(weights, rhs)) == 0
    # Produce a candidate via the lazy transition kernel.
    dest = np.zeros((len(states), g), dtype=int)
    mass = np.zeros_like(dest, dtype=float)
    for i, row in enumerate(edges):
        for k, (count, j) in enumerate(row):
            mass[i,k], dest[i,k] = count, j
    f = np.array([b/den for b in rhs])
    u = np.zeros(len(states))
    for it in range(10000):
        res = f + (mass*u[dest]).sum(axis=1) - h*u
        if max(abs(res)) < 1e-10:
            break
        u += res/(2*h)
    # Round to an integer vector. Only exact operations follow the conversion.
    scale = 10**11
    v = [round(float(a)*scale) for a in u]
    assert all(type(a) is int for a in v)
    err = max(abs(b*scale + den*sum(c*(v[j]-v[i]) for c, j in edges[i]))
              for i, b in enumerate(rhs))
    inv = pow(h, -1, g)
    init = [(i*inv) % g for i in range(h)]
    start = index[canonical(tuple(init.count(j) for j in range(g)))]
    center = den*v[start] - sum(w*a for w,a in zip(weights, v))
    lower = F(center - h*g**3*err, scale*den)
    upper = F(center + h*g**3*err, scale*den)
    assert lower > 0 and upper-lower < F(1,100000)
    return len(states), lower, upper


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    print('h g states lower_bound upper_bound (outward multiples of 1/100000)')
    for h in range(3, 12):
        for g in range(2, h):
            if gcd(h,g) == 1:
                size, lo, hi = certificate(h, g)
                print(h, g, size, int(lo*100000), -((-hi*100000)//1), flush=True)
