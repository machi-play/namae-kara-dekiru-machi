#!/usr/bin/env python3
"""Paddies in spring: the two pale bars on the water (meant as the sky's sheen) read as stray white sticks (later_list 309).
v1: they are gone; the water is plain, as a flooded paddy seen from above usually reads
usage: fix_paddysheen.py --src IN -o OUT  |  --check --src IN"""
import argparse,sys
MAIN='/home/user/name-town/index.html'
A="        /* the sheen: on the row boundaries, clear of the ridges */if(S==='春')[[.12,1],[-.16,3]].forEach(([u,g])=>box(.28,.004,.02,(xi0+xi1)/2+u,ty+SH,zi0+(g+1)*(zi1-zi0)/nR,'#e4f4f0',{},0,false))}"
def apply(t):
    if t.count(A)!=1: sys.exit('anchor x%d'%t.count(A))
    return t.replace(A,"        }")
p=argparse.ArgumentParser();p.add_argument('--src',default=MAIN);p.add_argument('-o');p.add_argument('--check',action='store_true')
a=p.parse_args();t=open(a.src,encoding='utf8').read()
if a.check: apply(t);print('check ok');sys.exit()
if not a.o or a.o==MAIN: sys.exit('refusing: give -o, never the main file')
open(a.o,'w',encoding='utf8').write(apply(t));print('wrote',a.o)
