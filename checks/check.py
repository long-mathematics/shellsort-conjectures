"""Exact regression checks. Run python3 check.py [largest n] [brute-force limit].
No floating-point quadrature or simulation. Python 3.10+.
"""
from math import gcd, comb, factorial
from fractions import Fraction
from itertools import permutations
from collections import defaultdict
from sys import argv

def psi(h,g):
    return sum((Fraction(sum(comb(h-1,k)*d**k*(g-d)**(h-1-k)*abs(k-h*d//g)
                         for k in range(h)),2*g**(h-1)) for d in range(1,g)),Fraction())

def direct(n,h,g):
    total=0
    for a in permutations(range(n)):
        x=list(a)
        for gap in (h,g):
            for k in range(gap): x[k::gap]=sorted(x[k::gap])
        total+=sum(x[i]>x[j] for j in range(n) for i in range(j))
    return Fraction(total,factorial(n))

def exact(n,h,g):
    # Tag a key in column r. Any particular set of s smaller keys has probability
    # s!(n-1-s)!/n!. Group sets by (size, number of other counters in the arc).
    M=[len(range(i,n,h)) for i in range(h)]
    w=[factorial(i)*factorial(n-1-i) for i in range(n)]
    tot=0
    for j in range(g):
        arc=set()
        for d in range(1,g):
            arc.add((j+d*h)%g)
            q=h*d//g
            # Polynomials in two variables encoded as one integer. Each coefficient
            # has n+2 bits and the exponent s+n*Q uniquely encodes (s,Q).
            bits=n+2
            factors=[sum(comb(m,y)<<(bits*(y+n*int((k+h*y)%g in arc))) for y in range(m+1))
                     for k,m in enumerate(M)]
            from math import prod
            full=prod(factors)
            for r,m in enumerate(M):
                mark=sum(comb(m-1,y)<<(bits*y) for y in range(m) if (r+h*y)%g==j)
                if not mark: continue
                z=full//factors[r]*mark
                mask=(1<<bits)-1
                a=0
                while z:
                    shift=((z&-z).bit_length()-1)//bits
                    z>>=shift*bits
                    a+=shift
                    count=z&mask
                    tot+=m*count*w[a%n]*abs(a//n-q)
                    z>>=bits
                    a+=1
    return Fraction(tot,2*factorial(n))

if __name__=="__main__":
    end=int(argv[1]) if len(argv)>1 else 20
    brute=int(argv[2]) if len(argv)>2 else 8
    cases=directs=0
    for n in range(4,end+1):
        for h in range(3,n):
            for g in range(2,h):
                if gcd(h,g)!=1: continue
                result=exact(n,h,g)
                if n<=brute:
                    assert result==direct(n,h,g),(n,h,g,result)
                    directs+=1
                bound=n*psi(h,g)
                assert result<=bound,(n,h,g,result,bound)
                cases+=1
        print('Through n =',n,':',cases,'exact sign checks,',directs,'direct permutation checks.',flush=True)
