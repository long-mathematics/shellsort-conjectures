"""Exact joint quadratic check for the exceptional pair (h,g)=(4,7)."""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError('Enable assertions')


def slack(p, a, s, mu):
    # For q=1 and three trials, cost = mu-1 + 2 Pr(no successes).
    f = 3*p-1+2*(1-p)**3
    slope = 1-2*(1-p)**2
    M = 2*(1-(1-p)**3-3*p*(1-p)**2)/(3*p)**2
    u = (mu-a)/s
    cost = mu-1 + 2*(1-a)*(1-u)**s
    spread = a+s*u*u-mu*mu/3
    return f+slope*(mu-3*p)+M*(mu-3*p)**2-cost-spread/5


for a,s in [(0,1),(0,2),(1,1),(1,2)]:
    row = []
    left,right = Q(a),Q(min(a+s,2))
    for d in [2,3]:
        f0,fm,f1 = [slack(Q(d,7),a,s,u) for u in [left,(left+right)/2,right]]
        coeff = f0, 2*fm-(f0+f1)/2, f1
        assert min(coeff) >= 0
        row.append(' '.join(map(str,coeff)))
    print(a,s,*row,sep='    ')
