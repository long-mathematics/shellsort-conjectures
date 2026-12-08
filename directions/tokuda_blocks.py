"""Exact arithmetic diagnostics of common-divisor runs of Tokuda gaps."""
from math import gcd
# y_j = ceil((9^(j+1) / 4^j - 4) / 5) = floor((9^(j+1) + 4^j - 1) / (5*4^j))
# Computing the quotient after a right shift avoids a large-denominator division.
N=20000
a=[0]*(N+2)
x=9
for j in range(N+2):
    a[j]=(((x-1)>>(2*j))+1)//5
    x*=9
assert a[:7]==[1,4,9,20,46,103,233],a[:7]
# gcd(a,b) = gcd(a,4*b-9*a) only when a is odd.
# For even a retain the factors of 2 explicitly by using ordinary gcd.
records=[]
longest_zero=0
for t in range(0,N):
    v=a[t+1]
    end=t+1
    while v>1 and end<N+1:
        end+=1
        v=gcd(v,a[end])
    if v!=1: continue
    L=end-t
    if not records or L>records[-1][1]:
        records.append((t,L))
    ell=1
    while t+ell<end and 4*a[t+ell+1]==9*a[t+ell]:ell+=1
    longest_zero=max(longest_zero,ell-1)
print('Exact starting-index and first coprime block length records:',records)
print('Longest leading zero-carry run among completed blocks:',longest_zero)
print('Last checked index:',N+1)
