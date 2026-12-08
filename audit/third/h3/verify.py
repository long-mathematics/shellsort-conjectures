from math import gcd,ceil
from fractions import Fraction as F
from pathlib import Path
import subprocess
import sys
if not __debug__:raise RuntimeError("Enable Python assertions")
transcript=Path(sys.argv[1]) if len(sys.argv)>1 else Path("all3.log")
data=iter(map(int,Path('grid.in').read_text().split()))
reference=[tuple(map(int,x.split())) for x in transcript.read_text().splitlines()[1:]]
assert len(reference)==31
assert [v[1] for v in reference]==[g for g in range(4,50) if g%3]
P=2**46
jobs=[];samples=0
for h,g,q,count,last,mink,b,slack in reference:
 hdr=[next(data) for _ in range(6)]
 assert h==3 and hdr[:4]==[3,g,q,count]
 B=F((g-1)*(32*g*g+35*g-4),81*g*g) if g%3==1 else F((g+1)*(32*g*g-35*g-4),81*g*g)
 assert hdr[4]==ceil((2*(g-1)-B)*P)
 assert hdr[5]==ceil((F(1,1000)+F(g-1,110)+F(g-1,500))*P)
 nodes=[next(data) for _ in range(2*q)]
 ks=[next(data) for _ in range(count)]
 K=ceil(F(2*g*g,3));R=F(1,250*(4*g*g+1))
 assert ks[:K+1]==list(range(K+1))
 assert all(b>a and (b==a+1 or F(1,a)-F(1,b)<=2*R) for a,b in zip(ks[K:],ks[K+1:]))
 assert F(1,last)<=R and last==ks[-1] and mink in ks and 0<=b<3 and slack*100>P
 hdr[3]=1
 jobs.append(' '.join(map(str,hdr+nodes+[mink]))+'\n')
 samples+=count
assert next(data,None) is None
print(len(jobs),'pairs and',samples,'samples, benchmarks, coverage, thresholds checked')
result=subprocess.check_output(['./all3'],text=True,input=''.join(jobs))
assert len(result.splitlines())==len(reference)+1
for ref,row in zip(reference,result.splitlines()[1:]):
 assert tuple(map(int,row.split()))[5:]==ref[5:]
print('recomputed every logged minimizer')
