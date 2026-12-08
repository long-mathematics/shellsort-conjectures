"""Integer-only test of the JK total first-order term, for all n and t per pair.
Run python3 bias_cert.py 3 100. See bias.txt for the proof.
"""
from math import comb, gcd
import sys
def kernel(h,g):
    base=g**(h-2)
    B=[comb(h-2,k) for k in range(h-1)]
    R=[0]*g
    for d in range(g-1,0,-1):
        s=base-2*sum(B[k]*d**k*(g-d)**(h-2-k) for k in range(h*d//g))
        R[d]=R[(d+1)%g]+s
    S=sum(R)
    F=[g*x-S for x in R]
    assert all(F[i]==F[(1-i)%g] for i in range(g)) and sum(F)==0
    return F
def check(h,g):
    assert h>g>1 and gcd(h,g)==1
    F=kernel(h,g)
    u=pow(h,-1,g)
    offsets=[(r*u)%g for r in range(h+1)]
    G=[sum(F[(z+offsets[r])%g] for r in range(1,h)) for z in range(g)]
    AA=[sum((h-r)*(F[(z+offsets[r])%g]+F[(z-offsets[r])%g]) for r in range(1,h)) for z in range(g)]
    LA=[0]*g
    LL=[0]*g
    J=[0]*g
    count=0
    for b in range(h):
        a=l=0
        for r in range(g//2):
            if r==0:
                a=AA[0]
                l=LA[0]
            else:
                a+=AA[r]+AA[-r]
                l+=LA[r]+LA[-r]
            t=LL[r+1]+LL[-r-1]-LL[r]-LL[-r]
            w=LA[r+1]+LA[-r-1]-LA[r]-LA[-r]
            # m>=1, m coefficient and value at m=1, each at both endpoints of 4t(1-t).
            assert max(4*a,4*a+t,4*(a+l),4*(a+l)+t+w)<=0,(h,g,b,r)
            count+=4
        for z in range(g):
            LA[z]+=G[z]
            LL[z]+=J[z]
            J[z]+=F[(z+offsets[b+1])%g]+F[(z-offsets[b+1])%g]
            G[z]+=F[(z-offsets[b+1])%g]-F[(z+offsets[h-1-b])%g]
    assert LL==LA==AA
    return count
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Do not suppress assertions')
    start,end=map(int,sys.argv[1:])
    total=pairs=0
    for h in range(start,end+1):
        for g in range(2,h):
            if gcd(h,g)==1:
                total+=check(h,g)
                pairs+=1
        if h%10==0 or h==end:print(start,h,pairs,total,flush=True)
