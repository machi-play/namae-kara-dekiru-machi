#!/usr/bin/env python3
"""Zoo water (the elephant's pool, the other pools and the duck pond) catch less light (later_list 269).
The water was nearly mirror-glossy (roughness .15), so the sun made a big white highlight on it.
v1: roughness .45 (a soft sheen, like still muddy water)
v2: roughness .6 and the colour a touch deeper (matte, like a real elephant wallow)
usage: fix_zoopool.py --variant 1|2 --src IN -o OUT  |  --check --src IN"""
import argparse,sys
MAIN='/home/user/name-town/index.html'
A="color:night?'#2d5a78':col,roughness:.15,metalness:0}"
B={1:"color:night?'#2d5a78':col,roughness:.45,metalness:0}",
   2:"color:night?'#2d5a78':new THREE.Color(col).multiplyScalar(.85),roughness:.6,metalness:0}"}
A2="color:night?'#3a5f9a':'#6fc3e8',roughness:.1}"
B2={1:"color:night?'#3a5f9a':'#6fc3e8',roughness:.45}",2:"color:night?'#3a5f9a':'#62b0d2',roughness:.6}"}
def apply(t,v):
    for a in (A,A2):
        if t.count(a)!=1: sys.exit('anchor x%d'%t.count(a))
    return t.replace(A,B[v]).replace(A2,B2[v])
p=argparse.ArgumentParser();p.add_argument('--variant',type=int,default=1,choices=[1,2]);p.add_argument('--src',default=MAIN);p.add_argument('-o');p.add_argument('--check',action='store_true')
a=p.parse_args();t=open(a.src,encoding='utf8').read()
if a.check: [apply(t,v) for v in B];print('check ok');sys.exit()
if not a.o or a.o==MAIN: sys.exit('refusing: give -o, never the main file')
open(a.o,'w',encoding='utf8').write(apply(t,a.variant));print('wrote',a.o)
