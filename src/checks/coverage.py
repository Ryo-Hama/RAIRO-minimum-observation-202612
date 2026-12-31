from collections import Counter
from audit8 import costs,branch
a=Counter()
tot=0
for H in range(1,10):
    seen=set()
    for m in range(1,19):
        for R in range(9):
            l,h=costs(m,H,R)
            if max(l)<=min(h):continue
            seen.add(tuple((x-l[0],y-l[0]) for x,y in zip(l,h)))
            a[branch(m,R)]+=1
    tot+=len(seen)
    print(H,len(seen))
print('total',tot,sum(a.values()),a)
assert tot==87 and sum(a.values())==252 and a['A1']==a['B01']==a['B02']==1
