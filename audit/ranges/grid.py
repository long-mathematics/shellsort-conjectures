"""Generate a rational quadrature rule and a covering in reciprocal column length."""
from fractions import Fraction as F
from math import gcd, ceil, comb
from functools import lru_cache
from scipy.special import roots_legendre
import sys

P=1<<46
@lru_cache(None)
def rule(q):
    xs, ws = roots_legendre(q)
    nodes = [(round((1+float(x))*P/2), round(float(w)*P/2)) for x,w in zip(xs,ws)]
    assert all(0<x<P and 0<w<P for x,w in nodes)
    # Integer T_j(2*x/P-1) * P^j. Check every moment of the rounded rule.
    old=[1]*q
    cur=[2*x-P for x,w in nodes]
    scale=P
    diff=F()
    for j in range(2*q):
        val=F(sum(c*w for c,(x,w) in zip(old,nodes)),scale)
        diff+=abs(val-(0 if j%2 else F(1,1-j*j)))
        old,cur=cur,[2*(2*x-P)*c-P*P*b for (x,w),b,c in zip(nodes,old,cur)]
        scale*=P
    assert diff < F(1,2**23)
    # log(5/4) > .22 by alternating series through fourth order.
    return nodes

def grid(h,g):
    S=F(g*g,3)
    H=(h-1)*(g-1)*(3*S+F(1,4))
    # Charge one radius of (g-1)/100 to the approximation at each end.
    R=F(g-1,100)/H
    stop=ceil(2*S)
    for k in range(stop):
        yield k
    k=stop
    while True:
        yield k
        x=F(1,k)
        if x<=R: break
        if x<=2*R:
            nxt=ceil(1/R)
        else:
            nxt=min(ceil(1/R),max(k+1,int(1/(x-2*R))))
        assert nxt>k and (nxt==k+1 or x-F(1,nxt)<=2*R)
        k=nxt

def emit(h,g):
    assert 5<=h<=18 and 4<=g<h and gcd(h,g)==1
    S=F(g*g,3)
    A=(g-1)*(h-1)
    B=sum(F(comb(h-1,r)*d**r*(g-d)**(h-1-r)*abs(r-h*d//g),g**(h-1))
          for d in range(1,g) for r in range(h))
    q=next(q for q in range(32,169,8) if F(44*q,100)>=h*(S+1)/40+22)
    samples=list(grid(h,g))
    print(h,g,q,len(samples),ceil((A-B)*P),ceil((F(1,1000)+F(g-1,110)+F(g-1,100))*P))
    for x,w in rule(q):print(x,w)
    print(*samples)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Keep assertions enabled')
    for h in range(int(sys.argv[1]),int(sys.argv[2])+1):
        for g in range(4,h):
            if gcd(h,g)==1:emit(h,g)
