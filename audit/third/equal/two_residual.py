"""Independent direct check of the two-column formulas, using rational laws."""
from fractions import Fraction as F
from math import comb


def binomial(n, t):
    return [comb(n, j)*t**j*(1-t)**(n-j) for j in range(n+1)]


def check(g, m, t):
    u = (g+1)//2
    laws = {n: binomial(n, t) for n in (m-1, m, m+1)}
    def shifts(offset, left, right):
        z = [F()] * g
        for i, x in enumerate(laws[left]):
            for j, y in enumerate(laws[right]):
                z[(offset+i-j) % g] += x*y
        return z
    L = shifts(u, m, m)
    S = shifts(-u, m+1, m-1)
    Z = shifts(u, m-1, m-1)
    a = t*(1-t)
    tau = (m+2*a)/(2*(2*m+1))
    for d in range(1, u):
        p = F(d, g)
        def paired(z, step=0):
            return sum(z[(j-step) % g] for j in range(1-d, d+1))/2
        wL, wS = paired(L), paired(S)
        w = ((m+1)*wL+m*wS)/(2*m+1)
        A0, A1 = paired(Z), paired(Z, 1)
        assert A1 == paired(Z, -1) and A1 >= A0
        assert wL == (1-2*a)*A0 + 2*a*A1
        assert wS == 2*a*A0 + (1-2*a)*A1
        assert w == (1-2*tau)*A0 + 2*tau*A1
        # Compute the mixed coefficient by averaging over every translated arc.
        def probability(length, offset, j):
            return sum((v for i, v in enumerate(laws[length])
                        if 1 <= (offset+i-j) % g <= d), F())
        y = sum(probability(m+1,0,j)*probability(m,u,j) for j in range(g))/g
        assert y == sum((2*d-2*j+1)*L[j] for j in range(1,d+1))/g
        assert y <= p*wL <= p*w <= p*p
        assert w*w-2*p*w+y <= 0
    return u-1


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    grid = [F(0), F(1,17), F(1,3), F(1,2), F(4,5), F(1)]
    count = sum(check(g, m, t) for g in range(3,24,2)
                for m in [1,2,3,5,10] for t in grid)
    print(count, 'exact paired-direction checks passed.')
