from fractions import Fraction as F
from math import comb,prod
def char(ps):
    a=[F(1)]
    for p in ps:a=[x-p*y for x,y in zip([0]+a,a+[0])]
    return a
def example(h,g,n,t,d):
    m,b=divmod(n,h)
    w=[m+(i<b) for i in range(h)]
    H=[F() for i in range(h+1)]
    D=[F() for i in range(h)]
    def act(i,j,l,r):
        return sum((comb(l,k)*t**k*(1-t)**(l-k) for k in range(l+1) if (i*pow(h,-1,g)+k-j)%g in r),F())
    for j in range(g):
        P=[act(i,j,w[i],range(1,d+1)) for i in range(h)]
        A=[w[i]*act(i,j,w[i]-1,[0,d])/(2*n) for i in range(h)]
        H=[q+r/g for q,r in zip(H,char(P))]
        for i in range(h):
            D=[q+A[i]*r for q,r in zip(D,char(P[:i]+P[i+1:]))]
    f=h*F(d,g)+D[-2]
    Q=[sum(D[k]*f**(k-l)*comb(k,l) for k in range(l,h)) for l in range(h)]
    return H,D,f,Q
if __name__=='__main__':
 H,D,f,Q=example(13,12,23,F(1,2),1)
 print('full',*[str(y) for y in H])
 print('paired',*[str(y) for y in D])
 print('restored f',f)
 print('coefficients of D(f+x)',*[str(y) for y in Q])
 assert min(Q)>0
 assert H==[F(0)]*10+char([F(1,2),F(1,3),F(1,4)])
 assert D==[F(0)]*10+[F(21,184),-F(63,92),F(1)]
 assert f==F(55,138)
 assert 2*f+D[-2]==F(31,276) and f*f+f*D[-2]+D[-3]==F(1,19044)
 # q=1, so |Q-1| = Q-1 + 2*1[Q=0].
 mean=-D[-2]
 p=F(1,12)
 tangent=2*(1-p)**12+(mean-12*p)*(1-2*(1-p)**11)
 loss=mean-1+2*sum(D)
 assert loss<tangent
 print('tangent minus loss',tangent-loss)
