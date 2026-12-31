"""Python 3.10+. Exact one-round message tradeoff and independent checks."""
from math import isqrt
from itertools import product
def thresholds(m,H,R):
    D=isqrt(4*R+3)
    for i in range(1,(m-D)//2+1):
        p=m-D-2*i+1
        q=m+1-(2*i-D if 2*i>D else i-R//i)
        yield p,q

