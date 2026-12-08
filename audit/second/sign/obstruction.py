"""Exact parameters for a failed strengthening of the spectral condition."""
from fractions import Fraction as F
h,g,d,n=5,4,1,10
t=F(1,10)
def hit(i,j):
    return [(1-t)**2,2*t*(1-t),t**2,0][(j+d-i)%g]
def mark(i,j):
    return [1-t,t,0,0][(j-i)%g]
parameters=sorted([hit(i,0) for i in range(g)]+[F(d,g)])
mean=sum((mark(i,j)+mark(i,j+d))*sum(hit(k,j) for k in range(h) if k!=i)
         for i in range(h) for j in range(g))/(2*h)
f=h*F(d,g)-mean
assert f==F(207,500)>parameters[-2]
print('h=5 g=4 n=10 d=1 t=1/10')
print('Full parameters',*[str(x) for x in parameters])
print('f',f,'is greater than the second-largest full parameter',parameters[-2])
