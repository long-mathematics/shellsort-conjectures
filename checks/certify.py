"""All inequalities checked by integer arithmetic. Python 3.10+."""
from math import isqrt
S=10**10
def root(x): # floor S*sqrt(x/S)
    return isqrt(x*S)
def mul(x,y):
    return x*y//S
def rat(x,y):
    return x*S//y
def damping(x):
    # lower bound on 1 - exp(-x/S), computed using (1+x/64)^64
    a=S+x//64
    for _ in range(6): a=mul(a,a)
    return S-((S*S+a-1)//a)
lo=rat(31415,10000)
hi=rat(31416,10000)
k=root(lo)//8
rf=root(lo//128)
rh=root(rat(S,hi))
def cells(N=256):
    for i in range(400):
        left=rat(i,100)
        right=rat(i+1,100)
        first=mul(root(k),root(root(left)))
        f=h=0
        for j in range(N):
            s=rat(j*(2*N-j),4*N*N)
            x=mul(4*mul(lo,lo),mul(right,s))
            b1=damping(x)
            b2=damping(4*x)
            f+=root(rat(b1,right))
            v=mul(rat(706,10000),b1)+mul(rat(126,10000),b2)
            h+=root(s+rat(v,right))
        lower=first+mul(rf,f//N)+mul(rh,h//N)
        assert lower>rat(618,1000)*14143//10000+1,(i,lower)
        yield lower,i
if __name__=='__main__':
    assert 706*12*8*31415**2 < 10000*(8*31415**2-12*10000**2)
    assert 126*8*31416**2 < 10000**3
    assert 14143**2>2*10000**2
    assert 14142**2<2*10000**2
    assert (2*k)*10000>6180*S*10000//14142+1
    assert mul(root(k),14142*S//10000)+k > rat(618*14143,10**7)
    # coprime upper at lambda=1/2 is (pi/128)^(1/4)+sqrt(pi)/8
    assert 31416*10**12 < 128*3960**4
    assert 31416*10000 < (8*2216)**2
    assert 3960+2216 < 6180
    print('Minimum lower bound on numerator, in units of 1/10^10, and cell index:',min(cells()))
