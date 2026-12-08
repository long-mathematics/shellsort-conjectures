"""Rational proof of a squared bound on the two disjoint arc biases."""
from fractions import Fraction as F
from functools import lru_cache
from math import factorial
P=10**8
pi0,pi1=F(3141592653,10**9),F(3141592654,10**9)
@lru_cache(None)
def sine(j,g):
    j%=g
    j=min(j,g-j)
    x=pi0*j/g
    a=sum((-1)**i*x**(2*i+1)/factorial(2*i+1) for i in range(8))
    x=pi0*j/g
    b=sum((-1)**i*x**(2*i+1)/factorial(2*i+1) for i in range(9))+(pi1-pi0)*j/g
    return F(int(a*P),P),F(int(b*P)+1,P)
def root(r):
    a,b=0,P
    while b>a+1:
        m=(a+b)//2
        if m**32*r.denominator>=P**32*r.numerator:b=m
        else:a=m
    return b
def up(u):
    return -((-u.numerator*P)//u.denominator)
def power(x,k):
    p=P
    while k:
        if k%2:p=(p*x+P-1)//P
        x=(x*x+P-1)//P
        k//=2
    return p
def check(g):
    # g=0 means every g>=32. Include 1..64 and use an explicit tail.
    b=F(52 if g==0 or g>=15 else 63,100)
    intervals=range(500) if not g else range(1,g//2+1)
    w=[]
    for j in range(1,65 if not g else g//2+1):
        if g:
            de=g*sine(j,g)[0]
            R=(sine(j,g)[0]/sine(1,g)[1])**2
        else:
            de=32*sine(j,32)[0] if j<=16 else 2*j
            R=(de/pi1)**2
        w.append((de,max(0,int(16*R)-16)))
    mx=-1
    for i in intervals:
        p=F(i,g or 1000)
        y=(F(1,2)-p*(1-p))/b
        t=root(y)
        h=1 if not g else 0
        for j,(de,k) in enumerate(w,1):
            a=sine(i*j,g or 1000)[1]
            if not g:a=min(F(1),a+pi1*j/1000)
            n=1 if j*2==g else 2
            h+=(n*up(a/de)*power(t,k)+P-1)//P
        if h>mx:mx=h
        assert h*h<=P*P*b,(g,i,h/P,b)
    print(g,mx,'in units of 10^-8')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for g in [*range(4,32),0]:check(g)
