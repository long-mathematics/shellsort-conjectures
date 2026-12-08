# Independent transformed midpoint quadrature x=sin²(pi u/2), t=sin²(pi v/2), symmetry.
import numpy as np
from math import sqrt,pi
def calculate(n,lam):
  theta=np.arange(0.5,n)*pi/(4*n)
  x=np.sin(theta)**2
  w=np.sin(2*theta)*pi/(2*n)
  s=x*(1-x)
  m=np.arange(1,2*n+1)*pi
  p=2*(np.sin(np.outer(x,m))/m)**2
  V=s[:,None]-p@np.exp(-4*lam*np.outer(m**2,s))
  F=w@np.sqrt(V)@w/sqrt(2*pi)
  J=sqrt(sqrt(pi)/8)*lam**.25 + F/sqrt(lam)
  return (F,J)
for n in (64,128,256,512):
 print(n,'F(1)',calculate(n,1)[0],'J(0.47244)',calculate(n,.47244)[1])
