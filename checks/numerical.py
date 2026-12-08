"""Illustrative Gauss-Legendre quadrature for the coprime limiting profile.
No error bounds are asserted. The integral and proofs are independent of this script.
"""
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import minimize_scalar

def computation(N,K):
    v,w=roots_legendre(N)
    x=(v+1)/2
    w=w/2
    modes=np.arange(1,K+1,dtype=float)*np.pi
    shape=2*(np.sin(np.outer(x,modes))/modes)**2
    xt=x*(1-x)
    k=np.sqrt(np.pi)/8
    def F(lam):
        # Exact full unweighted sum x(1-x) minus its damped part.
        V=xt[:,None]-shape@np.exp(-4*lam*np.outer(modes**2,xt))
        return (w@np.sqrt(np.maximum(V,0))@w)/np.sqrt(2*np.pi)
    def obj(loglam):
        lam=np.exp(loglam)
        return np.sqrt(k)*lam**.25 + F(lam)/np.sqrt(lam)
    opt=minimize_scalar(obj,bounds=(-4.,3.),method='bounded',options={'xatol':1e-9})
    lam=np.exp(opt.x)
    a=1/(2*np.sqrt(k*np.sqrt(lam)))
    b=1/np.sqrt(a*lam)
    print(f'N={N}, K={K}, F(1)={F(1):.9f}, lambda={lam:.9f}, a={a:.9f}, b={b:.9f}, C={opt.fun:.9f}')
if __name__=='__main__':
    for N in [64,128,256,512]: computation(N,N)
