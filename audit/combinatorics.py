from math import gcd
from itertools import product
from collections import Counter
nf=na=ny=nt=nl=0
for h in range(3,40):
 for g in range(2,h):
  if gcd(g,h)>1:continue
  inv=pow(h,-1,g)
  for j in range(g):
   for d in range(1,g):
    jp=(j+h*d)%g
    H={(j+h*u)%g for u in range(1,d+1)}
    for z in range(g):
     assert sum((z+i)%g in H for i in range(h)) == (j+h*d-z)//g - (j-z)//g
     nf+=1
    assert sum(i%g in H for i in range(h)) == (h*d//g)+(j>jp)
    assert all(int((k+h)%g in H)-int(k in H)==int(k==j)-int(k==jp) for k in range(g))
    na+=1
for g in range(2,60):
 for s in range(g):
  assert sum(min(d,g-d,s,g-s) for d in range(g))==s*(g-s)
  nl+=1
 for y in range(2*g+2):
  for z in range(2*g+2):
   ds=[-((u-y)//g)+((u-z)//g) for u in range(g)]
   assert sum(ds)==y-z and max(ds)-min(ds)<=1
   ny+=1
def ff(y,u,g):return -((u-y)//g)
for n in range(4,13):
 for h in range(3,n):
  lengths=[len(range(s,n,h)) for s in range(h)]
  for g in range(2,h):
   if gcd(g,h)>1:continue
   hi=pow(h,-1,g)
   for ys in product(*(range(m+1) for m in lengths)):
    below=Counter((s+h*i)%g for s,y in enumerate(ys) for i in range(y))
    for j in range(g):
     assert below[j]==sum(ff(y,(j-k)*hi%g,g) for k,y in enumerate(ys))
    for s,y in enumerate(ys):
     if y>=lengths[s]:continue
     j=(s+h*y)%g
     for d in range(1,g):
      jp=(j+h*d)%g
      arc={(j+h*v)%g for v in range(1,d+1)}
      q=h*d//g
      Q=sum((k+h*y0)%g in arc for k,y0 in enumerate(ys) if k!=s)
      assert Q-q==below[j]+int(j>jp)-below[jp]
      nt+=1
print('interval start checks',nf,'increment identities',na,'arc checks',nt,'bracketing cases',ny,'linear ramps',nl)
