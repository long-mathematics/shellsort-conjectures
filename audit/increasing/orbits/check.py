"""Coverage and transcript summary for the increasing-gap calculation."""
from math import gcd
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Enable assertions')

lines = Path(sys.argv[1]).read_text().splitlines()
assert lines[0].split() == ['h', 'g', 'prefixes', 'upper_units_2^-39', 'b']
rows = [tuple(map(int,line.split())) for line in lines[1:]]
assert [(h,g) for h,g,*_ in rows] == [(h,g) for h in range(4,60)
                                      for g in range(h+1,101) if gcd(h,g)==1]
assert all(t == 12*h*(g//2) and 0 <= b < h and u < 0 for h,g,t,u,b in rows)
t = sum(row[2] for row in rows)
h,g,_,u,b = max(rows,key=lambda row:row[3])
assert len(rows)==2336 and t==26402688
assert (h,g,b,u)==(4,7,1,-31249598883)
print(f'{len(rows)} pairs and {t} strict prefix bounds')
print(f'Largest upper bound {u} / 2^39 at h={h}, g={g}, b={b}')

old = Path(__file__).resolve().parents[2] / 'third/moments/survey.tsv'
survey = [line.split() for line in old.read_text().splitlines()[1:]]
pending = {(int(h),int(g)) for h,g,*_,status in survey if status=='inconclusive'}
assert len(pending)==217 and pending <= {(h,g) for h,g,*_ in rows}
print('All 217 previously inconclusive pairs are included.')
