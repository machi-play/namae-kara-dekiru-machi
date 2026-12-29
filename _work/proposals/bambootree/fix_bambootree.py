#!/usr/bin/env python3
"""竹林のそばに木を置かない：竹林のとなり（ななめも）の木の区画は、木を植えずに芝生のままにする。
usage: fix_bambootree.py --src IN -o OUT | --check [--src IN]"""
import argparse,os,sys
MAIN='/home/user/name-town/index.html'
OLD="q=>({k:'bam',sd:Math.floor(q()*1e6)}));"
NEW=OLD+"/* [bamtree] no tree stands beside the grove (a cell next to it, also on the diagonal, keeps its lawn) */if(T.fx.has('bamboo'))all.forEach(c=>{if(c.o?.k==='t'&&[-1,0,1].some(a=>[-1,0,1].some(b=>C[c.i+a]?.[c.j+b]?.o?.k==='bam')))delete c.o});"
ap=argparse.ArgumentParser();ap.add_argument('--src',default=MAIN);ap.add_argument('-o');ap.add_argument('--check',action='store_true')
a=ap.parse_args();t=open(a.src,encoding='utf-8').read()
OLD2="c.rail||DZ.has(c)||SZ.has(c))return -1e9"
NEW2="c.rail||DZ.has(c)||SZ.has(c)||[-1,0,1].some(a=>[-1,0,1].some(b=>C[c.i+a]?.[c.j+b]?.o?.k==='bam'))/* [bamtree] nor a plot beside the bamboo grove */)return -1e9"
s=t
for o,n in ((OLD,NEW),(OLD2,NEW2)):
    if s.count(o)!=1:sys.exit('anchor count %d: %s'%(s.count(o),o[:50]))
    s=s.replace(o,n)
if a.check:print('check ok');sys.exit()
if not a.o:sys.exit('need -o')
if os.path.abspath(a.o).startswith('/home/user/name-town'):sys.exit('refuse to write main')
open(a.o,'w',encoding='utf-8').write(s);print('wrote',a.o)
