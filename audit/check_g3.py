"""Exact coefficient certificate for the Janson--Knuth sign at g=3.

Run with Python 3 and NumPy. Only integer operations enter the checks.
Arrays of dtype object store Python arbitrary-precision integers.
See g3.tex for the reduction and notation.
"""
from itertools import product
from math import comb
import numpy as np
def polymul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=int(x)*int(y)
    return np.asarray(out,dtype=object)

def polyadd(a,b):
    assert len(a)==len(b)
    return a+b


def phi(H,offset):
 q=H//3; N=H-1; L=max(q,N-q)-1
 # R(j,k) = prod_i from i=0..j-1 (k-i)*2 / (2k+1+i), or (2k-i)/2(k+1+i)

 def weights(j,sgn):
    num,den=[1],[1]
    for i in range(L):
        d=[2*offset+i+1,2] if sgn==1 else [2*offset+2*i+2,2]
        a=[2*offset-2*i,2] if sgn==1 else [2*offset-i,2]
        num=polymul(np.array(num,dtype=object),np.array(a if i<j else d,dtype=object))
        den=polymul(np.array(den,dtype=object),np.array(d,dtype=object))
    return num,den
 ret=[]
 for s in range(H):
    x=s-q
    sign=1 if x>0 else -1
    a,den=weights(0,sign)
    add=weights(0,-sign)[1]
    base=a*abs(x)
    for j in range(1,abs(x)): base=polyadd(base,weights(j,sign)[0]*(2*(abs(x)-j)))
    # C/P in [-1/9,0]
    pair=np.stack([polymul(base*9+a*x*z,add) for z in (-1,0)])
    ret.append(np.pad(pair,((0,0),(0,2*L+1-pair.shape[1]))))
 return np.array(ret,dtype=object)

def shifts(A,k,Z,b,h,tag):
    # return terms for probability z for column k, times denominator 6*(a+b1+c)*(u+v)^2
    f=1+(k<b)-tag
    out=np.zeros((2,2,3),dtype=object)
    for r in range(3):
        z=(Z-h*k-r)%3
        for s in range(3-f):
            if r>f:continue
            for i,j,x in [(0,0,2),(1,0,6*(z==0)),(0,1,3*(z!=A))]:
                out[i,j,r+s]+=comb(f,r)*comb(2-f,s)*x
    return out

def mult(P,A):
    r,s,t,u=P.shape
    out=np.zeros((r+1,s+1,t+2,u),dtype=object)
    for i,j,k in product(range(2),range(2),range(3)):
        if A[i,j,k]:out[i:i+r,j:j+s,k:k+t,:]+=P*A[i,j,k]
    return out

def pref(H,b,A):
    den=np.zeros((2,2,3),dtype=object)
    for i,j in [(0,0),(0,1),(1,0)]:den[i,j]=[6,12,6]
    ans=[]
    for i in range(H):
        V=0
        for z in range(3):
            wt=shifts(A,i,z,b,H,1)+shifts(A,i,z-1,b,H,1)
            p=wt[:,:,:,None]
            for j in range(H):
                if j==i:continue
                y=shifts(A,j,z,b,H,0)
                out=mult(p,y)
                tmp=mult(p,den-y)
                shape=(*out.shape[:3],out.shape[3]+1)
                p=np.zeros(shape,dtype=object)
                p[:,:,:,1:]=out;p[:,:,:,:-1]+=tmp
            V=V+p.reshape((-1,H))
        ref=np.array([comb(H-1,r)*2**(H-1-r) for r in range(H)],dtype=object)
        ans.append(V.sum(axis=1)[:,None]*ref-3**(H-1)*V)
    return np.array(ans,dtype=object)

def scenarios(H,b):
    yield 'all', [1]*H
    yield 'twice',[2]*b+[1]*(H-b)
    if H<7:return
    if b>=3:yield 'long',[1]*3+[0]*(H-3)
    if H-b>=3:yield 'short',[0]*b+[1]*3+[0]*(H-3-b)

def test(H,b,A):
    mat=pref(H,b,A)
    if H<7:
        sets=[phi(H,0)[:,1,0:1]]
    else:
        sets=[phi(H,v)[:,:,0] for v in range(H)]+[phi(H,H).reshape((H,-1))]
    ww=np.frompyfunc(int,1,1)(np.concatenate(sets,axis=1))
    for name,coeff in scenarios(H,b):
        w=np.frompyfunc(int,1,1)(sum(x*d for x,d in zip(coeff,mat) if x))
        scores=w@ww
        if H<7:
            z=scores.reshape(((H+1)**2,2*H+1))
            for _ in range(16):
                z=np.pad(z,((0,0),(0,1)))+np.pad(z,((0,0),(1,0)))
            scores=z
        size=scores.size
        minimum=min(scores.flat)
        if minimum<0: raise ValueError((H,b,A,name,minimum))
        yield size
if __name__=='__main__':
 total=0
 for H in [4,5,7,8,10]:
    cases=[v for b in range(H+1) for A in (1,2) for v in test(H,b,A)]
    total+=sum(cases)
    print(f'H={H}, {len(cases)} scenarios, {sum(cases)} coefficient slots passed.',flush=True)
 print(f'All {total} coefficient slots nonnegative.')
