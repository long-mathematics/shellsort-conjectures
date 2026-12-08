"""Integer Bernstein certificate of uniform fixed-mean loss constants.
Run python3 scalar.py 19 59 | diff - scalar.tsv. All arithmetic uses integers.
"""
import sys
from math import comb
from functools import cache
SCALE=1000
@cache
def homogeneous(n,b,d):
    """(1+x)^n n^n E|Bin(n,(b+(b+1)x)/(n(1+x)))-(b+d)|."""
    assert 0<=b<n and d in (0,1)
    lo=n-b
    # j Bernoulli variables have probability (b+1)/n and the rest b/n.
    pm=[comb(n,k)*lo**(n-k)*b**k for k in range(n+1)]
    loss=[abs(k-b-d) for k in range(n+1)]
    ans=[]
    for j in range(n+1):
        ans.append(comb(n,j)*sum(x*y for x,y in zip(pm,loss)))
        if j==n:break
        r=0
        for k in range(n):
            p=(pm[k]-b*r)//lo
            assert p*lo+b*r==pm[k]
            pm[k]=(lo-1)*p+(b+1)*r
            r=p
        assert pm[n]==b*r
        pm[n]=(b+1)*r
    return tuple(ans)
@cache
def elevate(N,n,b,d):
    if N==n:return homogeneous(n,b,d)
    c=elevate(N-1,n,b,d)
    return (c[0],)+tuple(c[i-1]+c[i] for i in range(1,N))+(c[-1],)
@cache
def choose(n):
    return tuple(comb(n,k) for k in range(n+1))
def solve(N,q):
    global configs
    best=endpoint=SCALE
    NN=N**N
    U=choose(N)
    F=(0,)+choose(N-1)
    G=(0,0)+choose(N-2)
    for d in [1,0]:
        b=q-d
        full=homogeneous(N,b,d)
        # n=1 at endpoints also represents a deterministic vector.
        for n in range(N-1,0,-1):
            nn=n**n
            mult=NN*nn//(N*n)
            for a in range(max(0,b+1-n), min(b,N-n)+1):
                u=b-a
                c=elevate(N,n,u,d)
                C0=mult*(N*n*a+N*u*u-n*b*b)
                C1=2*mult*(N*u-n*b)
                C2=mult*(N-n)
                A=[SCALE*(x*nn-y*NN) for x,y in zip(full,c)]
                B=[C0*x+C1*y+C2*z for x,y,z in zip(U,F,G)]
                configs+=1
                for x,y in zip(A,B):
                    assert y>=0 and x>=0
                    if y and x<best*y:best=x//y
                for i in [0,-1]:
                    if B[i] and A[i]<endpoint*B[i]:endpoint=A[i]//B[i]
    assert 0<=best==endpoint<SCALE
    return best
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    start,stop=map(int,sys.argv[1:])
    configs=0
    print('h q c_x1000')
    for h in range(start,stop+1):
        for q in range(1,(h-1)//2+1):
            out=solve(h-1,q)
            print(h,q,out)
        if h%5==0 or h==stop:print('through',h,configs,'cases',file=sys.stderr,flush=True)
    print('cache',elevate.cache_info(),file=sys.stderr)
