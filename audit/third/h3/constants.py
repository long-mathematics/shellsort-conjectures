"""Exact rational checks for the large-second-gap estimates in three.txt."""
from fractions import Fraction as F
from math import factorial

def cos_poly(x, k):
    return sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(k+1))


def exp_above(x, bound):
    # Positive Taylor terms give a lower bound on exp(x).
    assert x > 0 and sum(x**j/factorial(j) for j in range(40)) > bound


def main():
    lo = F('3.14159')
    hi = F('3.14160')
    # Machin's formula and two alternating truncations enclose pi.
    def arc(n, k):
        return sum(F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(k+1))
    assert lo < 16*arc(5, 7)-4*arc(239, 4)
    assert 16*arc(5, 8)-4*arc(239, 3) < hi
    assert (32-F(3,50)-F(39,2500)-F(4,125000))/81 > F('.39')
    s = F('.019')
    assert hi**2*s/3 < (F('.384')-F(2,50)-4*s/(9*F('.3')**2))**2
    assert cos_poly(hi/50, 3) > F('.998')
    assert cos_poly(F(33,50)*lo, 6) < -F('.48')
    assert cos_poly((F(2,3)-F(7,150))*lo, 6) < -F('.36')
    assert F('.998')**4 > F('.99')
    assert ((F('.998')+F('.48'))/(2*hi)-F(1,36)-F(1,150))/hi > F('.063')
    assert 2*F(49,150)*F(3,4)/hi**2 > F('.049')
    assert F('.36')*F('.99')*(4*F('.063')+2*F('.049')) > F('.124')
    D = [0]+list(map(F, ['.32','.16','.108','.081','.1']))
    H = [0]+list(map(F, ['1','.328','.053','.0042','.00018']))
    for r in range(1,6):
        x = r*lo/50
        lower = 50*(x-x**3/6)
        assert lower*D[r]>1
        if r==1:
            exp_above(2*s*lower**2, 1/F('.69'))
        else:
            exp_above(2*s*(lower**2-hi**2), 1/H[r])
    exp_above(2*s*(4*8**2-10),1/F('.00009'))
    exp_above(2*s*4*17,1/F('.08'))
    assert 3*H[5]+F('.00009')/(1-F('.08')) < F('.0008')
    pair = ((2*D[2]+F('1.36')*D[2]**2)*H[2]**2
            +(2*D[3]+F('1.36')*D[3]**2)*(H[3]**2+H[4]**2+F('.0008')**2))
    assert pair < F('.039')
    Z = 2*(D[3]*H[3]+D[4]*H[4]+F('.0008')/10)
    total = 2*(D[1]+D[2]*H[2])+Z
    triple = F('.68')*F('.69')*(2*D[1]**2*H[2]
            +4*D[1]*D[2]*H[2]*(1+H[3])+2*D[2]**2*H[2]**2*H[4]+2*Z*total)
    assert triple<F('.074')
    assert pair+triple<F('.113')
    print('All rational bounds passed. First harmonics > .124, total remainder < .113.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    main()
