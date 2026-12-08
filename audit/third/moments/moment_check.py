"""Cross-check the conditional quadratic identity in moment.txt.

Pass the path to scalar.tsv as the first argument. This is a numerical test
of the identity, not the proof of the sign.
"""
from math import comb, gcd
from pathlib import Path
import sys
import numpy as np


def evaluate(h, g, b, m, t, table):
    phase = np.arange(h)*pow(h,-1,g)%g
    extra = (np.arange(h)<b).astype(int)
    sizes = m + extra
    n = sum(sizes)
    N = h-1
    d = np.arange(1,g)
    idx = np.arange(g)
    q = np.minimum(h*d//g,N-h*d//g)
    c = np.array([table[h,k] for k in q])
    l = N-2
    M = np.array([(N-1)/N*comb(l,int(k-1))*((k-1)/l)**(k-1)
                  *((l-k+1)/l)**(l-k+1) for k in q])
    dist = {}
    for L in (m-1,m,m+1):
        dist[L] = np.zeros(g)
        for j in range(L+1):
            dist[L][j%g]+=comb(L,j)*t**j*(1-t)**(L-j)
    # Direct conditioning on each tag, each phase and each direction.
    direct = 0.
    for i in range(h):
        for J in range(g):
            probability = sizes[i]/n * dist[sizes[i]-1][(J-phase[i])%g]
            if not probability:
                continue
            skew = np.array([np.cumsum(dist[sizes[j]][(J+d-phase[j])%g])-d/g
                             for j in range(h) if j!=i])
            deviation = np.sum(skew,axis=0)
            dispersion = np.sum((skew-deviation/N)**2,axis=0)
            direct += probability*np.sum(M*deviation**2-c*dispersion)
    # Extract the degree-five coefficients at both affine endpoints.
    T = np.fft.fft((idx[None,:]>0)&(idx[None,:]<=d[:,None]),axis=1)[:,1:]/g
    A = T.T @ ((M+c/N)[:,None]*T)
    C = T.T @ (c[:,None]*T)
    chars = np.exp(2j*np.pi*idx/g)
    z = 1-t+t*chars
    P = chars[None,1:]**phase[:,None] * z[None,1:]**(1+extra[:,None])
    R = chars[None,:]**phase[:,None] * z[None,:]**extra[:,None]
    r = (-d[:,None]-d[None,:])%g
    z_to_m = (z[None,1:]*z[1:,None]*z[r])**(m-1)
    B = np.zeros((2,g-1,g-1),complex)
    for i in range(h):
        others = np.delete(P,i,axis=0)
        S = np.sum(others,axis=0)
        val = R[i,r]*(A*S[:,None]*S[None,:]-C*(others.T@others))
        B[0]+=val
        B[1]+=(1+extra[i])*val
    fourier = m/n*np.sum(z_to_m*((1-1/m)*B[0]+B[1]/m))
    err = abs(fourier-direct)
    assert err < 2.e-10,(h,g,b,m,t,err)
    return err


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    table = {(h,q):v/1000 for h,q,v in
             (map(int,row.split()) for row in Path(sys.argv[1]).read_text().splitlines()[1:])}
    tests = [evaluate(h,g,b,m,t,table)
             for h,g in [(19,4),(19,18),(20,7),(34,21),(59,42)]
             for b in [0,1,h//2,h-1] for m in (1,2,6,80) for t in (0,.1,.5,.83)]
    print(len(tests),'direct-vs-Fourier comparisons, maximum discrepancy',max(tests))
