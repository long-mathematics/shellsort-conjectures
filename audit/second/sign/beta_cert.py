"""Rational box certificate for the small-midpoint part of the binomial tangent.
Each box is [a,a+w] x [b,b+2w]. See nonlinear.txt.
"""
from fractions import Fraction as F
def check(a,b,w,depth):
    A=a+w
    B=b+2*w
    # 1-c >= 3r/2-c*r^2 and c(1+r)+c*r/[2(1-c)]<=1/2.
    if 1-a < F(3,2)*b-A*B*B or a*(1+b)+a*b/(2*(1-a))>F(1,2):
        return 1,0
    # Conservative lower bound on the left side.
    C=F(1,2)-A-A*B
    upper=(1-a)*B+A*B**3-b*b/2
    if C>=0 and 3*C*(1-B*B)>=upper*(1-a)*(1-2*b*b/5):
        return 0,1
    if not depth: raise ArithmeticError((a,b,w))
    excluded=certified=0
    for x in (a,a+w/2):
        for y in (b,b+w):
            i,j=check(x,y,w/2,depth-1)
            excluded+=i;certified+=j
    return excluded,certified
if __name__=='__main__':
    i,j=check(F(),F(),F(1,3),16)
    print(i,'infeasible boxes,',j,'certified boxes, no unresolved boxes')
