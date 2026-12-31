"""Run with Python 3.10+ in normal mode. No closed-form formula is used."""
from itertools import combinations
import csv
assert __debug__
def feasible(m,H,R,i,j):
    # Difference d=b-a. Translating the pair adds ma to every allocation.
    ok=[0]
    for d in range(1,H+1):
        f=[sum(range(1,m-r+1))+sum(range(d+1,d+r+1)) for r in range(m+1)]
        ok.append(sum(1<<r for r,v in enumerate(f) if v<=min(f)+R))
    cells={}
    for x in range(1,H+1):
        mask=(1<<(m+1))-1
        for y in range(x,H+1):
            mask &= ok[y]
            cells[x,y]=mask
    # Lemma on interval encoders. Refinement preserves feasibility.
    for cuts in combinations(range(1,H),min(i,H)-1):
        a=(0,)+cuts+(H,)
        def rectangle(x,y):
            for l,e in zip(a,a[1:]):
                if y>l and not cells[max(1,x-e+1),y-l]:return False
            return True
        # The longest admissible B prefix can replace any shorter first block.
        # All remaining blocks can only shrink or disappear.
        x=1
        for _ in range(j):
            if not rectangle(x,x):break
            y=x
            while y<H and rectangle(x,y+1):y+=1
            x=y+1
            if x>H:return True
    return False
rows=[]
for H,expected in [(22,[5,4,4,3]),(23,[5,5,5,3])]:
    for R,K in zip(range(3,7),expected):
        for k in [K-1,K]:
            v=feasible(14,H,R,k,k)
            assert v==(k==K)
            rows.append([14,H,R,k,k,int(v)])
for i,j,v in [(3,4,0),(3,5,1),(4,4,1),(5,3,1),(4,3,0)]:
    assert feasible(9,17,3,i,j)==v
    rows.append([9,17,3,i,j,v])
with open('examples_12_3.csv','w',newline='') as f:
    csv.writer(f).writerows([['m','H','R','i','j','feasible']]+rows)
print(len(rows),'checks passed')
