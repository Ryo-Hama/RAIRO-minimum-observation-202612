"""Rebuild all tables. Python 3.10+, no external dependencies. Run with assertions on."""
from model import model, bit, div, isqrt
import csv,gzip
from collections import Counter
from fractions import Fraction
assert __debug__
def write(name,head,rows):
 with open(name+'.csv','w',newline='') as f:
  out=csv.writer(f);out.writerow(head.split());out.writerows(rows)
def gap(tag,k,D):
 return {'zero':0,'short1':k//2,'short2':2*(k//2),'short3':k//2,'short4':0,'odd':0,'even0':2*((k*D)//(2*(D+1))),'even1':k-1,'even2':2*(k//2)}[tag]
def count(z,H):
 if not z or H<z[1]:return 1,1,0
 t,q,w,F,*_=z
 c=H-q+1
 # compare inverse of capacity with a direct search
 k=div(c,w+1)
 while F(k)<c:k+=1
 u=div(c,w)
 assert (k==u)==(u==1 or F(u-1)<c)
 return k+1,u+1,c
def independent(m,r,H):
 # full loss masks computed from lists of completion times
 costs=[]
 for d in range(1,H+1):
  row=[sum(range(1,m-x+1))+sum(range(d+1,d+x+1)) for x in range(m+1)]
  limit=min(row)+r
  ok=[x for x,v in enumerate(row) if v<=limit]
  costs.append((ok[0],ok[-1]))
 T=costs[0][0]
 q=next((i for i,(_,u) in enumerate(costs,1) if u<T),H+1)
 if q>H:return 1,1
 # largest allowed first common interval via direct gap endpoints
 w=0
 for a in range(min(H-q+1,q)):
  if costs[q-a-1][0]>costs[q+a-1][1]:break
  w=a+1
 return q,w
def run(M,L,P,detail=False):
 data=Counter();bits=Counter();dist=Counter();margins=[];mo=[];ratio=0;mx=[]
 if detail:
  file=gzip.open('grid.csv.gz','wt',newline='')
  out=csv.writer(file);out.writerow('m H R D T q C W branch optimal equal bits_opt bits_equal'.split())
 for m in range(1,M+1):
  last={}
  for r in range(P+1):
   z=model(m,r);D=isqrt(4*r+3)
   if not z:continue
   T,q,w,F,tag,*_=z
   if detail and q<=L:
    assert independent(m,r,L)==(q,min(w,L-q+1))
   regions=0
   for b in range(1,bit(L)+1):
    k=2**b-1; E=q-1+k*w;A=q-1+F(k)
    assert A-E==gap(tag,k,D)
    if E<last.get(b,0):mo.append((m,r,b,last[b],E))
    last[b]=E
    if detail and A>E and E<L:margins.append((m,r,b,tag,E,A,E+1,min(A,L)))
    regions+=max(0,min(A,L)-E)
   actual=0
   for H in range(q,L+1):
    a,u,c=count(z,H);B=bit(a);V=bit(u);d=u-a
    assert V-B in (0,1)
    assert (V>B)==((2**B-1)*w<c<=F(2**B-1))
    assert (d>0)==(c>(a-1)*w)
    if detail:out.writerow([m,H,r,D,T,q,c,w,tag,a,u,B,V])
    data[tag,'n']+=1;data[tag,'diff']+=int(d>0);data[tag,'save']+=V-B
    bits[B,'n']+=1;bits[B,'diff']+=int(d>0);bits[B,'save']+=V-B
    dist[d]+=1
    actual+=V-B
    if d>0 and u>ratio*a:ratio=Fraction(u,a);mx=[]
    if u==ratio*a:mx.append((m,H,r,a,u))
   assert regions==actual
 if detail:
  file.close()
  for name,d in [('branches',data),('bits',bits)]:
   rows=[]
   for x in sorted(set(i[0] for i in d)):
    n,u,v=[d[x,k] for k in ['n','diff','save']]
    rows.append([x,n,n-u,u-v,v,round(100*u/n,4),round(100*v/n,4)])
   write(name,'class N same symbol_only bit_saved pct_symbols pct_bits',rows);print(name,rows)
  write('windows','m R b branch H_eq H_opt first_H last_H_clipped',margins)
  write('symbol_gaps','delta count',sorted(dist.items()))
  print('max ratio',ratio,mx,'max additive',max(dist),'windows',len(margins),'nonmonotone',len(mo),mo[:3])
 n=sum(dist.values());u=n-dist[0];v=sum(t for (i,j),t in bits.items() if j=='save')
 print('grid',M,L,P,n,u,v,round(100*u/n,3),round(100*v/n,3))
 return [M,L,P,n,u,v,100*u/n,100*v/n]
def inverse():
 rows=[];summary=[];drops=[]
 for b in range(1,7):
  k=2**b-1;d=Counter();mx=[];largest=-1
  for m in range(1,61):
   # invert by running maximum covered H. No monotonicity assumption on equal widths.
   E=A=0;ee=[];aa=[]
   for r in range((m-1)**2//4+1):
    z=model(m,r)
    e=a=120
    if z:
     _,q,w,F,*_=z
     e=min(120,q-1+k*w);a=min(120,q-1+F(k))
    if e<E:drops.append((b,m,r,e,E))
    ee.extend([r]*max(0,e-E));aa.extend([r]*max(0,a-A))
    E=max(e,E);A=max(a,A)
    if E==120:break
   assert len(aa)==len(ee)==120
   for H,(i,j) in enumerate(zip(aa,ee),1):
    assert i<=j
    d[j-i]+=1
    if j-i>largest:largest=j-i;mx=[]
    if j-i==largest:mx.append((m,H,i,j))
    rows.append((m,H,b,i,j,j-i))
  summary.append((b,7200-d[0],largest,*mx[0]));print('inverse',summary[-1],d)
 print('drops',len(drops),drops[:4])
 write('inverse','m H b R_opt R_eq difference',rows);write('inverse_summary','b improved max_difference example_m example_H R_opt R_eq',summary)
if __name__=='__main__':
 tests=[(60,120,40),(60,60,40),(60,240,40),(60,120,10),(60,120,80),(30,120,40),(120,120,40)]
 write('sensitivity','m_max H_max R_max active symbol_saving bit_saving pct_symbols pct_bits',[run(*t,detail=i==0) for i,t in enumerate(tests)])
 inverse()
