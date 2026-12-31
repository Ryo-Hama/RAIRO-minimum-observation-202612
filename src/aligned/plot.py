import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as p
from model import model,bit
from compare import count
z=model(14,4)
h=list(range(9,91))
a,e,_=zip(*(count(z,x) for x in h))
fig,ax=p.subplots(2,1,figsize=(7,4.1),sharex=True,layout='constrained')
for i,y in enumerate(ax):
 for l,r in [(21,22),(37,42),(69,82)]:
  y.axvspan(l-.5,r+.5,color='#DAF1E2')
  if i:y.text((l+r)/2,5.36,f'{l}–{r}',ha='center',fontsize=9,color='#105e40')
 for v,c,sty,t in [(a,'#12436B','-','*'),(e,'#bb4812','--',r'_{\mathrm{eq}}')]:
  y.step(h,list(map(bit,v)) if i else v,where='mid',lw=1.8,color=c,ls=sty,label='$'+('B' if i else 'K')+t+'$')
 y.set_axisbelow(True);y.grid(axis='y',alpha=.25)
 y.spines[['right','top']].set_visible(False)
 y.legend(loc='lower right',bbox_to_anchor=(1,1.01),borderaxespad=0,frameon=False,ncol=2)
 y.set_xlim(8.5,90.5)
 y.set_yticks(range(1,6) if i else [2,6,10,14,18,22])
ax[1].set_ylim(.7,5.95);ax[1].set_xlabel('$H$')
fig.savefig('comparison.pdf')
