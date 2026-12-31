from math import isqrt
from itertools import product
from collections import Counter
from functools import lru_cache
from random import Random
import closed_12_2_6 as old
assert __debug__
def costs(m,H,R):
 # enumerate actual completion times, representative a=0, b=d
 A=[sum(range(1,i+1)) for i in range(m+1)]
 lo=[];hi=[]
 for d in range(1,H+1):
  f=[A[m-r]+sum(range(d+1,d+r+1)) for r in range(m+1)]
  v=min(f)+R;ok=[r for r,x in enumerate(f) if x<=v]
  assert len(ok)==ok[-1]-ok[0]+1
  lo.append(ok[0]);hi.append(ok[-1])
 return lo,hi
def testcode(m,H,R,lo,hi):
 a,b=old.codes(m,H,R);k=old.minimum(m,H,R)
 assert len(a)==len(b)==H and max(len(set(a)),len(set(b)))==k
 cells={}
 for i,x in enumerate(a):
  for j in range(i,H):
   key=x,b[j];l,h=cells.get(key,(0,m))
   l,h=max(l,lo[j-i]),min(h,hi[j-i])
   assert l<=h,(m,H,R,i,j,key)
   cells[key]=l,h
 return k
@lru_cache(None)
def parts(n):
 if n==0:return ((),)
 return tuple(p+(i,) for p in parts(n-1) for i in range(2+max(p,default=-1)))
def anyfront(H,lo,hi):
 # for each arbitrary A partition, forbidden B pairs; check all B partitions by masks
 ps=parts(H);best=[H+1]*(H+1)
 mask=[sum(1<<(x*H+y) for y in range(H) for x in range(y) if p[x]==p[y]) for p in ps]
 order=sorted((max(p)+1,v) for p,v in zip(ps,mask))
 @lru_cache(None)
 def color(bad):return next(k for k,v in order if not bad&v)
 for p in ps:
  i=max(p)+1
  if best[i]==1:continue
  bad=0
  for r in range(i):
   ids=[x for x,u in enumerate(p) if u==r]
   l=[];h=[]
   for y in range(ids[0],H):
    L=max(lo[y-x] for x in ids if x<=y);U=min(hi[y-x] for x in ids if x<=y)
    if L>U:break
    for z,(a,b) in enumerate(zip(l,h),ids[0]):
     if L>b or a>U:bad|=1<<(z*H+y)
    l.append(L);h.append(U)
   else:continue
   break
  else:best[i]=min(best[i],color(bad))
 return [min(best[:i+1]) for i in range(1,H+1)]
def interval(H,lo,hi,i,j):
 # Greedy longest B prefix after fixing each A block, directly from raw optima.
 @lru_cache(None)
 def bounds(a,e):
  u=[H]*H
  for y in range(a,H):
   need=lo[max(0,y-e+1)]
   z=y
   while z<H and hi[z-a]>=need:z+=1
   u[y]=z
   if z==y:return None
  return u
 # Even if B sends exact values, a block cannot combine disjoint outputs.
 end=[]
 for a in range(H):
  e=a+1
  while e<H and all(lo[max(0,y-e)]<=hi[y-a] for y in range(a,H)):e+=1
  end.append(e)
 need=[0]*(H+1)
 for a in range(H-1,-1,-1):need[a]=1+need[end[a]]
 if max(need[0],1)>i:return False
 initial=[min(bounds(x,x+1)[y] for x in range(H)) for y in range(H)]
 def rec(a,rem,u):
  if a==H:return True
  if not rem:return False
  for e in range(a+1,end[a]+1):
   if need[e]>=rem:continue
   v=bounds(a,e)
   if v is None:break
   t=list(map(min,u,v));z=0
   for _ in range(j):
    z=t[z]
    if z==H:break
   if z<H:break
   if (rem>1 or e==H) and rec(e,rem-1,t):return True
  return False
 return rec(0,i,initial)
def branch(m,R):
 D=isqrt(4*R+3);T=(m-D)//2
 if T<1:return 'T0'
 if not R:return 'R0'
 s=lambda h:max(2*D,D+h+R//h) if 2*h<=D else 2*D
 if T>D:return 'B'+str(D%2)+str(min(2,s(T-D)-2*D))
 S=s(T);y=lambda t:2*t+s(T-t)-S
 r=max(t for t in range(T) if y(t)<=S-2*t);P=S-2*r
 assert old.index(D,T,S,R)==r
 return 'A'+str(1 if r+1<T and y(r+1)==P-1 else 2 if y(r)==P else 3 if y(r)==P-1 else 4)
def main():
 n=0
 for H in range(1,10):
  seen={}
  for m in range(1,19):
   for R in range(9):
    l,h=costs(m,H,R);k=testcode(m,H,R,l,h)
    if k==1:continue
    key=tuple((x-l[0],y-l[0]) for x,y in zip(l,h))
    if key not in seen:seen[key]=anyfront(H,l,h)
    b=seen[key]
    assert k==min(max(i,j) for i,j in enumerate(b,1))
    if R<=3:
     for i,v in enumerate(b,1):
      assert (v>H or old.region(m,H,R,i,v)) and not old.region(m,H,R,i,v-1)
    n+=1
  print('arbitrary',H,len(parts(H)),len(seen),n,flush=True)
 count=Counter();states=0
 for R in range(16):
  for m in range(1,32):
   l,h=costs(m,32,R)
   for H in range(1,33):
    k=testcode(m,H,R,l,h);states+=H*(H+1)//2
    label=branch(m,R) if k>1 else 'trivial'
    if k>1:assert not interval(H,l,h,k-1,k-1),(m,H,R,k)
    count[label]+=1
 print('interval',count,sum(count.values()),states,flush=True)
 num=0
 for R,T in [(2,3),(3,3),(3,4)]:
  for m in [3+2*T,4+2*T]:
   l,h=costs(m,30,R)
   for H in range(8,31):
    for i in range(1,1+(H+1)//2):
     v=next((j for j in range(i,H+1) if old.region(m,H,R,i,j)),H+1)
     if v<=H:assert interval(H,l,h,i,v)
     if v>i:assert not interval(H,l,h,i,v-1)
     num+=1
 print('asymmetric frontiers',num,flush=True)
if __name__=='__main__':main()
