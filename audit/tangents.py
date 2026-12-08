"""Numerical checks of the two analytic tangent inequalities, independent of their proofs."""
import numpy as np
from scipy.stats import binom
count=0
for N in range(2,76):
 for q in range(1,N//2+1):
  for case in (1,2):
   p=q/N if case==1 else (q+1)/(N+2)
   w=np.arange(N+1)
   f=np.linspace(0,.5,51) if p<.5 else np.array([.5])
   x=p+2*(p-f)/(N-2+case)
   B=abs(w-q)@binom.pmf(w,N,p)
   linear=1-2*binom.cdf(q-1,N-1,p)
   assert linear>=-1e-12
   b=binom.pmf(w[:,None],N-1,x)*(1-f) + binom.pmf(w[:,None]-1,N-1,x)*f
   if case==2:b=(N*b+binom.pmf(w[:,None],N,x))/(N+1)
   delta=abs(w-q)@b-B-(p-f)*linear*N/(N-1+case)
   assert delta.max()<1e-11, (case,N,q,delta.max())
   count+=len(f)
print(count,'tangent evaluations passed')
