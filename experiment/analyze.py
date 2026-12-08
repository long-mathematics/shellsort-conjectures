import csv,statistics as st
from math import sqrt
from collections import defaultdict
data=defaultdict(list)
for row in list(csv.reader(open('trials.csv')))[1:]:
    n,i,a,b,c,d=map(int,row)
    assert i==len(data[n])
    data[n].append([a,b,c,d,a-b,c-d,a-d,(a-b)-(c-d)])
for n,rows in data.items():
    print('n',n,'pairs',len(rows))
    for name,v in zip(['A644','A701','B644','B701','A diff','B diff','matched diff','interaction'],zip(*rows)):
        print(name,round(st.mean(v),3),'+/-',round(1.96*st.stdev(v)/sqrt(len(v)),3))
