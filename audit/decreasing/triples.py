"""Cross-check every pref and phi input to the g=3 matrix products."""
import sys
from math import comb, prod
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_g3 as original

BITS = 96
BASE = 1 << BITS


def pack(coeffs):
    """Evaluate signed coefficients at BASE via offset binary digits."""
    bias = BASE//2
    data = b''.join((int(x)+bias).to_bytes(BITS//8, 'little') for x in coeffs)
    return int.from_bytes(data, 'little') - bias*((BASE**len(coeffs)-1)//(BASE-1))


def tables(h, b, least):
    # Substitute powers of BASE for B, C and V. The largest possible
    # coefficient of either nonnegative term is bounded by its sum.
    assert 2*72**h * 3**(h-1) < BASE//2
    stride = 2*h+1
    B, C, V = BASE**((h+1)*stride), BASE**stride, BASE
    D = 6*(1+B+C)*(1+V)**2

    def column(i, marked):
        p = [2 + 6*B*(j == 0) + 3*C*(j != least) for j in range(3)]
        # Always perform two steps, making unused trials stationary.
        for step in range(2):
            move = step < 1+(i < b)-marked
            p = [p[z]+V*p[z-move] for z in range(3)]
        return [p[(z-i*h) % 3] for z in range(3)]

    unmarked = [column(i, False) for i in range(h)]
    mat = original.pref(h, b, least)
    assert mat.shape == (h, (h+1)**2*stride, h)
    for tag in range(h):
        marked = column(tag, True)
        counts = [0]*h
        for z in range(3):
            # Multiply linear factors in the success count variable.
            row = [1]
            for i, law in enumerate(unmarked):
                if i == tag:
                    continue
                hit = law[z]
                tmp = [x*hit for x in row]
                row = [x*D-y+w for x, y, w in zip(row+[0], tmp+[0], [0]+tmp)]
            for j, val in enumerate(row):
                counts[j] += (marked[z]+marked[z-1])*val
        assert sum(counts) == 2*D**h
        for j, val in enumerate(counts):
            ref = comb(h-1, j)*2**(h-1-j)
            assert pack(mat[tag, :, j]) == 2*D**h*ref - 3**(h-1)*val
    return mat.size


def costs(h):
    # An independent interpolation check. Use the entire binomial mass
    # function instead of ratios for the subtracted cost.
    q = h//3
    L = max(q, h-1-q)-1
    tests = 0
    for offset in range(h+1):
        phi = original.phi(h, offset)
        assert phi.shape == (h, 2, 2*L+1)
        for w in range(2*L+1):
            k = offset+w
            mass = [comb(3*k,j)*2**(3*k-j) for j in range(3*k+1)]
            a = mass[k]
            imbalance = sum(mass[k+1:])-sum(mass[:k])
            den = prod((2*k+j+1)*(2*k+2*j+2) for j in range(L))
            for s in range(h):
                x = s-q
                inc = sum(p*(abs(j-k+x)-abs(j-k)) for j,p in enumerate(mass))
                for i in range(2):
                    target = den*(9*(inc-imbalance*x)+(i-1)*a*x)
                    assert a*sum(c*w**j for j,c in enumerate(phi[s,i])) == target
                    tests += 1
    return tests


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    sizes = (4, 5, 7, 8, 10)
    print(sum(costs(h) for h in sizes), 'cleared cost evaluations passed', flush=True)
    count = 0
    for h in sizes:
        count += sum(tables(h,b,a) for b in range(h+1) for a in (1,2))
        print('Through H =', h, ':', count, 'signed table entries matched', flush=True)
