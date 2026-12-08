"""Exact integer Newton certificate for unbounded second gap g."""
from math import gcd,comb
import sys
def values(h,g):
    N=h-2
    base=g**N
    coeff=[comb(N,k) for k in range(N+1)]
    R=[0]*g
    for d in range(1,(g+1)//2):
        s=base-2*sum(coeff[k]*d**k*(g-d)**(N-k) for k in range(h*d//g))
        R[d]=s;R[g-d]=-s
    for d in range(g-2,0,-1):R[d]+=R[d+1]
    T=sum(R);F=[g*x-T for x in R]
    assert sum(F)==0
    u=pow(h,-1,g)
    off=[i*u%g for i in range(h+1)]
    H=[sum(F[(z+off[i])%g] for i in range(h)) for z in range(g)]
    AA=[sum(H[(z-off[i])%g] for i in range(h))-h*F[z] for z in range(g)]
    X=[];x=0
    for r in range(g//2):
        x-=AA[r]+(AA[-r] if r else 0);X.append(x)
    out=[[x] for x in X]
    ca=[0]*g;cc=[0]*g;j=[0]*g
    for b in range(1,h):
        k=off[b-1]
        for z in range(g):
            ca[z]+=H[z-k]-F[z]; cc[z]+=j[z]
            j[z]+=F[(z+off[b])%g]+F[z-off[b]]
        y=0
        for r in range(g//2):
            y+=ca[r]+(ca[-r] if r else 0)
            D=cc[r+1]+cc[-r-1]-cc[r]-cc[-r]
            W=ca[r+1]+ca[-r-1]-ca[r]-ca[-r]
            x=X[r]
            out[r].extend((4*x-D,x-y,4*(x-y)-D-W))
    return out
def basis(h,g):
    # A label for each radius = (r0, right drift per z, additional drift per u).
    L=[l*g//h for l in range(h//2+1)]
    ans=[]
    for l,w in enumerate(L):
        for r in range(max(0,w-2),min(g//2,w+3)):
            ans.append((r,2*l,0))
        stop=L[l+1]-3 if l<h//2 else g//2-1
        if stop>=w+3:
            d=2 if l<h//2 else 1
            assert stop-(w+3)>=d-1
            for r in range(w+3,stop+1):ans.append((r,2*l,d))
        else:assert h%2==0 and l==h//2
    assert [a[0] for a in ans]==list(range(g//2))
    return ans
def check(h,g0):
    N=h+1
    idx=basis(h,g0)
    data=[[None]*(N+1-i) for i in range(N+1)]
    for z in range(N+1):
        vals=values(h,g0+2*h*z)
        for u in range(z+1):
            data[u][z-u]=[x for r,a,b in idx for x in vals[r+a*z+b*u]]
    count=0
    # Forward differences in v, followed by u.
    for row in data:
        prev=row
        for k in range(len(row)):
            row[k]=prev[0]
            prev=[[x-y for x,y in zip(a,b)] for a,b in zip(prev[1:],prev)]
    for j in range(N+1):
        prev=[r[j] for r in data[:N+1-j]]
        for i in range(N+1-j):
            count+=len(prev[0])
            if min(prev[0])<0:
                k=prev[0].index(min(prev[0]))
                print('Failed',h,g0,i,j,idx[k//(3*h-2)],k%(3*h-2),min(prev[0]),flush=True)
                return False
            prev=[[x-y for x,y in zip(a,b)] for a,b in zip(prev[1:],prev)]
    return count
if __name__=='__main__':
    if not __debug__:raise ValueError('Enable assertions')
    for h in range(int(sys.argv[1]),int(sys.argv[2])+1):
        total=finite=0
        for s in range(2*h):
            if gcd(h,s)!=1:continue
            for g in range(s,8*h+s,2*h):
                if g<=h:continue
                for row in values(h,g):
                    assert min(row)>=0
                    finite+=len(row)
            n=check(h,8*h+s)
            assert n
            total+=n
        else:print('ok',h,total,finite,flush=True)
