"""Python 3.10+; no dependencies beyond verify_12_2.py (included)."""
from math import isqrt
def ceil(n,d):return -(-n//d)
def params(m,H,R):
    assert m>=1 and H>=1 and R>=0
    D=isqrt(4*R+3)
    T=max(0,(m-D)//2)
    p=m-D-2*T+1
    def gap(h):return 2*D if 2*h>D else D+h+R//h
    S=gap(T) if T else 0
    C=max(0,H-p-S+1) if T else 0
    sat=T>D and gap(T-D)==2*D
    return D,T,p,S,C,sat

def jmin(D,c,I):
    if c>D*I:return None
    return max([ceil(c,D)]+[ceil((D+1)*c-a*(a+1)*I,(D-a)*(D-a+1)) for a in range(1,D)])
def Ksat(D,c):
    a=D//2;b=D-a
    return ceil((D+1)*c,a*(a+1)+b*(b+1))+1
def widths(D,c,I):
    if not c:return []
    I=min(I,c)
    a,r=divmod(c,I)
    return [a]*(I-r)+[a+1]*r
def construct(m,H,R,i,j):
    D,T,p,S,C,sat=params(m,H,R)
    assert sat
    if not C:return [0]*H,[0]*H
    c=ceil(C,2)
    assert jmin(D,c,i-1) is not None and j>=1+jmin(D,c,i-1)
    def labels(w):return [k for k,d in enumerate(w) for _ in range(d)]
    A=labels(widths(D,c,i-1)+[D])
    B=labels([D]+widths(D,c,j-1)[::-1])
    return [A[min(len(A)-1,a//2)] for a in range(H)],[B[max(0,(b-p)//2)] for b in range(1,H+1)]

