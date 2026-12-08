"""Verify the explicit two-chain witness and the bound it improves by integers."""
from math import log

def witness(B,H):
    total=[0]*len(H)
    for d in range(1,(B+1)//2):
        for j,h in enumerate(H):
            q=(d+h//2)//h
            total[j]+=abs(q)
            d-=h*q
        assert d==0
    print(B,H,total,sum(total),(len(H)+sum(total)/B)/(2*log(B)))
    return sum(total)

assert witness(3287,(503,59,7,1))==12092
assert witness(387,(59,7,1))==1027
assert 387**53 < 3287**39 and 53*6574*1094>39*25240*387
