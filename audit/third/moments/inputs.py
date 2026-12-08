"""Prepare rigorous fixed-point Fourier inputs. Read scalar.tsv in this directory."""
from fractions import Fraction as Q
from math import comb, factorial, gcd
from functools import cache
import sys
from pathlib import Path
S=1<<38
R=1<<80
def atan(n,k):
    return sum(Q((-1)**i,(2*i+1)*n**(2*i+1)) for i in range(k+1))
pi=16*atan(5,24)-4*atan(239,24)
assert 16*atan(5,23)-4*atan(239,24)>pi-Q(1,2**100)
assert 16*atan(5,24)-4*atan(239,23)<pi+Q(1,2**100)
assert 3<pi<4
def expi(i,g):
    x=2*pi*(i if 2*i<=g else i-g)/g
    assert 4**50*2**90<factorial(50)
    return tuple(round(R*sum((-1)**j*x**(2*j+b)/factorial(2*j+b)
                             for j in range(25))) for b in (0,1))
def coeff(h,q):
    N=h-1
    q=min(q,N-q)
    if q==0:return 0,0  # absolute loss is affine on the support
    k=q-1
    M=Q((N-1)*comb(N-2,k)*k**k*(N-2-k)**(N-2-k),N*(N-2)**(N-2))
    c=Q(tab[h,q],1000)
    assert 0<c<=1 and M+c/N<=1
    return round((M+c/N)*R),round(c*R)
@cache
def table(g):
    w=[expi(i,g) for i in range(g)]
    F=[]
    for k in range(1,g):
        a=b=0
        row=[]
        for d in range(1,g):
            x,y=w[-k*d%g]
            a+=x
            b+=y
            row.append((a,b))
        F.append(row)
    return w,F
def run(h,g):
    print(h,g)
    w,F=table(g)
    for x,y in w:print(round(Q(x*S,R)),round(Q(y*S,R)))
    weights=[coeff(h,h*d//g) for d in range(1,g)]
    den=R**3*g**3
    for k in range(g-1):
        for l in range(k,g-1):
            a=b=c=e=0
            for (x,y),(u,v),(A,C) in zip(F[k],F[l],weights):
                re,im=x*u-y*v,x*v+y*u
                a+=A*re
                b+=A*im
                c+=C*re
                e+=C*im
            print(*((z*S+den//2)//den for z in (a,b,c,e)))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    rows=Path(__file__).with_name('scalar.tsv').read_text().splitlines()
    tab={(h,q):c for h,q,c in (map(int,s.split()) for s in rows[1:])}
    assert sys.argv[1:] in ([],["--reverse"],["--survey"])
    for h in range(19,60):
        gaps=range(4,h)
        if sys.argv[1:]==["--reverse"]:
            gaps=range(h+1,min(58,(3*h-12)//2)+1)
        elif sys.argv[1:]==["--survey"]:
            gaps=range(h+1,60)
        for g in gaps:
            if gcd(h,g)==1:run(h,g)
