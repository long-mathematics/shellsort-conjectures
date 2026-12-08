"""Recheck scalar.tsv using the power series obtained from two derivatives."""
from functools import cache
from math import comb
from pathlib import Path
from sys import argv


@cache
def powers(n, u, q):
    """Power coefficients in y of n^n E|Bin(n,(u+y)/n)-q|."""
    p = [sum(abs(j-q)*comb(n,j)*u**j*(n-u)**(n-j) for j in range(n+1)),
         n*sum((1 if j>=q else -1)*comb(n-1,j)*u**j*(n-u)**(n-1-j)
               for j in range(n))]
    if 0<q<n:
        # d²/dy² of the loss is 2(n-1)/n times the q-1 atom on n-2 trials.
        c = 2*n*(n-1)*comb(n-2,q-1)
        d2 = [0]*(n-1)
        for i in range(q):
            for j in range(n-q):
                d2[i+j] += c*comb(q-1,i)*u**(q-1-i)*comb(n-q-1,j)*(n-u)**(n-q-1-j)*(-1)**j
        for i, a in enumerate(d2):
            v, r = divmod(a, (i+1)*(i+2))
            assert r == 0
            p.append(v)
    assert sum(p) == sum(abs(j-q)*comb(n,j)*(u+1)**j*(n-u-1)**(n-j)
                         for j in range(n+1))
    return p


@cache
def convert(N, n, u, q):
    """Unnormalised degree-N Bernstein coefficients via y=x/(1+x)."""
    a = [0]*(N+1)
    for i, v in enumerate(powers(n,u,q)):
        for j in range(N-i+1):
            a[i+j] += v*comb(N-i,j)
    return a


def verify(h, q, c):
    # Enumerate all possibilities by counts of fixed zeros and fixed ones.
    N = h-1
    count = 0
    sharp = False
    NN = N**N
    B = [comb(N,j) for j in range(N+1)]
    for zeros in range(N):
        for ones in range(N-zeros):
            n = N-zeros-ones
            if n==N:
                continue
            for b in [q-1,q]:
                u = b-ones
                if not 0<=u<n:
                    continue
                count += 1
                # Ns G = sum_{i<j}(z_i-z_j)^2 * s, s=n. Contribute pair
                # types (zero,one), (zero,free), and (one,free) separately.
                v = n-u
                w0 = n*zeros*ones+zeros*u*u+ones*v*v
                w1 = 2*(zeros*u-ones*v)
                w2 = zeros+ones
                # coefficients times N(N-1), using the falling factorial basis
                scale = N*(N-1)
                full = convert(N,N,b,q)
                sub = convert(N,n,u,q-ones)
                nn = n**n
                for j in range(N+1):
                    saving = 1000*(full[j]*nn-sub[j]*NN)*N*n*scale
                    spread = (scale*w0+j*(N-1)*w1+j*(j-1)*w2)*B[j]*nn*NN
                    assert saving >= c*spread, (h,q,n,ones,b,j)
                    if j in (0,N) and saving < (c+1)*spread:
                        sharp = True
    assert sharp, (h,q,c)
    return count


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    rows = [tuple(map(int,line.split())) for line in Path(argv[1]).read_text().splitlines()[1:]]
    assert [(h,q) for h,q,c in rows] == [(h,q) for h in range(19,60) for q in range(1,(h+1)//2)]
    total = sum(verify(h,q,c) for h,q,c in rows)
    print(len(rows), "sharp constants and", total, "configurations verified exactly")
