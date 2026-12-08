"""Two exact conditional failures of a proposed unequal-column argument.

Python 3.9+, standard library. All averages use the actual site weights.
The unconditional tangent succeeds in both cases.
"""
from fractions import Fraction as F


def distribution(ps):
    mass = [F(1)]
    for p in ps:
        mass = [(1-p)*a + p*b for a, b in zip(mass+[0], [0]+mass)]
    return mass


def loss(ps, q):
    return sum(x*abs(i-q) for i, x in enumerate(distribution(ps)))


def check(h, g, n, d, t, condition):
    m, b = divmod(n, h)
    M = [m + (i < b) for i in range(h)]
    N, p, q = h-1, F(d, g), h*d//g
    base = loss([p]*N, q)
    slope = sum(x*(abs(i+1-q)-abs(i-q)) for i, x in
                enumerate(distribution([p]*(N-1))))
    total = [[F(), F(), F()] for _ in range(g)]
    # Raw residues in physical order. At a site in column i, each smaller
    # key advances the counter by h. Condition on tag column and trial count.
    laws = {a: distribution([t]*a) for a in (m-1, m, m+1)}
    for i, length in enumerate(M):
        for a, mass in enumerate(laws[length-1]):
            J = (i + h*a) % g
            for start in (J, (J-h*d) % g):
                weight = F(length, 2*n)*mass
                key = J if condition == 'tag' else start
                phase = key*pow(h, -1, g) % g
                arc = {(start + h*j) % g for j in range(1, d+1)}
                ps = [sum((v for c, v in enumerate(laws[l]) if (k+h*c) % g in arc), F())
                      for k, l in enumerate(M) if k != i]
                total[phase][0] += weight
                total[phase][1] += weight * sum(ps)
                total[phase][2] += weight * loss(ps, q)
    assert sum(row[0] for row in total) == 1
    unconditional = sum(c-base*w-slope*(mu-N*p*w) for w, mu, c in total)
    assert unconditional < 0
    return [(w, mu/w, c/w, base + slope*(mu/w-N*p)) for w, mu, c in total], unconditional


def main():
    rows, gap = check(5, 4, 11, 1, F(1, 10), 'tag')
    w, mu, cost, tangent = rows[3]
    same_mean = loss([mu/4]*4, 1)
    assert (w, mu, cost, tangent) == (F(2, 11), F(91, 100), F(35439017, 50000000), F(99, 160))
    assert same_mean == F(7964621361, 12800000000)
    assert cost > same_mean and cost > tangent
    assert gap == -F(3626871, 22000000)
    print('Fixed marked phase, h=5 g=4 n=11 d=1 t=1/10 j=3')
    print('mass, mean, loss, tangent, same-mean binomial:', w, mu, cost, tangent, same_mean)
    print('conditional excess over same-mean binomial:', cost-same_mean)
    print('unconditional excess over tangent:', gap)

    rows, gap = check(7, 5, 15, 1, F(1, 100), 'arc')
    w, mu, cost, tangent = rows[1]
    assert cost - tangent == F(12995041707397, 10149250000000000)
    print('Fixed arc start, h=7 g=5 n=15 d=1 t=1/100 j=1')
    print('mass, mean, loss, tangent:', w, mu, cost, tangent)
    print('conditional excess over tangent:', cost-tangent)
    print('unconditional excess over tangent:', gap)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    main()
