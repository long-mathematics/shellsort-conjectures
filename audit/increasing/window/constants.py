if not __debug__: raise RuntimeError("Enable assertions")
from fractions import Fraction as F
from math import factorial
pi=F('3.14159265')
u=F('3.14159266')
def sin(x):
    return sum((-1)**i*x**(2*i+1)/factorial(2*i+1) for i in range(6))
assert 101**2*(sin(50*pi/101)**2+2*sin(25*pi/101)**2)>20000
assert u**2/(1-(u/101)**2)<10
assert sum((39960*F('.00045'))**j/factorial(j) for j in range(60))>60000000
assert sum(F(1,j) for j in range(1,251))<7
assert 105*400000<60000000
assert 60*60**3*2**39<2**63
assert 72*60**3*2**39<2**63
print('Tail attenuation, width and summation bounds passed.')
# Average on the initial interval. Bound sqrt via integer comparisons.
s = F('.00045') + F(1,4*101**2)
x = F(1976,100000)
assert x*x > u*u*s/12
for h in range(4,49):
    # For h=4 use the three-trial estimate of sign.tex Section 8.
    benchmark2 = (pi/32)*(h-3)**2/(h-1)*F(100,101)**2
    if h==4:
        benchmark2 = (F(13,30)*(1-F(1,101**2)))**2
    matched = (2*h-1)*x+F(3*h-1,202)
    variance = F(3,2)+h*(x+F(5,12*101))
    assert min(matched**2,variance)<benchmark2, h
print('Initial interval passed for every h=4,...,48.')
