"""Independent arithmetic for convex.tex, Sections 2 and 6–8.

Uses only the Python standard library and NumPy. No production code, tables
or logs are read. All NumPy arithmetic uses signed int64. Use assertions.
"""
from fractions import Fraction as F
from functools import cache
from math import factorial, isqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")
P = 10**6
L, U = 314159, 314160                 # pi times 100000
D = 100000
Z = 128                              # rectangles in the integral
V = 32                               # inverse variance grid spacing

def atan(q,n):
    return sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n))

assert F(L,D) < 16*atan(5,8)-4*atan(239,9)
assert 16*atan(5,9)-4*atan(239,8) < F(U,D)
# Squared Section 2 lower and upper comparison at h=60.
assert F(9,100) < F(L,32*D)*F(57**2,59*60)
assert F(8) < (F(9,100)*60 - F(5,2))**2

@cache
def sine(j,g):
    """Lower and upper bounds on |sin(pi*j/g)|, unrounded."""
    j %= g
    j = min(j,g-j)
    u = F(L*j,D*g)
    lo = sum((-1)**a*u**(2*a+1)/factorial(2*a+1) for a in range(6))
    hi = lo + u**13/factorial(13) + F((U-L)*j,D*g)
    return lo,min(hi,F(1))

def envelope(g):
    """Check (5) using chords in the exponent instead of fractional roots."""
    beta = F(63 if 0<g<15 else 52,100)
    grid = g or 1000
    terms = []
    for j in range(1,g//2+1 if g else 36):
        if g:
            de = g*sine(j,g)[0]
            base = g*sine(1,g)[1]
        else:
            de = 32*sine(j,32)[0] if j<=16 else F(2*j)
            base = F(U,D)
        power = max(F(0), ((de/base)**2-1)/2)
        whole = int(power)
        terms.append((j, de, whole, power-whole))
    largest = F(0)
    for i in (range(1,g//2+1) if g else range(500)):
        p = F(i,grid)
        y = (F(1,2)-p*(1-p))/beta
        assert 0 < y <= F(25,26)
        total = F(0) if g else F(1,100000)
        for j,de,u,x in terms:
            top = sine(i*j,grid)[1]
            if not g:
                top = min(F(1),top+F(U*j,D*grid))
            # Convexity of a -> y^a on [u,u+1].
            total += (1 if 2*j==g else 2)*top/de*y**u*(1-x+x*y)
        largest=max(largest,total)
    assert largest**2 < beta
    return (largest.numerator*P // largest.denominator+1,g)

# For j>=36, (.4j^2-1)/2 >= 258+14(j-36).
assert F(25,26)**258/(36*(1-F(25,26)**14)) < F(1,100000)

def gain(i):
    """Floor a right-sum lower bound at V* >= i/V, scaled by P."""
    total = 0
    for j in range(Z):
        # v=j*i/(Z*V)-1/2. Skip v<=2. Otherwise x=2/(v-1)=a/b.
        a,b=4*Z*V, 2*j*i-3*Z*V
        if 2*b<=a:
            continue
        # exp(x) <= 1+x+x²/2+x³/6 + x⁴/(24*(1-x/5)).
        num = 24*b**3*(5*b-a)
        den = 4*(5*b-a)*(6*b**3+6*a*b*b+3*a*a*b+a**3)+5*a**4
        total += P*num//den
    return total//Z

def energy(d,g):
    if g==4:
        return P//(8 if d==1 else 4)
    # For g>=5 replace g*sin(pi/g) by pi. Evaluate the degree 11
    # sine lower bound at L*d/(D*g), using one integer denominator.
    a,b=L*d,D*g
    y=a*(39916800*b**10+a*a*(-6652800*b**8+a*a*(332640*b**6+
       a*a*(-7920*b**4+a*a*(110*b*b-a*a)))))
    assert y>0
    return 2*P*(y*D)**2//(factorial(11)*b**11*U)**2

def coefficients():
    gain_lut=[gain(i) for i in range(250*V+1)]
    M=np.zeros((1001,501),dtype=np.int64)
    G=np.zeros_like(M)
    for h in range(60,1001):
        N=h-1
        for q in range(1,N//2+1):
            k=q-1
            l=N-q-1
            M[h,q]=P if not k else 1+isqrt(P**2*D*(k+l)//(2*L*k*l))
            scale=isqrt(P**2*D*4*(k+l)//(2*U*(4*k*l+k+l)))
            G[h,q]=gain_lut[V*k*(N-k)//N]*scale//P
    return M,G

def certificate():
    M,G=coefficients()
    margins=[]
    pairs=directions=0
    for g in range(4,1000):
        # One row per admissible h, one column per paired d.
        h=np.arange(max(60,g+1),1001,dtype=np.int64)
        h=h[np.gcd(h,g)==1,None]
        if not h.size:
            continue
        d=np.arange(1,g//2+1,dtype=np.int64)[None,:]
        q,f=np.divmod(h*d,g)
        r=h%g
        C=h//g+1
        t=np.where(h<2*g,7,1)
        B=63 if g<15 else 52
        # D as a single fraction over 100*t*h*g, after enclosing
        # P*sqrt(B*f*(g-f)) in arbitrary-precision Python integers.
        sqrt_table=np.array([isqrt(P**2*B*x*(g-x))+1 for x in range(g)],dtype=np.int64)
        num=B*P*t*h*g+100*(C*t+1)*P*f*(g-f)+10*(2*t+1)*g*sqrt_table[f]
        den=100*t*h*g
        bound=(num+den-1)//den
        E=np.array([energy(i,g) for i in range(1,g//2+1)],dtype=np.int64)
        lower=(h-r)*(t*(h+r)+g)*E//(t*h+g)
        R=np.maximum(0,lower-C*(P//2)-B*(P//100)-(bound+h-2)//(h-1))
        assert np.all((0<=bound)&(bound<4*P)) and np.all(R<=1000*P)
        score=G[h,q]*R-M[h,q]*bound
        scores=(score*np.where(d*2==g,1,2)).sum(axis=1)
        assert scores.min()>0
        i=scores.argmin()
        margins.append((int(scores[i])//(g-1),int(h[i,0]),g))
        pairs+=h.size
        directions+=score.size
    print("Coprime pairs and direction pairs",pairs,directions)
    print("Lowest independent lower bound per direction, in 10^-12 units, h, g", *min(margins))

if __name__=="__main__":
    print("Section 2 strict inequalities passed")
    for values in (range(4,15),range(15,32),[0]):
        print("Envelope upper bound in 10^-6 units and g (0 means g>=32)",*max(map(envelope,values)),flush=True)
    certificate()
