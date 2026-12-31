"""Python >=3.10, no dependencies. Run without -O."""
from math import isqrt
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
  elif eta==1:F=lambda k:(D+1)*k-1 if k else 0
  else:F=lambda k:(D+1)*k-k%2
 assert F(1)==W
 return T,q,W,F,tag,X,Y
