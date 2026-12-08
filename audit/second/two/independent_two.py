"""Independent finite tests using physical insertion comparisons and exchanges.

Standard library only. Uses no other workspace scripts. The two-chain witnesses
are computed by sorting explicit arrays, never by a centered route simulation.
The exhaustive tests are finite checks, not substitutes for the general proofs.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import comb, factorial


def insert_pass(keys, gap):
    """Return (successful shifts, record minima, binary comparison output)."""
    successes, records, bits = 0, 0, []
    for i in range(gap, len(keys)):
        j = i
        while j >= gap:
            bits.append(int(keys[j] < keys[j-gap]))
            if not bits[-1]:
                break
            successes += 1
            keys[j], keys[j-gap] = keys[j-gap], keys[j]
            j -= gap
        else:
            records += 1
    return successes, records, tuple(bits)


def reverse_chains(m, gaps):
    """At even slots put m..2m-1. At odd slots put 0..m-1.

    Initial displacements are exactly -m,...,-1 and +1,...,+m.
    Hence physical shifts equal twice the cumulative positive endpoint costs.
    """
    keys = [key for i in range(m) for key in (m+i, i)]
    shifts = tuple(insert_pass(keys, h)[0] for h in gaps)
    assert keys == list(range(2*m))
    return shifts


def odd_tables(B):
    for k in range((B-1)//2):
        for table in combinations(range(B-2, 1, -2), k):
            yield table + (1,)


def log_bounds(n):
    """Rational enclosure by reducing to [1,2] then truncating the atanh series."""
    def log_inner(x):
        u = (x-1)/(x+1)
        approx = sum(2*u**j/j for j in range(1, 65, 2))
        return approx, approx + 2*u**65/(65*(1-u*u))
    k = n.bit_length()-1
    a, b = log_inner(Q(2))
    c, d = log_inner(Q(n, 1 << k))
    return k*a+c, k*b+d


def witnesses():
    records = [
        (3287, (503, 59, 7, 1), (2667, 3355, 3345, 2725)),
        (387, (59, 7, 1), (315, 391, 321)),
    ]
    limits = []
    for B, table, target in records:
        r = B//2
        shifts = reverse_chains(r, table)
        assert shifts == target
        mass = Q(sum(shifts), B)
        endpoint = Q(sum(shifts)-sum(reverse_chains(r-1, table)), 2)
        lo, hi = log_bounds(B)
        ratio = ((len(table)+mass)/(2*hi), (len(table)+mass)/(2*lo))
        limits.append(ratio)
        print('B', B, 'physical insertion shifts', shifts, 'mean', mass,
              'endpoint', endpoint, 'scaled interval 1e-12',
              ratio[0]*10**12//1, -((-ratio[1]*10**12)//1))
    assert limits[0][1] < limits[1][0]
    assert 387**53 < 3287**39
    assert 53*6574*1094 > 39*25240*387


def endpoints():
    tested = expanded = 0
    for B in range(3, 20, 2):
        for table in odd_tables(B):
            r = B//2
            s = sum(reverse_chains(r, table))
            edge = s - sum(reverse_chains(r-1, table))
            nxt = sum(reverse_chains(r+1, table)) - s
            assert abs(edge-nxt) == 1
            bigger = tuple(B*h for h in table) + table
            r2 = B*B//2
            s2 = sum(reverse_chains(r2, bigger))
            edge2 = s2 - sum(reverse_chains(r2-1, bigger))
            assert s2 == 2*B*s and edge2 == 2*edge
            if B*edge <= 2*s:
                expanded += 1
                assert (len(table)+Q(s+nxt, B+2))*log_bounds(B)[1] < (
                        len(table)+Q(s, B))*log_bounds(B+2)[0]
            tested += 1
    print('Checked physical endpoint and repetition identities for', tested,
          'blocks, including', expanded, 'on the expansion branch')


def chain_inputs():
    arrays = passes = 0
    for m in range(1, 8):
        n = 2*m
        dist = Counter()
        for even in combinations(range(n), m):
            even_set = set(even)
            odds = [v for v in range(n) if v not in even_set]
            keys = [z for pair in zip(even, odds) for z in pair]
            arrays += 1
            dist.update(i-key for i, key in enumerate(keys))
            for h in range(1, n):
                old = keys.copy()
                new = keys.copy()
                count, records, bits = insert_pass(new, h)
                assert records <= h and len(bits) == n-h+count-records
                assert all(x < y for x, y in zip(new, new[2:]))
                if h % 2 == 0:
                    assert count == 0 and old == new
                else:
                    assert all(abs(i-rank) <= h//2 for i, rank in enumerate(new))
                    assert sum(abs(old.index(i)-new.index(i)) for i in range(n)) == 2*h*count
                passes += 1
        assert sum(dist.values()) == n*comb(n, m)
        assert all(dist[k] == dist[-k] and dist[k] >= dist[k+1] for k in range(m+1))
        weights = [(2*r+1)*(dist[r]-dist[r+1]) for r in range(m+1)]
        assert sum(weights) == sum(dist.values())
        assert all(sum(Q(weights[r], 2*r+1) for r in range(k,m+1)) == dist[k] for k in range(m+1))
    print('Two-chain model checked for', arrays, 'interleavings and', passes, 'actual gap passes')


def ordinary_inputs():
    runs = 0
    for n in range(2, 8):
        for mask in range(1 << (n-2)):
            table = [g for g in range(n-1, 1, -1) if mask & (1 << (g-2))] + [1]
            transcripts = []
            for initial in permutations(range(n)):
                runs += 1
                seq = list(initial)
                transcript = ()
                total_r = total_s = 0
                for h in table:
                    s, r, bits = insert_pass(seq, h)
                    total_r += r
                    total_s += s
                    transcript += bits
                assert seq == list(range(n))
                assert total_r**2 <= 2*sum(table)*total_s
                assert len(transcript) == n*len(table)-sum(table)-total_r+total_s
                transcripts.append(transcript)
            assert len(transcripts) == factorial(n)
            transcripts.sort()
            for a,b in zip(transcripts, transcripts[1:]):
                assert a != b[:len(a)]
            # Biased Kraft inequality at failure weight z=2/5, via integers.
            L = max(map(len, transcripts))
            assert sum(2**s.count(0)*3**s.count(1)*5**(L-len(s)) for s in transcripts) <= 5**L
    print('Uniform-input comparison accounting and biased transcript checks for', runs, 'runs')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled.')
    witnesses()
    endpoints()
    chain_inputs()
    ordinary_inputs()
