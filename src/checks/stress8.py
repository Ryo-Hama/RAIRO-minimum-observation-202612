import closed_12_2_6 as old
from math import isqrt
from random import Random
from itertools import accumulate,product
from collections import Counter
assert __debug__
rng=Random(1228)
def check(R,T,k):
 D=isqrt(4*R+3);m=2*T+D+rng.randrange(2);p=m-D-2*T+1
 def s(h):return 2*D if 2*h>D else D+h+R//h
 S=s(T)
 def y(t):return 2*t+s(T-t)-S
 def x(t):return S-2*t
 U=old.cap(m,R,k);H=U+p+S-1
 assert old.minimum(m,H,R)==k+1 and old.minimum(m,H+1,R)==k+2
 if T<=D:
  t=old.index(D,T,S,R)
  assert 0<=t<T and y(t)<=x(t) and (t+1==T or y(t+1)>x(t+1))
  P=x(t);tag='A'+str(1 if t+1<T and y(t+1)==P-1 else 2 if y(t)==P else 3 if y(t)==P-1 else 4)
 else:tag='B'+str(D%2)+str(min(2,s(T-D)-2*D))
 if T>D and s(T-D)==2*D:
  w,r=divmod(U//2,k);a=[2*w]*(k-r)+[2*w+2]*r;b=a[::-1]
 else:a,b=old.witness(m,R,k)
 assert sum(a)==sum(b)==U and min(a+b)>0 and max(a+b)<=S
 for e,w in zip(accumulate(a),a):
  for f,v in zip(accumulate(b),b):
   t=max(0,(S-e+f-v)//2+1)
   assert t>=T or f-e+w<=y(t),(R,T,k,e,w,f,v,t)
 return tag
c=Counter()
for R in range(1,1001):
 D=isqrt(4*R+3)
 for T in range(1,2*D+2):c[check(R,T,1+(T+R)%8)]+=1
for _ in range(20000):
 n=rng.getrandbits(rng.choice([10,32,128,512]))+2
 R=(n*n)//4+rng.choice([0,1,n//4,n//2-1])
 D=isqrt(4*R+3)
 T=rng.choice([1,2,D//2,D,D+1,D+2,D+D//2-1,D+D//2,2*D,rng.randrange(1,2*D)])
 c[check(R,T,rng.randint(1,12))]+=1
print('capacities and witnesses',sum(c.values()),c,flush=True)
# T15: direct simultaneous parsing of overlapping intervals. Cost = maximum length.
for R,T,th in [(2,3,[(6,0),(4,2),(2,4)]),(3,4,[(6,0),(4,2),(2,4),(0,7)]),(3,3,[(6,0),(4,2),(2,5)])]:
 N=60;dp=[[{} for j in range(N+1)] for i in range(N+1)]
 O=(0,0,0,0);dp[0][0][O]=0
 for i,j in product(range(N+1),repeat=2):
  for (u,v,h,g),z in dp[i][j].items():
   ii=i+(u==0);jj=j+(v==0)
   if max(ii,jj)>N:continue
   for a in ([u] if u else range(1,7)):
    for b in ([v] if v else range(1,7)):
     if any(a+g>x and b+h>y for x,y in th):continue
     d=min(a,b);key=(a-d,b-d,h+d if a>d else 0,g+d if b>d else 0)
     q=dp[ii][jj];q[key]=max(q.get(key,0),z+d)
  if i*j:
   l,r=sorted([i,j]);pred=min(6*l,(5*l+3*r)//2,(9*l+r)//2) if (R,T)==(3,3) else min(6*l,2*((3*l+r)//2))
   assert dp[i][j].get(O,0)<=pred
 # prefix maxima separately
 best=[[0]*(N+1) for _ in range(N+1)]
 for i,j in product(range(1,N+1),repeat=2):
  l,r=sorted([i,j]);pred=min(6*l,(5*l+3*r)//2,(9*l+r)//2) if (R,T)==(3,3) else min(6*l,2*((3*l+r)//2))
  best[i][j]=max(dp[i][j].get(O,0),best[i-1][j],best[i][j-1])
  assert best[i][j]==pred,(i,j,R,T,pred,best[i][j])
 print('Unequal limits',R,T,N*N)
for p,q,table in [(5,3,[(0,0,0)]*2+[(0,1,0),(0,3,0),(2,3,0),(3,3,1)]),(9,1,[(0,0,0)]*4+[(0,1,0),(1,1,1)])]:
 for W in product(range(1,7),repeat=4):
  x=0;counts=Counter()
  for w in W:
   assert sum(table[w-1])>=2*w-p
   for a,b,v in zip((6,4,2),(0,2,5),table[w-1]):
    if v:
     assert -1<=w-a<=b<w
     for z in range(x+w-a,x+b+1):counts[z]+=v
   x+=w
  assert max(counts.values(),default=0)<=q
 print('weight',p,q,6**4)
