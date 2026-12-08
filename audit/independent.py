from fractions import Fraction as F
from pathlib import Path
from runpy import run_path
c=run_path(str(Path(__file__).resolve().parents[1]/'checks'/'certify.py'))
# independent arithmetic check by rational intervals replacing all fixed-point arithmetic
# with exact fractions and single-floor 1e-12 square roots, including exponentiation by **64.
from math import isqrt
def root(x):
    return F(isqrt(x.numerator*10**24//x.denominator),10**12)
pilo=F(31415,10000)
pihi=F(31416,10000)
r1=root(pilo/128)
r2=root(1/pihi)
k=root(pilo)/8
best=(F(2),0)
ref=list(c['cells']())
N=256
for i in range(400):
    l=F(i,100)
    r=F(i+1,100)
    A=root(k)*root(root(l))
    B=C=0
    for j in range(N):
        s=F(j*(2*N-j),4*N*N)
        x=4*pilo**2*r*s
        b1=1-1/(1+x/64)**64
        b2=1-1/(1+x/16)**64
        B+=root(b1/r)
        C+=root(s+(F(706,10000)*b1+F(126,10000)*b2)/r)
    total=A+r1*B/N+r2*C/N
    assert total>F(618,1000)*F(14143,10000)
    assert total>F(ref[i][0],10**10)
    best=min(best,(total,i))
print('Independent exact-rational lower envelopes, minimum at', best[1], float(best[0]), 'all above fixed-point computation',flush=True)
