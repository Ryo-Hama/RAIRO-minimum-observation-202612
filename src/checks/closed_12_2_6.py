"""Closed common budget. For arbitrary asymmetric caps use region()."""
from math import isqrt
from verify_12_2_4 import params,ceil,Ksat,jmin,construct
def index(D,T,S,R):
 # first positive h with p_h+q_h <= 2q_T
 E=4*T+2*D-2*S
 B=E-D-1
 h=(B+isqrt(B*B+12*R))//6+1
 return T-(h if h<=D//2 else max(D//2+1,ceil(E,4)))

def data(m,R):
 D,T,p,S,_,sat=params(m,1,R)
 def y(t):
  h=T-t
  return 2*t+(2*D if 2*h>D else D+h+R//h)-S
 def x(t):return S-2*t
 if not T or sat or R==0:return 'sat',D,0,0
 if T>D:
  if D%2==0 and y(D)==2*D+1:return 'minus',D,0,0
  return 'tile',D,D+1+(D%2==0),D+1-(D%2==0)
 r=index(D,T,S,R)
 P,b=x(r),y(r)
 if r+1<T and y(r+1)==P-1:return 'tile',D,P,P-1
 if b>=P-1:return 'tile',D,P+2,b
 return 'tile',D,P,P
def cap(m,R,k):
 z,D,h,g=data(m,R)
 if k==0:return 0
 if z=='sat':return 2*(k*((D//2)*(D//2+1)+((D+1)//2)*((D+1)//2+1))//(D+1))
 if z=='minus':return k*(D+1)-1
 return (k//2)*(h+g)+(k%2)*single(h,g)
def minimum(m,H,R):
 D,T,p,S,C,sat=params(m,H,R)
 if C==0:return 1
 z,D,h,g=data(m,R)
 if z=='sat':return Ksat(D,ceil(C,2))
 if z=='minus':return 1+ceil(C+1,D+1)
 return 1+2*(C//(h+g))+int(C%(h+g)>0)+int(C%(h+g)>single(h,g))
def witness(m,R,k):
 z,D,h,g=data(m,R)
 if z=='minus':return [D+1]*(k-1)+[D],[D]+[D+1]*(k-1)
 if z=='tile':return [h,g]*(k//2)+[single(h,g)]*(k%2),[g,h]*(k//2)+[single(h,g)]*(k%2)
 raise ValueError()
def single(h,g):return (h+g)//2-int(h-g==2)

def codes(m,H,R):
 D,T,p,S,C,sat=params(m,H,R)
 if not C:return [0]*H,[0]*H
 k=minimum(m,H,R)-1
 if R==0:
  return [min(k,x//S) for x in range(H)],[max(0,(x-p)//S) for x in range(1,H+1)]
 if sat:return construct(m,H,R,k+1,k+1)
 a,b=witness(m,R,k)
 def labels(seq):return [j for j,w in enumerate(seq) for _ in range(w)][:C]
 return labels(a)+[k]*(H-C),[0]*(H-C)+[v+1 for v in labels(b)]
def region(m,H,R,i,j):
 if min(i,j)<1:return False
 D,T,p,S,C,sat=params(m,H,R)
 if C==0:return True
 I,J=sorted((i-1,j-1))
 if I*S<C:return False
 if i==j:return i>=minimum(m,H,R)
 if T==1 or not R:return True
 if sat:return J>=jmin(D,ceil(C,2),I)
 if T==2:
  if R==1:return 2*I+J>=2*ceil(C,2)
  if R==3:return 6*I+3*J>=2*C
  return (S-4)*I+2*J>=C
 if (R,T) in [(2,3),(3,4)]:
  return 2*ceil(C,2)<=3*I+J
 if (R,T)==(3,3):
  return 2*C<=min(5*I+3*J,9*I+J)
 return staircase(m,H,R,I,J)
def staircase(m,H,R,I,J):
 # Small cases only. Max-min over monotone staircases, by difference constraints.
 from itertools import combinations_with_replacement,product
 from verify_12_2 import thresholds
 D,T,p,S,C,sat=params(m,H,R)
 I=min(I,C);J=min(J,C)
 if min(I,J)*S<C:return False
 if I==C:return True
 z=[(S+p-x,y-p-S) for x,y in reversed(list(thresholds(m,H,R))) if y<=H]
 # a_0=b_0=0 and a_I=b_J=C
 A=[0]+list(range(1,I))+[I+J-1]
 B=[0]+list(range(I,I+J-1))+[I+J-1]
 n=I+J
 base=[(0,n-1,C),(n-1,0,-C)]
 for s in (A,B):
  for x,y in zip(s,s[1:]):base.extend([(x,y,S),(y,x,-1)])
 def feasible(edges):
  v=[0]*n
  for _ in range(n):
   changed=False
   for x,y,d in edges:
    if v[y]>v[x]+d:v[y]=v[x]+d;changed=True
   if not changed:return True
  return False
 def rec(u,base,lb):
  if u==len(z):return True
  x,y=z[u]
  for w in combinations_with_replacement(range(J+1),I):
   if any(v<l for v,l in zip(w,lb)):continue
   ed=base.copy()
   for a,v in enumerate(w):
    if v:ed.append((A[a],B[v],y))
    if v<J:ed.append((B[v],A[a+1],x))
   if feasible(ed) and rec(u+1,ed,w):return True
  return False
 return rec(0,base,[0]*I)
