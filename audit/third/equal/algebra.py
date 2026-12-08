"""Verify the two algebraic identities in algebra.txt with exact rationals."""
from fractions import Fraction as F


def delta(c, r):
    return (3*(F(1, 2)-c-c*r)*(1-r*r)
            - ((1-c)*r+c*r**3-r*r/2)*(1-c)*(1-2*r*r/5))


def poly(v):
    return (-9*v**9+183*v**8-1332*v**7+2476*v**6+16082*v**5
            -75598*v**4+32796*v**3+160956*v**2+71247*v-2001)


def right_poly(r):
    return -4*r**6+6*r**5-20*r**4-30*r**3+45*r**2+15*r-15


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    # The left substitution has denominator c^4 (3-2c)^5, as r^5
    # occurs only multiplied by c. Its cleared degree is at most 11.
    # The right substitution has denominator 1-r^2 because
    # (1-c)*r+c*r^3-r^2/2 = r-r^2/2-c*r*(1-r^2).
    for i in range(1, 20):
        c = F(i, 40)
        r = 1/(c*(3-2*c))-1
        assert 163840*c**4*(3-2*c)**5*delta(c, r) == (1-2*c)*poly(4*c-1)
        r = F(i, 30)
        c = (1-3*r/2)/(1-r*r)
        assert 10*(1-r*r)*delta(c,r) == right_poly(r)
    assert right_poly(F(6,11)) == F(204987,1771561)
    assert F(13,50)*(3-F(26,50))*F(17,11) < 1
    print('Both polynomial identities and both rational endpoints verified.')
