"""Prepare fixed-point inputs from this small table and the original scalar table."""
from fractions import Fraction as Q
from math import comb, factorial, gcd
from functools import cache
import sys
from pathlib import Path
S=1<<39
R=1<<80
def atan(n,k):
    return sum(Q((-1)**i,(2*i+1)*n**(2*i+1)) for i in range(k+1))
pi=16*atan(5,24)-4*atan(239,24)
assert 16*atan(5,23)-4*atan(239,24)>pi-Q(1,2**100)
assert 16*atan(5,24)-4*atan(239,23)<pi+Q(1,2**100)
assert 3<pi<4
def expi(i,g):
    x=Q(round((1<<120)*2*pi*(i if 2*i<=g else i-g)/g),1<<120)
    assert 4**50*2**90<factorial(50)
    return tuple(round(R*sum((-1)**j*x**(2*j+b)/factorial(2*j+b)
                             for j in range(25))) for b in (0,1))
def coeff(h,d,g):
    d=min(d,g-d); q=h*d//g
    N=h-1
    q=min(q,N-q)
    if q==0:return 0,0  # absolute loss is affine on the support
    k=q-1
    M=Q((N-1)*comb(N-2,k)*k**k*(N-2-k)**(N-2-k),N*(N-2)**(N-2))
    if q==1:
        # Decreasing curvature gives the sharp secant remainder at mean zero.
        p=Q(d,g)
        M=2*(1-(1-p)**N-N*p*(1-p)**(N-1))/(N*p)**2
    # The four quadratic tests in the proof justify the exceptional choice.
    c=Q(1,5) if (h,g)==(4,7) else Q(tab[h,q],1000)
    assert 0<c<=1 and M+c/N<=1
    return round((M+c/N)*R),round(c*R)

def run(h,g):
    print(h,g)
    for z in roots(g):
        print(*(round(Q(x*S,R)) for x in z))
    for d in range(1,g):
        q=h*d//g
        slope=1-2*Q(sum(comb(h-2,j)*d**j*(g-d)**(h-2-j) for j in range(q)),g**(h-2))
        A,C=coeff(h,d,g)
        print(round(S*slope),round(Q(S*A,R)),round(Q(S*C,R)))

@cache
def roots(g):
    return [expi(i,g) for i in range(g)]

if __name__=="__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    tab={}
    for table in (Path(__file__).with_name("small.tsv"),Path(sys.argv[5])):
        rows=table.read_text().splitlines()
        tab.update({(h,q):c for h,q,c in (map(int,s.split()) for s in rows[1:])})
    lo,hi,gl,gu=map(int,sys.argv[1:5])
    for h in range(lo,hi+1):
        for g in range(max(h+1,gl),gu+1):
            if gcd(h,g)==1:run(h,g)
