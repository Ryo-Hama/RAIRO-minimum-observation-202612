"""Table 6 and plotting coordinates for Figures 4 and 5."""
from compare import model,count,bit,write
z=model(14,4)
T,q,W,F,*_=z
rows=[]
for b in range(1,5):
    k=2**b-1
    lo,hi=q-1+k*W,q-1+F(k)
    assert count(z,lo)[1]<=k+1<count(z,lo+1)[1]
    assert count(z,hi)[0]<=k+1<count(z,hi+1)[0]
    rows.append((b,k,lo,hi))
assert rows==[(1,1,12,12),(2,3,20,22),(3,7,36,42),(4,15,68,82)]
write('limits','bits k H_eq H_opt',rows)
coords=[]
for fig,hs,rs in [(4,[22,23],range(3,7)),(5,range(9,91),[4])]:
    for h in hs:
        for r in rs:
            a,e,_=count(model(14,r),h)
            coords.append((fig,14,h,r,a,e,bit(a),bit(e)))
write('coordinates','figure m H R optimal equal bits_opt bits_equal',coords)
