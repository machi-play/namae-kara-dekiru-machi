#!/usr/bin/env python3
"""Car head lamps a little softer at dusk/night (later_list 268).
v1: head-lamp glow 3/4 as bright, a little smaller (.28 -> .24)
v2: head-lamp glow just over half as bright, smaller (.28 -> .2)
usage: fix_carlamp.py --variant 1|2 --src IN -o OUT   |  --check --src IN"""
import argparse,sys
MAIN='/home/user/name-town/index.html'
A1="const headMat=glowMat.clone(),tailMat=glowMat.clone();tailMat.color.set('#ff2a14');"
A2="const sp=new THREE.Sprite(headMat);sp.scale.setScalar(.28/sc);"
V={1:(.75,.24),2:(.55,.2)}
def apply(t,v):
    op,s=V[v]
    for a in (A1,A2):
        if t.count(a)!=1: sys.exit('anchor count %d: %s'%(t.count(a),a[:60]))
    t=t.replace(A1,A1+"headMat.opacity=%s;/* [carlamp] the head lamps glow softly, not as bright as a street lamp */"%op)
    t=t.replace(A2,"const sp=new THREE.Sprite(headMat);sp.scale.setScalar(%s/sc);"%s)
    return t
p=argparse.ArgumentParser();p.add_argument('--variant',type=int,default=1,choices=[1,2]);p.add_argument('--src',default=MAIN);p.add_argument('-o');p.add_argument('--check',action='store_true')
a=p.parse_args();t=open(a.src,encoding='utf8').read()
if a.check:
    [apply(t,v) for v in V];print('check ok');sys.exit()
if not a.o or a.o==MAIN: sys.exit('refusing: give -o, never the main file')
open(a.o,'w',encoding='utf8').write(apply(t,a.variant));print('wrote',a.o)
