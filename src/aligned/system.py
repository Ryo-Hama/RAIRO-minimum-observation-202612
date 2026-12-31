"""Create the dispatch schematic using Inkscape and Noto Sans CJK JP."""
from pathlib import Path
import subprocess
for ja in (False,):
    out='system_ja' if ja else 'system'
    a=['<svg xmlns="http://www.w3.org/2000/svg" width="552" height="169" viewBox="-12 0 552 169">','<defs><marker id="arr" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0 0 6 3 0 6Z" fill="#23384a"/></marker></defs>']
    def txt(x,y,en,jp,b=False,s=13):
        a.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Noto Sans CJK JP" font-size="{s}" font-weight="{700 if b else 400}" fill="#132d42">{jp if ja else en}</text>')
    def box(x,y,w,h,color):
        a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" stroke="#23384a" stroke-width="1.3" fill="{color}"/>')
    def arrow(d,dash=False):
        k='stroke-dasharray="5 3"' if dash else ''
        a.append(f'<path d="{d}" fill="none" stroke="#23384a" stroke-width="1.4" {k} marker-end="url(#arr)"/>')
    box(3,3,368,29,'#f4f6f8')
    txt(187,22,'Queue selector   •   order only (A before B)','選択部　順位のみを共有（A が先に空く）',True)
    for y,r,x,n in [(52,'A','a','m − r'),(119,'B','b','r')]:
        box(3,y,152,46,'#e7f1f4')
        txt(79,y+18,'Server '+r,'サーバ '+r,True,14)
        txt(79,y+36,'Encode workload '+x,'負荷 '+x+' を符号化')
        arrow(f'M155 {y+23} H251')
        txt(203,y+15,'Report '+r,'報告 '+r,True)
        arrow(f'M371 {y+23} H423')
        box(424,y,113,46,'#fff')
        txt(480,y+18,'To '+r,r+' へ',True)
        txt(480,y+36,n+' jobs',n+' 件')
    arrow('M79 32 V52',True);arrow('M18 32 V41 H-8 V110 H79 V119',True)
    arrow('M310 32 V52',True)
    box(251,52,120,113,'#d2e3eb')
    txt(311,88,'Dispatcher','配分器',True,14)
    txt(311,111,'Split a batch','一括配分')
    txt(311,130,'of m jobs','合計 m 件')
    a.append('</svg>')
    Path(out+'.svg').write_text(''.join(a))
    subprocess.run(['inkscape',out+'.svg','--export-text-to-path','--export-filename='+out+'.pdf'],check=True)
