from validate import *
from random import Random
rng=Random(1291)
count=Counter()
def probe(m,R):
 z=model(m,R)
 if z is None:return
 T,q,W,F,tag,X,Y=z
 # For full W-blocks let j be the B index minus the A index.
 # A violation needs Y-W < jW < W-X. Test the first possible j.
 for x,y in zip(X,Y):
  j=(y-W)//W+1
  assert W-j*W<=x or W+j*W<=y
  count['thresholds']+=1
  if x<0:count['negative_X']+=1
 for k in (1,2,3,4,5,8,9,99,100,10**30,10**30+1):
  assert k*W<=F(k)<=k*W+2*(k//2)
  for C in (F(k), (F(k-1) if k>1 else 0)+1):
   U=1+div(C,W)
   assert k+1<=U<=k+1+div(2*(k//2),W) and 2*U<3*(k+1)
   assert bit(U)-bit(k+1) in (0,1)
   count['length_tests']+=1
 count[tag]+=1
for R in range(201):
 for m in range(1,201):probe(m,R)
for i in range(2500):
 D=rng.randint(2,4000)
 R=rng.choice([(D*D-3+3)//4,((D+1)**2-4)//4])
 D=isqrt(4*R+3)
 T=rng.choice([1,2,max(1,D//2),D-1,D,D+1,D+D//2,2*D,3*D])
 probe(2*T+D+i%2,R)
for n in [1,2,3,10**6,10**100]:
 T,q,W,F,*_=model(6,1)
 assert q==5 and W==2 and F(2*n)==6*n and F(2*n-1)<6*n
 assert 1+div(6*n,W)==3*n+1
print(count)
def cell(m,R,aa,bb):
 L=masks(m,R,max(bb));gaps=sorted({b-a for a in aa for b in bb if b>a})
 common=-1
 for d in gaps:common&=L[d]
 print('expected infeasible variant',m,R,gaps,'extreme masks',bin(L[gaps[0]]),bin(L[gaps[-1]]))
 assert common==0
cell(5,1,range(4),range(5,7))
# Equal but nonuniform partitions [4,1,4]. Compare right A with left B? 
# u=e-n=-1 when left A ends at 4 and right B starts at 5.
assert model(13,2)[1:3]==(7,4)
cell(13,2,range(4),range(12,16))
