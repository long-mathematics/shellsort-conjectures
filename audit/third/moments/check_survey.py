"""Check the survey table's coverage, labels and overlap with --reverse.

This summary check uses no numerical libraries. Recomputing the actual bounds
also requires inputs.py and fourier.cpp. See audit/verify-sign.sh.
"""
import csv
from math import gcd
from pathlib import Path
import sys


def check(path):
    expected = [(h, g) for h in range(19, 59) for g in range(h + 1, 60)
                if gcd(h, g) == 1]
    with path.open(encoding="utf-8", newline="") as stream:
        rows = csv.reader(stream, delimiter="\t")
        assert next(rows) == ["h", "g", "prefixes", "max_upper_units_2^-38",
                              "b_at_max", "status"]
        passed, subset = [], []
        total = 0
        for (h, g), row in zip(expected, rows, strict=True):
            first, second, count, upper, b, status = row
            assert (int(first), int(second)) == (h, g)
            assert int(count) == 12 * h * (g // 2) and 0 <= int(b) < h
            total += int(count)
            assert status == ("certified" if int(upper) < 0 else "inconclusive")
            if int(upper) < 0:
                passed.append((int(upper), h, g, int(b), int(count)))
            if g <= 58 and 2*g <= 3*h - 12:
                assert int(upper) < 0
                subset.append(passed[-1])
    assert (len(expected), total) == (522, 4_708_572)
    assert (len(passed), sum(r[4] for r in passed)) == (305, 3_205_464)
    assert max(passed)[:4] == (-8_165_417_549, 19, 20, 2)
    largest, h, g, b, _ = max(subset)
    line = (f"pairs {len(subset)} prefixes {sum(r[4] for r in subset)} largest "
            f"{largest} units of 2^-38 at h g b {h} {g} {b}")
    assert line == Path(__file__).with_name("reverse.log").read_text().strip()
    print(f"{len(expected)} pairs, {len(passed)} certified including all "
          f"{len(subset)} in --reverse, {len(expected)-len(passed)} inconclusive.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    check(Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).with_name("survey.tsv"))
