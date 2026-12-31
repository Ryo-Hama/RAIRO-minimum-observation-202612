"""Independent finite checks. Python 3.10+, assertions enabled."""
from math import isqrt
from itertools import product
from collections import Counter
assert __debug__
stats=Counter()
# Reduced common classes, including non-contiguous ones. The end
# symbols are separate. Take extrema from raw completion times.
for m,R in product(range(1,24),range(13)):
 D=isqrt(4*R+3);T=(m-D)//2
 if T<=0:continue
 def s(h):return 2*D if 2*h>D else D+h+R//h
 S=s(T);q=m-D-2*T+1+S
 W=min(max(S-2*t,2*t+s(T-t)-S) for t in range(T))
 C=12;H=C+q-1
 masks=[0]
 for d in range(1,H+1):
  f=[sum(range(1,m-r+1))+sum(range(d+1,d+r+1)) for r in range(m+1)]
  v=min(f)+R
  masks.append(sum(1<<i for i,x in enumerate(f) if x<=v))
 for mask in range(1,1<<C):
  i=(mask&-mask).bit_length()-1;j=mask.bit_length()-1
  delta=j-i
  stats['classes']+=1
  if delta<W:continue
  stats['excluded']+=1
  if delta>=S:
   p=q-S
   assert 0<=i<j+p<=H and j<j+p and masks[p]&masks[p+delta]==0
   stats['via_A']+=1
  else:
   assert 0<q-delta<=q+delta<=H and masks[q-delta]&masks[q+delta]==0
   stats['via_diagonal']+=1
 # Direct cell feasibility of the witness
 cells={}
 for a in range(H):
  for b in range(a+1,H+1):
   key=(a//W if a<C else -1,(b-q)//W if b>=q else -1)
   cells[key]=cells.get(key,-1)&masks[b-a]
   assert cells[key]
 stats['instances']+=1
# Single-test abstraction, with width cap 2w. This is NOT the scheduling model.
for k,w in product(range(1,100),range(1,21)):
 C=(2*k-1)*w
 def intervals(widths):
  x=0
  for d in widths:yield x,x+d;x+=d
  assert x==C
 A=list(intervals([2*w]*(k-1)+[w]))
 B=list(intervals([w]+[2*w]*(k-1)))
 assert all(e-n<=w or f-l<=w for (l,e),(n,f) in product(A,B))
 assert C//w==2*k-1
 stats['relaxed']+=1
print(stats)
