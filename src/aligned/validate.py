"""Python >=3.10, no dependencies. Run without -O."""
from math import isqrt
from collections import Counter
from functools import lru_cache
from itertools import product
from fractions import Fraction
assert __debug__
def div(a,b):return -(-a//b)
def bit(k):return (k-1).bit_length()
def model(m,R):
 D=isqrt(4*R+3); T=max(0,(m-D)//2)
 if not T:return None
 def s(h):return 2*D if 2*h>D else D+h+R//h
 S=s(T);q=m-D-2*T+1+S
 X=[S-2*t for t in range(T)]
 Y=[2*t+s(T-t)-S for t in range(T)]
 W=min(map(max,X,Y))
 assert 2<=W<=S
 assert min(max(2*x,x+y+2) for x,y in zip(X,Y))<=2*(W+1)
 if R==0:
  tag='zero'; F=lambda k:2*k
 elif T<=D:
  i=max(t for t in range(T) if X[t]>=Y[t])
  P=X[i];g=(Y+[P+5])[i+1];b=Y[i]
  idx=0 if g==P-1 else 1 if b==P else 2 if b==P-1 else 3
  tag='short'+str(idx+1);U=2*P+[-1,2,1,0][idx];V=P-(idx==0)
  F=lambda k:k//2*U+k%2*V
 elif D%2:
  tag='odd';F=lambda k:(D+1)*k
 else:
  eta=s(T-D)-2*D
  tag='even'+str(min(eta,2))
  if not eta:F=lambda k:2*(k*D*(D+2)//(2*(D+1)))
  elif eta==1:F=lambda k:(D+1)*k-1
  else:F=lambda k:(D+1)*k-k%2
 assert F(1)==W
 return T,q,W,F,tag,X,Y
# Obtain admissible masks by adding individual completion times. For d fixed,
# increasing both workloads by a adds ma to every candidate, which cancels.
def masks(m,R,H):
 out=[0]
 for d in range(1,H+1):
  costs=[sum(range(1,m-r+1))+sum(range(d+1,d+r+1)) for r in range(m+1)]
  threshold=min(costs)+R
  out.append(sum(1<<r for r,x in enumerate(costs) if x<=threshold))
 return out
def raw(m,R,H):
 L=masks(m,R,H);z=model(m,R); stat=Counter()
 if not z:
  assert all(v&1 for v in L[1:]);return stat
 T,q,W,F,tag,X,Y=z
 assert all(v>>T&1 for v in L[1:q])
 if q>H:return stat
 C=H-q+1
 # Check every reduced report pair at the largest H, every possible gap
 # in the rectangle. Prefix restriction covers every smaller H.
 for a in range(0,C,W):
  for b in range(0,C,W):
   lo=max(1,q+b-min(C,a+W)+1);hi=q+min(C,b+W)-1-a
   if hi<lo:continue
   common=L[lo]
   for d in range(lo+1,hi+1):common&=L[d]
   assert common,(m,R,a,b)
   stat['rectangles']+=1
 # width W+1 of a common first interval must fail whenever it fits
 if C>W:
  common=L[q]
  for d in range(max(1,q-W),q+W+1):common&=L[d]
  assert not common
  stat['too_wide']+=1
 k=1
 for c in range(1,C+1):
  while F(k)<c:k+=1
  a=k+1;u=1+div(c,W)
  assert k*W<=F(k)<=k*W+2*(k//2)
  assert 0<=u-a<=div(2*(k//2),W)<=k//2 and 2*u<3*a and bit(u)-bit(a) in (0,1)
  assert (u==a)==(c>F(u-2) if u>2 else True)
  stat['nonconstant']+=1;stat['same']+=a==u;stat['bit_gap']+=bit(u)-bit(a)
  stat[tag]+=1
 return stat
# Independent arbitrary set partitions on A. For B solve minimum subset
# cover by DP. No interval, threshold, formula or predicted K in this solver.
@lru_cache(None)
def exact(L):
 H=len(L)-1
 if all(v&L[1] for v in L[1:]):
  v=L[1]
  for x in L[2:]:v&=x
  if v:return 1
 full=(1<<H)-1
 @lru_cache(None)
 def choices(A):
  v=[-1]*H
  for a in range(H):
   if A>>a&1:
    for b in range(a,H):v[b]&=L[b+1-a]
  if 0 in v:return 0
  ok=0;sub=[-1]*(1<<H)
  for mask in range(1,1<<H):
   x=mask&-mask;sub[mask]=sub[mask-x]&v[x.bit_length()-1]
   if sub[mask]:ok|=1<<mask
  return ok
 @lru_cache(None)
 def cover(allowed,rest):
  if not rest:return 0
  if allowed>>rest&1:return 1
  x=rest&-rest;sub=rest-x;best=H+1
  while True:
   if allowed>>(sub+x)&1:best=min(best,1+cover(allowed,rest^sub^x))
   if best==2 or not sub:break
   sub=(sub-1)&(rest-x)
  return best
 best=H
 def visit(rest,allowed,n):
  nonlocal best
  if not rest:best=min(best,max(n,cover(allowed,full)));return
  if n+1>=best:return
  x=rest&-rest;sub=rest-x
  while True:
   a=sub+x;ok=allowed&choices(a)
   if ok:visit(rest^a,ok,n+1)
   if not sub:break
   sub=(sub-1)&(rest-x)
 visit(full,-1,0)
 return best
def small():
 n=0;nonconst=0
 for m,R in product(range(1,25),range(13)):
  L=masks(m,R,10);z=model(m,R)
  for H in range(1,11):
   # normalize all permitted job-count sets by one common translation
   shift=min((v&-v).bit_length()-1 for v in L[1:H+1])
   a=exact(tuple(v>>shift for v in L[:H+1]))
   if z and z[1]<=H:
    T,q,W,F,*_=z;c=H-q+1
    assert a==1+next(k for k in range(1,c+1) if F(k)>=c)
    nonconst+=1
   else:assert a==1
   n+=1
 print('original arbitrary partitions:',n,nonconst,exact.cache_info(),flush=True)
if __name__=='__main__':
 st=Counter()
 for m,R in product(range(1,61),range(41)):st.update(raw(m,R,120))
 print('raw cells and finite counts',st,flush=True)
 small()
