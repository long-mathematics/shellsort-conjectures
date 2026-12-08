"""Check every moment polynomial by exact interpolation on the half interval."""
from math import gcd, comb, factorial
from functools import lru_cache
from sys import stdin

@lru_cache(None)
def weights(D):
    A=[]
    for k in range(D+1):
        a=[(-1)**(D-k)*comb(D,k)]
        for j in range(D+1):
            if j!=k:
                a=[(D-j)*x-j*y for x,y in zip([0]+a,a+[0])]
        A.append(a)
    return list(zip(*A))

@lru_cache(None)
def bench(h,g):
    N=h-1
    B=sum(comb(N,k)*d**k*(g-d)**(N-k)*abs(k-h*d//g)
          for k in range(h) for d in range(1,g))
    return B**2,g**(2*N)*(g-1)
if not __debug__: raise ArithmeticError('Keep assertions enabled')
required={(h,g,m,b) for h in range(19,64) for g in range(h//2+1,h)
          if gcd(h,g)==1 for m in (1,2,3) for b in range(h)}
count=tests=0
for row in stdin:
    h,g,m,b,*vals=map(int,row.split())
    required.remove((h,g,m,b))
    n=m*h+b
    D=3*m+2
    assert len(vals)==D+1
    B,E=bench(h,g)
    r=B*factorial(D)*n*(2*D)**D
    for l,p in enumerate(weights(D)):
        assert E*sum(x*y for x,y in zip(p,vals)) < r*comb(D,l),(h,g,m,b,l)
        tests+=1
    count+=1
assert not required
print(count,'input sizes and',tests,'strict coefficient inequalities passed.')
