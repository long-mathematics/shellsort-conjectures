"""Independently check both fixed thresholds for the circular comparison."""
from fractions import Fraction as F
from math import comb, factorial
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

N, P, K = 500, 2000000, 1<<17

def at(q):
    return sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(33))

pi=4*(at(2)+at(3))
lo,hi=pi-F(1,1<<64),pi
assert 8*F(1,67*2**67)<F(1,1<<64)
assert 4*hi**2/(1-(hi/150)**2)<F('39.5')
assert 12/(39*(sum(F('19.5')**i/factorial(i) for i in range(40))-1))<F(1,10**8)


def ceil(a,b):
    return (a+b-1)//b


def exponent_tables():
    # Lower e^-x by (1-x/2^22)^(2^22). Upper by the reciprocal
    # of the positive-sign polynomial. Repeated squares with 68-bit scale.
    Z=1<<68
    e=1<<22
    plus=[P]
    neg=[0]
    for k in range(1,K+1):
        v=Z-(Z*79*k)//(2*K*e)
        u=ceil(Z*K*e,K*e+39*k)
        for _ in range(22):
            v=v*v//Z
            u=ceil(u*u,Z)
        plus.append(v*P//Z)
        neg.append(ceil(u*P,Z-u))
    assert max(neg)<10**10
    return np.asarray(plus,dtype=np.int64),np.asarray(neg,dtype=np.int64)


def bounds():
    E,B=exponent_tables()
    j=np.arange(N+1,dtype=np.int64)
    v=np.multiply.outer(j,j*(2*N-j))*K
    vmin=v[:-1,:-1]//(2*N**3)
    vmax=ceil(v[1:,1:],2*N**3)
    vmin=np.concatenate((vmin,v[-1:,:-1]//(2*N**3)))
    vmax=np.concatenate((vmax,ceil(j[None,1:]*K,N)))
    return E[vmax],B[vmin]


def atom(n,k,x):
    return comb(n,k)*x**k*(1-x)**(n-k)


def slope(n,k,x):
    return abs(sum((-1 if j<k else 1)*atom(n,j,x) for j in range(n+1)))


def params(h):
    C=J=M=L=F(0)
    for q in range(1,h):
        p=F(q,h)
        x=min(p,1-p)*lo
        sine=sum((-1)**i*x**(2*i+1)/factorial(2*i+1) for i in range(8))
        C+=2*atom(h,q,p)*(sine/hi)**2
        J+=slope(h-1,q,p)
    for q in range(h):
        L+=max(slope(h-2,q,F(q+i,h)) for i in (0,1))
        if 0<q<h-1:
            M+=atom(h-3,q-1,F(q-1,h-3))*F(h-2,h-1)
    R=sum(F(abs(2*j-h),h) for j in range(1,h))
    return C,J,M,L,R


def check(h,g,linear,args,A,B):
    C,J,M,L,R=args
    r=g//h
    assert r>=3 and g>=150
    gain=int(P*C*(1-(hi/g)**2))
    loss=-int(-(P*((R+F(h-1,2)+J/2)/g+F(1,2*(r-1))+F((h-1)**2,4*g*g)))//1)
    beta=-int(-(2*P*(M+(0 if linear else L))*F(h+g,h*g))//1)
    if not linear:
        assert beta<=4*P
        beta=4*P
    assert beta<6*P and loss<2*P
    # A zero left endpoint is a singular negative estimate.
    X=gain*A-P*loss
    mask=B!=0
    X[mask]=np.maximum(X[mask],-beta*B[mask])
    s=X.sum(axis=1)
    s[-1]-=ceil(N*P*P,10**8)
    assert s.min()>0,(h,g,s.min())
    return int(s.min())


if __name__=='__main__':
    A,B=bounds()
    both=[]
    for h in range(4,49):
        p=params(h)
        both.append((check(h,501,True,p,A,B),check(h,1001,False,p,A,B),h))
    print("90 fixed-threshold checks passed on a 500-cell grid.")
    for j,threshold in enumerate((501,1001)):
        margin,h=min((row[j],row[2]) for row in both)
        print("Threshold",threshold,"minimum lower margin in units 1/(500*(2*10^6)^2), h:",margin,h)
