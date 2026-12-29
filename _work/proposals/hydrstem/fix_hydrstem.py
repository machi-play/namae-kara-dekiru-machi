#!/usr/bin/env python3
"""アジサイの茎：花が葉の上に長い茎で突き出さないようにする。
--variant 1 茎の高さをそろえて低く（花が葉のすぐ上に乗る）
--variant 2 茎はそのまま、花のすぐ下に葉をそえて茎を隠す
--variant 3 両方
usage: fix_hydrstem.py --variant N --src IN -o OUT | --check [--src IN]"""
import argparse,os,sys
MAIN='/home/user/name-town/index.html'
A1_OLD="hh=h*(.62+.38*q())*(k<2?1.08:1)"
A1_NEW="hh=h*(.7+.2*q())"
A2_OLD="tips.forEach(([e,a],k)=>{[.3,.5,.7,.88].forEach((t,j)=>{"
A2_NEW="tips.forEach(([e,a],k)=>{[.3,.5,.7,.88,.97].forEach((t,j)=>{"
A2b_OLD="[0,Math.PI].forEach(f=>this.leaf(p[0],p[1],p[2],(.05-.012*t)*(sp?.8:1),-(yw+f),.15+.25*t,lc[(k+j)%2]))})});"
A2b_NEW="[0,Math.PI].forEach(f=>this.leaf(p[0],p[1],p[2],(j>3?.042:.05-.012*t)*(sp?.8:1),-(yw+f),j>3?.3:.15+.25*t,lc[(k+j)%2]))})});"
def edits(v):
    E=[]
    if v in(1,3):E.append((A1_OLD,A1_NEW))
    if v in(2,3):E+= [(A2_OLD,A2_NEW),(A2b_OLD,A2b_NEW)]
    return E
ap=argparse.ArgumentParser();ap.add_argument('--variant',type=int,default=1);ap.add_argument('--src',default=MAIN);ap.add_argument('-o');ap.add_argument('--check',action='store_true')
a=ap.parse_args();t=open(a.src,encoding='utf-8').read()
for v in ([1,2,3] if a.check else [a.variant]):
    s=t
    for o,n in edits(v):
        c=s.count(o)
        if c!=1:sys.exit(f'anchor count {c} (variant {v}): {o[:60]}')
        s=s.replace(o,n)
    if a.check:continue
    if not a.o:sys.exit('need -o')
    if os.path.abspath(a.o).startswith('/home/user/name-town'):sys.exit('refuse to write main')
    open(a.o,'w',encoding='utf-8').write(s);print('wrote',a.o)
if a.check:print('check ok')
