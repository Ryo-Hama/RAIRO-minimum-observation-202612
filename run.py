"""Reproduce the study in a fresh output directory. No network access needed."""
import argparse, sys, os, subprocess, gzip, hashlib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).resolve().parent
steps={'checks':'audit8 stress8 coverage check_examples_12_3','aligned':'compare limits audit fields asymmetric ties classes validate stress'}
def digest(p):
    with (gzip.open if p.suffix=='.gz' else open)(p,'rb') as f:
        return hashlib.sha256(f.read().replace(b'\r\n',b'\n')).hexdigest()
def execute(job):
    folder,name=job
    script=root/'src'/folder/(name+'.py')
    args=[sys.executable,'-B',str(script)]
    if name=='audit': args.append(str(root/'src/checks'))
    print('Running',name,flush=True)
    with (out/(name+'.log')).open('wb') as log:
        subprocess.run(args,stdout=log,check=True,cwd=out,env={**os.environ,'PYTHONHASHSEED':'0','PYTHONUTF8':'1','SOURCE_DATE_EPOCH':'0'})
if __name__=='__main__':
    if not __debug__ or os.getenv('PYTHONOPTIMIZE'):sys.exit('Assertions must be enabled.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=root/'output')
    parser.add_argument('--jobs',type=int,default=1)
    parser.add_argument('--plots',action='store_true',help='Also render Figures 2 to 5')
    parser.add_argument('--system',action='store_true',help='Also render Figure 1 with Inkscape')
    parser.add_argument('--quick',action='store_true',help='Only main grid and selected examples')
    opt=parser.parse_args()
    out=opt.out.resolve()
    out.mkdir(parents=True,exist_ok=False)
    jobs=[(d,n) for d,s in steps.items() for n in s.split() if not opt.quick or n in ['compare','limits','fields','ties','check_examples_12_3']]
    with ThreadPoolExecutor(max_workers=opt.jobs) as pool:
        list(pool.map(execute,jobs))
    ref=root/'reference'
    def tables(path):return {p.name for p in path.glob('*.csv*')}
    if not opt.quick and tables(out)!=tables(ref):sys.exit('Missing or unexpected tables')
    for name in sorted(tables(out)):
        if digest(out/name)!=digest(ref/name):sys.exit('Mismatch: '+name)
    print('Verified',len(tables(out)),'numerical files.')
    if opt.plots:
        execute(('aligned','figures'))
        execute(('aligned','plot'))
        for a,b in [('fig1','4'),('fig2','2'),('fig3','3'),('comparison','5')]:
            (out/(a+'.pdf')).rename(out/('Figure'+b+'.pdf'))
    if opt.system:
        execute(('aligned','system'))
        (out/'system.pdf').rename(out/'Figure1.pdf')
    print('Done:',out)
