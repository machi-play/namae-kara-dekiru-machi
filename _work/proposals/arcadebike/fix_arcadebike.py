#!/usr/bin/env python3
"""Shotengai: the parked bicycle in the lane is taken away (later_list 277: not wanted, and its wheels sank into the paving).
usage: fix_arcadebike.py --src IN -o OUT  |  --check --src IN"""
import argparse,sys
MAIN='/home/user/name-town/index.html'
A=("        {/* a parked bicycle */const bx=.17,bz=.75;[-1,1].forEach(s=>add(new THREE.TorusGeometry(.026,.004,6,16),'#2b2e36',bx,.056,bz+s*.035,{},false).rotation.y=Math.PI/2);"
   "rod(bx,.056,bz-.035,bx,.09,bz+.01,.003,'#3d78b0');rod(bx,.09,bz+.01,bx,.056,bz+.035,.003,'#3d78b0');B(.01,.006,.025,'#2b2e36',bx,.095,bz)}}")
def apply(t):
    if t.count(A)!=1: sys.exit('anchor x%d'%t.count(A))
    return t.replace(A,"      }")
p=argparse.ArgumentParser();p.add_argument('--src',default=MAIN);p.add_argument('-o');p.add_argument('--check',action='store_true')
a=p.parse_args();t=open(a.src,encoding='utf8').read()
if a.check: apply(t);print('check ok');sys.exit()
if not a.o or a.o==MAIN: sys.exit('refusing: give -o, never the main file')
open(a.o,'w',encoding='utf8').write(apply(t));print('wrote',a.o)
