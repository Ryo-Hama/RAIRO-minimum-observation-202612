from compare import model, count
import sys
if len(sys.argv)>1:
 sys.path.insert(0,sys.argv[1])
 from closed_12_2_6 import minimum
 n=0
 for m in range(1,61):
  for r in range(41):
   z=model(m,r)
   for h in range(1,121):
    assert minimum(m,h,r)==count(z,h)[0],(m,h,r)
    n+=1
 print(n,'closed form comparisons passed')
def replay(A,B):
 assert sum(A)==sum(B)==22
 def expand(s):return [i for i,w in enumerate(s) for _ in range(w)]
 cells={}
 for a,i in enumerate(expand(A)):
  for b,j in enumerate(expand(B),1):
   if a>=b:continue
   costs=[sum(range(a+1,a+15-x))+sum(range(b+1,b+1+x)) for x in range(15)]
   opt=min(costs)
   t=cells.setdefault((i,j),[0]*15)
   for x,c in enumerate(costs): t[x]=max(t[x],c-opt)
 return max(map(min,cells.values()))
for A,B,v in [([5,5,4,8],[8,4,5,5],4),([4,4,4,2,8],[8,4,4,4,2],4),([6,5,11],[11,6,5],6)]:
 loss=replay(A,B)
 print(A,B,loss)
 assert loss==v
