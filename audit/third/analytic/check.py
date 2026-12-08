"""Independent audit of grid coverage, recorded minima, and reduction bounds."""
from fractions import Fraction as F
from math import gcd, sqrt, pi, floor, ceil, comb
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable Python assertions")
here=Path(__file__).resolve().parent
gpath=here.parents[1]/"ranges"
transcript=Path(sys.argv[1]) if len(sys.argv)>1 else gpath/"final.log"
log=[tuple(map(int,x.split())) for x in transcript.read_text().splitlines()[1:]]
data=iter(map(int,sys.stdin.read().split()))
P=1<<46
n=0
pairs=[(h,g) for h in range(5,19) for g in range(4,h) if gcd(h,g)==1]
assert [(r[0],r[1]) for r in log]==pairs
for h,g,J,s,last,mink,minb,minscore in log:
    hdr=[next(data) for _ in range(6)]
    assert hdr[:4]==[h,g,J,s]
    w=F(0)
    # Evaluate the benchmark by the upper-tail identity for absolute value.
    for d in range(1,g):
        q=h*d//g
        w+=F((h-1)*d,g)-q+2*sum(F((q-j)*comb(h-1,j)*d**j*(g-d)**(h-1-j),g**(h-1)) for j in range(q))
    assert hdr[4]==ceil(P*((h-1)*(g-1)-w))
    assert hdr[5]==ceil(P*(F(1,1000)+F(21,1100)*(g-1)))
    assert F(11*J,25)>=F(h*(g*g+3),120)+22
    poly=[0]*(2*J)
    for _ in range(J):
        x,weight=next(data),next(data)
        assert 0<x<P and 0<weight<P
        y=2*x-P
        a,b=1,y
        for j in range(2*J):
            poly[j]+=weight*a
            a,b=b,2*y*b-P**2*a
    err=sum(abs(F(z,P**(j+1))-(0 if j%2 else F(1,1-j*j))) for j,z in enumerate(poly))
    assert err<F(1,2**23)
    ks=[next(data) for _ in range(s)]
    K=ceil(F(2*g*g,3))
    assert ks[:K+1]==list(range(K+1))
    R=F(1,25*(h-1)*(4*g*g+1))
    assert all(b>a and (b==a+1 or F(1,a)-F(1,b)<=2*R) for a,b in zip(ks[K:],ks[K+1:]))
    assert F(1,ks[-1])<=R and last==ks[-1] and last<10**8
    assert mink in ks and 0<=minb<h and F(minscore,P)>F(1,100)
    n+=s
assert next(data,None) is None
print(len(log),"pairs,",n,"samples, coverage, exact moments, benchmark, thresholds, headers valid.")
print("Minimum logged slack",min(r[-1] for r in log)/P)
print("Coarse estimates before the refinement in Section 5 of unequal-cutoff.pdf")
for lo,hi,c in [(19,39,1),(40,99,2),(100,299,2),(300,999,2)]:
    a=sqrt(pi/32)*sqrt(1-1/lo)-sqrt(2*pi)/(4*sqrt(lo*(lo-1)))
    u=a*a-c/lo
    C=u**3/(8*a)
    Q=4 if c==1 else 1
    bound=hi*(4+Q*((3/8)*hi**1.5+1/sqrt(lo))/C)
    print("range",lo,hi,"a",a,"u",u,"C",C,"n bound",bound)
