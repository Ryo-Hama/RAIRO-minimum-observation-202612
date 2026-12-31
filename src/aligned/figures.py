from compare import count,model
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as p
from matplotlib.patches import Rectangle
mpl.rcParams.update({'pdf.fonttype':42,'font.size':8.5,'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','axes.linewidth':.65})
f,a=p.subplots(figsize=(4.65,1.94));f.subplots_adjust(left=.14,bottom=.24,right=.97,top=.84)
a.axhline(4,color='.35',ls='--',lw=.85)
for dx,ys,h,mark,fill in [(-.059,[5,4,4,3],22,'o','white'),(.059,[5,5,5,3],23,'s','black')]:
 assert ys==[count(model(14,r),h)[0] for r in range(3,7)]
 a.plot([i+dx for i in range(3,7)],ys,marker=mark,mfc=fill,color='black',ms=5,ls='none',label=f'$H={h}$')
a.set(xticks=range(3,7),yticks=[3,4,5],ylim=(2.66,5.35),xlim=(2.7,6.31),xlabel='Loss budget $R$',ylabel='Alphabet size $K^*$')
a.legend(ncol=2,loc='lower center',bbox_to_anchor=(.5,.94),frameon=False)
a.spines[['right','top']].set_visible(False)
for pt,txt,pos in [((3.94,4),'First feasible, $H=22$',(3.7,3.17)),((6.06,3),'First feasible, $H=23$',(5.60,3.56))]:
 a.text(*pos,txt,ha='center',va='center',fontsize=7.6)
 a.annotate('',pt,xytext=(pt[0],pos[1]+(.1 if pt[0]<5 else -.1)),arrowprops=dict(arrowstyle='->',lw=.7,shrinkB=3.3))
f.savefig('fig1.pdf')
def panel(height,xmax,ymax):
 global f,a
 f,a=p.subplots(figsize=(4.88,height));f.subplots_adjust(0,0,1,1);a.axis('off');a.set(xlim=(-3.3,xmax),ylim=(0,ymax))
def row(label,y,widths,labels,shade=(),offset=0,scale=1):
 a.text(-.38,y,label,ha='right',va='center')
 x=offset
 for i,(w,txt) in enumerate(zip(widths,labels)):
  a.add_patch(Rectangle((x,y-.31),w*scale,.62,ec='k',fc='.84' if i in shade else 'white',lw=.8))
  a.text(x+w*scale/2,y,txt,ha='center',va='center',fontsize=8)
  x+=w*scale
panel(2.84,22.2,8.2)
a.text(-3.15,7.67,'Workloads before translation',weight='bold')
row('A',6.96,[5,5,4,8],['0–4','5–9','10–13','14–21'],[3])
row('B',6.12,[8,4,5,5],['1–8','9–12','13–17','18–22'],[0])
a.text(-3.15,5.06,'Retained intervals in common coordinates',weight='bold')
row('$a$',4.31,[5,5,4],['0–4','5–9','10–13'],scale=1.55)
row('$b-9$',3.47,[4,5,5],['0–3','4–8','9–13'],scale=1.55)
a.text(-3.15,2.37,'Incompatible first intervals',weight='bold')
for y,lab in [(1.56,'$a$'),(.73,'$b-9$')]:row(lab,y,[5],['0–4'],scale=1.55)
a.text(8.65,1.52,'$e-n=5>X_2=4$',va='center');a.text(8.65,.71,'$f-l=5>Y_2=4$',va='center')
f.savefig('fig2.pdf')
panel(1.45,20.3,4.4)
row('A',3.18,[6,4],['Width 6','Width 4'],[0],scale=2)
row('B',1.12,[4,6],['Width 4','Width 6'],[1],scale=2)
for x,y,z,txt,tx in [(1,2.85,1.45,'First point of A',1.57),(19,1.45,2.85,'Last point of B',11.55)]:
 a.annotate('',(x,z),(x,y),arrowprops=dict(arrowstyle='-|>',lw=1,color='k'));a.text(tx,2.13,txt,va='center',fontsize=7.9)
for x in range(10):a.text(2*x+1,4.03,str(x),ha='center',va='center',fontsize=7.5)
a.text(-.38,4.03,'Index',ha='right',va='center',fontsize=7.5)
a.text(10,.23,'Each pair has total width 10.',ha='center',va='center',fontsize=8)
f.savefig('fig3.pdf')
