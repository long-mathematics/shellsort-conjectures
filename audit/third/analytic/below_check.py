from math import comb,gcd
from fractions import Fraction as F
def pair(a,b):
    return F(sum(abs(j-2*i+1)*comb(j-1,i-1)*comb(a+b-j,a-i)
                 for i in range(1,a+1) for j in range(i,b+i+1)),comb(a+b,a))
A=[F(0)]+[F(m*4**(m-1),comb(2*m,m)) for m in range(1,100)]
for m in range(50):
    assert pair(m,m)==A[m]
    assert pair(m+1,m)==2*(m+1)*A[m]/(2*m+1)
print('100 independent pair-order-statistic checks passed')
checks=0
for h in range(3,65):
    for g in range(2,h):
        if gcd(h,g)>1:continue
        psi=F(sum(abs(k-h*d//g)*comb(h-1,k)*d**k*(g-d)**(h-1-k) for k in range(h) for d in range(1,g)),2*g**(h-1))
        for n in range(1,h+1):
            m,r=divmod(n,g)
            expected=comb(g-r,2)*A[m]+r*(g-r)*2*(m+1)*A[m]/(2*m+1)+comb(r,2)*A[m+1]
            assert expected<=n*psi
            checks+=1
print(checks,'exact sign comparisons passed for n≤h≤64')
