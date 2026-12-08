"""Check completeness and strictness of the truncated Fourier sweep."""
from math import gcd
from pathlib import Path
from sys import argv

if not __debug__:
    raise RuntimeError("Enable assertions")
lines = Path(argv[1]).read_text().splitlines()
assert lines[0].split() == ['h', 'g', 'prefixes', 'upper_units_2^-39', 'b']
rows = [tuple(map(int, line.split())) for line in lines[1:]]
expected = [(h,g) for h in range(4,49) for g in range(101,501) if gcd(h,g)==1]
assert [(h,g) for h,g,*_ in rows] == expected
assert all(t==12*h*49 and u<0 and 0<=b<h for h,g,t,u,b in rows)
count = sum(t for _,_,t,_,_ in rows)
h,g,_,u,b = max(rows, key=lambda row:row[3])
assert (len(rows),count)==(10911,166687416)
assert (h,g,b,u)==(4,103,2,-162521223167)
print(f'{len(rows)} pairs and {count} strict prefix bounds including the tail')
print(f'Largest upper bound {u} / 2^39 at h={h}, g={g}, b={b}')
