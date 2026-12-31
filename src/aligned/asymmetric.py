"""Direct loss check in original coordinates. Python 3.10+ with assertions enabled."""
from itertools import combinations
from math import isqrt
import csv
assert __debug__
pairs={(9,2),(10,2),(9,3),(10,3),(11,3),(12,3)}
regimes={(2,3),(3,3),(3,4)}
def t(m,r):return max(0,(m-isqrt(4*r+3))//2)
assert {(m,r) for m in range(1,501) for r in range(101) if (r,t(m,r)) in regimes}==pairs
def prediction(m,R,H,i,j):
    C=max(0,H-6-int(m%2==0))
    I,J=sorted((i-1,j-1))
    if 6*I<C:return False
    if (R,t(m,R))==(3,3):return 2*C<=min(5*I+3*J,9*I+J)
    return 2*((C+1)//2)<=3*I+J
def loss_masks(m,R,H):
    # q[d] stores all acceptable choices for gap d using sums of completion times
    q=[0]
    for d in range(1,H+1):
        vals=[sum(range(1,m-x+1))+sum(range(d+1,d+x+1)) for x in range(m+1)]
        q.append(sum(1<<x for x,v in enumerate(vals) if v<=min(vals)+R))
    return q
def required(m,R,H,i,reverse):
    # Enumerate contiguous cuts of one side, precompute masks in each block.
    q=loss_masks(m,R,H)
    allbits=(1<<(m+1))-1
    table={}
    for lo in range(H):
        masks=[allbits]*H
        for hi in range(lo+1,H+1):
            for y in range(H):
                d=hi-y if reverse else y+2-hi
                if d>0:masks[y]&=q[d]
            if all(masks):table[lo,hi]=masks[:]
    best=H+1
    for cuts in combinations(range(1,H),min(i,H)-1):
        ends=(0,)+cuts+(H,)
        rows=[table.get(z) for z in zip(ends,ends[1:])]
        if None in rows:continue
        # Longest compatible prefix is optimal because feasibility is hereditary.
        cnt=1
        masks=[allbits]*len(rows)
        for col in zip(*rows):
            new=[a&b for a,b in zip(masks,col)]
            if all(new):masks=new
            else:cnt+=1;masks=col
        best=min(best,cnt)
    return best if best<=H else None
n=0
with open('audit.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['m','R','T','H','fixed_side','cap','min_other','predicted'])
    for m,R in sorted(pairs):
        for H in range(1,19):
            for rev in [False,True]:
                for i in range(1,5):
                    observed=required(m,R,H,i,rev)
                    p=next((j for j in range(1,H+1) if prediction(m,R,H,i,j)),None)
                    assert observed==p,(m,R,H,i,rev,observed,p)
                    w.writerow([m,R,t(m,R),H,'BA'[rev],i,observed,p])
                    n+=1
                    if H==17 and i==3 and m==9 and not rev:print(m,R,H,i,observed)
print('cases checked:',n,'mismatches: 0')
