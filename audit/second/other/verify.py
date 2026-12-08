"""Independent finite diagnostics for arithmetic and count statements.
The asymptotic arguments are not based on these checks.
"""
from itertools import permutations
from math import gcd, sqrt, log
from collections import Counter
from random import Random
from pathlib import Path

# Compute prime divisibility of a Tokuda gap by forming its exact numerator
# and a full rounded division. Use the gcd only to identify completed blocks.
N=20001
a=[]
power=9
for j in range(N+1):
    den=1<<(2*j)
    a.append(-((4*den-power)//(5*den)))
    power*=9
records=[];longest=0
for t in range(N-1):
    g=0
    for j in range(t+1,N+1):
        g=gcd(g,a[j])
        if g==1:break
    else:continue
    if not records or j-t>records[-1][1]:records.append((t,j-t))
    k=t+1
    while k<j and 4*a[k+1]==9*a[k]:k+=1
    longest=max(longest,k-t-1)
print('Tokuda records using full integer division',records,flush=True)
print('Longest zero carry prefix',longest,flush=True)
assert records==[(0,2),(2,3),(17,11),(2809,13),(4560,14),(16972,16)]
assert all(-5<4*right-9*left<8 for left,right in zip(a,a[1:]))
# The only potential minima of the clipped triangular coverage minus t
# occur at 1, at a lower support boundary v+1, or just at the right limit.
# Check using the convention of an open lower endpoint for t<R.
ncuts=0
for p in list(range(7,150))+[400,800,2000]:
    R=sqrt(p+3)-2
    arr=[min(R-1,sqrt(i+4)-2) for i in range(1,p)]+[0]
    for t in {1,R}|{v+1 for v in arr if v+1<R}:
        value=sum(t-v for v in arr if v<t and (v>t-1+1e-10 or (t==R and v>=t-1-1e-10)))
        assert value+1e-7>=t+1/3,(p,t,value)
        ncuts+=1
print('Triangular coverage boundary checks',ncuts,flush=True)

def run(a,gaps):
    a=list(a);cost=0
    for g in gaps:
        for i in range(g,len(a)):
            j=i
            while j>=g:
                cost+=1
                if a[j-g]<a[j]:break
                a[j-g],a[j]=a[j],a[j-g]
                j-=g
    return cost
npairs=0
for n in range(2,8):
    for s in range(1<<(n-2)):
        gaps=[g for g in range(n-1,1,-1) if s & (1<<(g-2))]+[1]
        scores={a:run(a,gaps) for a in permutations(range(n))}
        for a,c in scores.items():
            pos=[a.index(i) for i in range(n)]
            for l,r in zip(pos,pos[1:]):
                b=list(a);b[l],b[r]=b[r],b[l]
                assert abs(scores[tuple(b)]-c)<=1
                npairs+=1
print('Adjacent rank Lipschitz checks, directed',npairs,flush=True)
