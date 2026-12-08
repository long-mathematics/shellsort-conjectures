"""Alternative numerical certificate for the sparse-cycle dispersion test."""
from math import comb, isqrt, factorial
from pathlib import Path
import sys
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")
P = 10**6
# pi^2 between 9.8695 and 9.8697, from the stated bounds on pi.
assert 314159**2 > 98695*10**6 and 314160**2 < 98697*10**6

def sine(j,g):
    # sin(pi*x)/pi = x sinc(pi*x); sinc is decreasing. Insert the
    # upper bound on pi^2 in the degree-ten lower Taylor polynomial.
    a,b=98697*j*j,10**4*g*g
    y=39916800*b**5-a*(6652800*b**4-a*(332640*b**3-a*(7920*b**2-a*(110*b-a))))
    assert y>=0
    return 2*P*(j*y)**2//(g*factorial(11)*b**5)**2


def integral(i):
    # Floor V* to multiples of 1/16, use 96 right rectangles.
    # Lower exp(-x) by (1-x/1024)^1024 with downward rounding.
    scale=10**12
    result=0
    for j in range(96):
        a,b=4*96*16, 2*i*j-3*96*16
        if a>=2*b: continue
        x=scale-(scale*a+1024*b-1)//(1024*b)
        for _ in range(10): x=x*x//scale
        result+=x
    return result*P//(96*scale)


def row(h,q):
    if q==0: return (0,0,P,0)
    n=h-3
    k=q-1
    l=n-k
    if h<68:
        c=table[h,q]*1000
    else:
        V=16*k*(h-1-k)//(h-1)
        c=isqrt(gains[V]**2*4*10**5*n//(2*314160*(4*k*l+n)))
    if h<=140:
        M=(P*(n+1)*comb(n,k)*k**k*l**l)//((n+2)*n**n)+1
        den=h**(h-2)
        def slope(p):
            # Generate the lower-tail integer masses by adjacent ratios.
            term=(h-p)**(h-2)
            tot=term
            for j in range(1,q):
                term,rem=divmod(term*(h-1-j)*p,j*(h-p))
                assert rem==0
                tot+=term
            return den-2*tot
        low,high=slope(q),slope(q+1)
        A=P*max(abs(low),abs(high))//den+1
        B=P*max(0,-low)//den+1
    else:
        M=P if k==0 else isqrt(P**2*10**5*n//(2*314159*k*l))+1
        A=B=min(P,1+isqrt(2*h*P**2//(q*(h-q))))
    return c,M,A,B


def score(h,q,energy,V,large):
    c,M,A,B=np.moveaxis(weights[h,q],-1,0)
    # V is an upper bound on P xi^2.
    target=(h+34)*P*V//h+1
    root=np.sqrt(target).astype(np.int64)+1
    assert np.all(root*root>=target)
    D=(root+722000)**2//P+1
    R=np.maximum(0,h*energy-2590000-D//(h-1)-1)
    out=c*R-M*D
    if large:
        out-=800000*B+A*((P*27+9000*h)*min(P//2,3000*h)//(h*P)+1)
    return out


table={}
for path in sys.argv[1:]:
    for line in Path(path).read_text().splitlines()[1:]:
        h,q,c=map(int,line.split())
        table[h,q]=c

gains=[integral(i) for i in range(4001)]
weights=np.zeros((1000,500,4),dtype=np.int64)
for h in range(49,1000):
    weights[h,:(h+1)//2]=[row(h,q) for q in range((h+1)//2)]
assert 0<=weights.min()<=weights.max()<=P+1
finite=[]
infinite=[]
pairs=0
for g in range(49,1001):
    d=np.arange(g//2+1,dtype=np.int64)
    energy=np.array([sine(int(j),g) for j in d],dtype=np.int64)
    if g<=999:
        h=g
        cells=np.arange(h)
        q=np.minimum(cells,h-1-cells)
        u=min(P//2,3000*h)
        z=score(h,q,energy[q],u*u//P+1,True)
        total=int(z.sum())
        assert total>0
        low=(1000//h)*total+sum(int(x) for x in z if x<0)
        assert low>0
        infinite.append((low//((1000//h)*h),h))
    if g==49: continue
    h=np.arange(49,g,dtype=np.int64)
    h=h[np.gcd(h,g)==1,None]
    d=d[None,1:]
    q,r=np.divmod(h*d,g)
    V=P*r*(g-r)//(g*g)+1
    values=score(h,q,energy[None,1:],V,False)
    # Check every paired direction for every pair, with no cell binning.
    sums=(values*(2-(2*d==g))).sum(axis=1)
    assert sums.min()>0
    i=sums.argmin()
    finite.append((int(sums[i])//(g-1),int(h[i,0]),g))
    pairs+=h.size
assert pairs==275474
print('Pairs, minimum per direction in 10^-12 units, h, g',pairs,*min(finite))
print('Infinite rows, minimum cell margin in 10^-12 units, h',len(infinite),*min(infinite))
