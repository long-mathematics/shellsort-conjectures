"""Rational inequalities in Theorems A and B. No transcendental library calls."""
from fractions import Fraction as Q
from math import isqrt, factorial

if not __debug__:
    raise RuntimeError('Enable assertions')

D=10**15
def lo(x):
    return Q(isqrt(x.numerator*D*D//x.denominator),D)
def hi(x):
    return lo(x)+Q(1,D)
def atan(x,n):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))
def log1p(x,n):
    return sum((-1)**(j+1)*x**j/j for j in range(1,n+1))
def ex(x,n):
    return sum((-x)**j/factorial(j) for j in range(n))

# Machin's formula and alternating Taylor bounds.
P,Qpi=Q('3.14159265'),Q('3.14159266')
assert 16*atan(Q(1,5),10)-4*atan(Q(1,239),3)>P
assert 16*atan(Q(1,5),11)-4*atan(Q(1,239),4)<Qpi
assert 6/P<2 and Q(9,2)/P<2 and 1+2/P<2
for g in range(4,10):
    root=[lo(Q(i*(g-i),g*g)) for i in range(1,g)]
    assert sum(root)>(g-1)*Q('.4245') and sum(1/x for x in root)<(g-1)*Q('2.431')
# g=10, j=1,2.  g=4 follows exactly from sin(pi/4)^2=1/2.
for j in [1,2]:
    x=j*P/10
    assert 100*(x-x**3/6)**2>Q('9.5')*j
assert log1p(Q(1,2),6)>Q('28.5')/80
# atan(sqrt(2)) = pi/4 + atan(3-2sqrt(2)).
assert log1p(Q(1,2),15)+hi(2)*(Qpi/4+atan(3-2*lo(2),7)) < Q('1.757')
assert 2/lo(1-ex(Q(2),25))<Q('2.152')
assert Q('1.757')+ex(Q('.45'),15)*Q('.152')/lo(2)<Q('1.826')
z=2+2/Q('1.076')
assert Q('1.757')+ex(z/2,25)*Q('2.152')/lo(2)<Q('1.98')
for z,cut in [(Q('.75'),Q('.135')),(Q('1.125'),Q('.126'))]:
    c=z/lo(1-ex(z,25))-2
    assert c<0
    a=(1+Q(9,8)/z)/24*(Q('1.757')+ex(z/2,24)*c/hi(2))
    assert a<cut
    print('g=4, m=',int(8*z/3),'upper bound',float(a))
assert Q(4,32)<Q('.14')
for g,C,M in [(4,Q(24),Q('.14')),(5,Q(24),Q('.14')),(10,Q('28.5'),Q('.08'))]:
    if g>=5:assert (Q('3.6')/C+Q(3,g*g))/2<= (Q('.135') if g==5 else Q('.079'))
    for z,b in [(Q('1.5') if g==4 else Q('.9'),Q('1.826')),(Q(2),Q('1.98'))]:
        assert (1+3*C/(4*g*g*z))*b/C<M
h=1000
for a,b,M,cut in [(Q('.4245'),Q('2.431'),Q('.14'),Q('.0749')),(P/8,Qpi,Q('.08'),Q('.0494'))]:
    E=lo(2/Qpi)*(a*lo(Q(h-1,h))-b/(4*lo(h*(h-1))))-1/lo(h)-Q('.8')*(Q('.8')*hi(hi(Q(1,60)))+2/(3*h*lo(lo(Q(1,60)))))
    margin=h*cut/80-2*hi(2)*b*(M-Q(1,80))
    assert E>cut and margin>Q('.017')
    print('E lower bound',float(E),'rounded-input margin',float(margin))
# Theorem B tail, score normalization, and reciprocal and ellipse bounds.
assert Q(3,2)/(sum(Q(8,3)**j/factorial(j) for j in range(13))-1)**2 <Q(1,110)
assert 8*Q(12,11)<9
assert log1p(Q(1,4),4)>Q('.22')
err=Q(1,2**23)
quad=2*272*err+(2+err)*10*272/sum(Q(22)**j/factorial(j) for j in range(61))
assert quad<Q('.001')
print('Quadrature error upper bound',float(quad))
