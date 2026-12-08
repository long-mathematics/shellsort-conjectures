"""Compare the production C++ evaluator to a direct rational calculation.

Run python3 spot.py [path/to/all_sizes.cpp].  Only the Python standard library
and a C++17 compiler with 128-bit integers are needed.  Set CXX to select it.
"""
from fractions import Fraction
from math import comb
from pathlib import Path
import os
import subprocess
import sys
import tempfile

P = 1 << 46
CASES = [
    (5, 4, 0, P - 1), (5, 4, 1, 1), (5, 4, 10, 56743252445),
    (5, 4, 11, 31864944674), (6, 5, 17, 12782345678945),
    (7, 6, 24, P // 2), (9, 8, 42, P // 2), (9, 8, 43, P - 1),
    (16, 15, 2, P // 2), (16, 15, 150, P // 2),
    (16, 15, 153, P * 51 // 64), (18, 17, 0, P - 1),
    (18, 17, 1, P // 2), (18, 17, 2, P // 2), (18, 17, 192, P // 2),
]

DRIVER = r"""
int main() {
    Job job;
    int k;
    U x;
    while (cin >> job.h >> job.g >> k >> x) {
        assert(job.h <= maxh && x < P);
        auto a = job.eval(k, x);
        for (int b=0; b<job.h; ++b) cout << a[b] << " ";
        cout << endl;
    }
}
"""


def evaluate(source):
    # Preserve the implementation verbatim, replacing only the command-line
    # driver in a temporary compilation unit to expose its one-node results.
    code, marker, _ = source.read_text().partition("\nint main(")
    assert marker, "No C++ main function found"
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp) / "spot"
        compiler = os.environ.get("CXX", "g++")
        subprocess.run([compiler, "-std=c++17", "-O2", "-x", "c++", "-",
                        "-o", str(binary)], input=code + DRIVER, text=True, check=True)
        data = "".join(f"{h} {g} {k} {x}\n" for h, g, k, x in CASES)
        out = subprocess.check_output([str(binary)], input=data, text=True)
    rows = [list(map(int, line.split())) for line in out.splitlines()]
    assert len(rows) == len(CASES)
    return rows


def direct(h, g, k, b, x):
    """Use raw residues, every directed arc, and one separate law per tag."""
    scale = Fraction(1, 2) if k == 0 else min(Fraction(1, 2), Fraction(g*g, 3*k))
    t = Fraction(x, P) * scale
    a, z = t.numerator, t.denominator
    counts = {}
    for length in (k, k + 1, k + 2):
        mass = [0] * g
        for j in range(length + 1):
            # Each smaller key in a column advances that column by h sites.
            mass[(j*h) % g] += comb(length, j) * a**j * (z - a)**(length - j)
        assert sum(mass) == z**length
        counts[length] = mass

    lengths = [k + 1 + (i < b) for i in range(h)]
    n = sum(lengths)
    score = 0
    for i, size in enumerate(lengths):
        for displacement, probability in enumerate(counts[size - 1]):
            if not probability:
                continue
            j = (i + displacement) % g
            arc = set()
            for d in range(1, g):
                arc.add((j + h*d) % g)
                law = [1]
                for col, length in enumerate(lengths):
                    if i == col:
                        continue
                    hit = sum(counts[length][(c - col) % g] for c in arc)
                    miss = z**length - hit
                    law = [miss*u + hit*v for u, v in zip(law + [0], [0] + law)]
                cost = sum(mass * (h - 1 - abs(q - h*d//g))
                           for q, mass in enumerate(law))
                score += size * probability * cost
    return Fraction(score, n * z**(n - 1))


def main():
    here = Path(__file__).resolve().parent
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "all_sizes.cpp"
    if len(sys.argv) == 1 and not source.is_file():
        source = here.parent / "all_sizes.cpp"
    rows = evaluate(source)
    maximum, count = Fraction(), 0
    print("h g k b x score_floor_units error_upper_units_1e-12", flush=True)
    for (h, g, k, x), row in zip(CASES, rows):
        assert len(row) == h
        for b in range(h) if h <= 7 else (0, 1, h - 1):
            expected = direct(h, g, k, b, x)
            error = expected - Fraction(row[b], P)
            assert 0 <= error < Fraction(73, 10**10), (h, g, k, b, x)
            maximum = max(maximum, error)
            count += 1
            print(h, g, k, b, x, row[b], -(-error.numerator * 10**12 // error.denominator),
                  flush=True)
    assert count == 60
    print(f"{count} exact checks passed. Maximum error at most "
          f"{-(-maximum.numerator * 10**12 // maximum.denominator)} times 10^-12.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Keep assertions enabled")
    main()
