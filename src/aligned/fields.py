"""Fixed encoder replay. Python 3.10+ with assertions. No external dependencies."""
from itertools import combinations
from bisect import bisect_right
import csv
m,H=14,22
def costs(a,b):
    L=[sum(range(a+1,a+m-r+1))+sum(range(b+1,b+r+1)) for r in range(m+1)]
    best=min(L)
    assert all(v-L[0]==r*(r+b-a-m) for r,v in enumerate(L))
    return [v-best for v in L]
def test(A,B):
    cells={}
    for a,b in combinations(range(H+1),2):
        key=bisect_right(A,a),bisect_right(B,b)
        cells.setdefault(key,[]).append((a,b,costs(a,b)))
    assert sum(map(len,cells.values()))==253
    worst=0
    for (i,j),items in sorted(cells.items()):
        risk=[max(v[r] for _,_,v in items) for r in range(m+1)]
        e=min(risk)
        r=risk.index(e)
        worst=max(worst,e)
        gaps=[b-a for a,b,_ in items]
        w.writerow([name,i,j,len(items),min(gaps),max(gaps),r,e]+risk)
    print(name,len(cells),worst)
    return worst
with open('cells.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['scheme','A','B','n','min_gap','max_gap','r','worst']+['loss_'+str(i) for i in range(m+1)])
    for name,A,B in [('order',[],[]),('msb2',[8,16,24],[8,16,24]),('exact2',[5,10,14],[9,13,18]),('aligned2_R6',[6,11],[12,18]),('aligned3_R4',[4,8,12,14],[9,13,17,21])]:
        assert test(A,B)==dict(order=20,msb2=12,exact2=4,aligned2_R6=6,aligned3_R4=4)[name]
for a,b in [(7,8),(0,15),(28,29),(21,35)]:
    v=costs(a,b)
    print(a,b,[i for i,x in enumerate(v) if not x],v[3])
