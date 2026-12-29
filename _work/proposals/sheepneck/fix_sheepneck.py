#!/usr/bin/env python3
"""Zoo petting-corner sheep: the head no longer floats off the body when it grazes (later_list 271).
The head group now pivots at the shoulder (inside the front of the fleece) and carries a neck from there
to the head, so it bends down to the grass as one piece instead of sliding down and away.
v1: the neck in the fleece colour (a real sheep's wool runs up its neck)
v2: the neck in the head's colour (a shorn neck)
usage: fix_sheepneck.py --variant 1|2 --src IN -o OUT  |  --check --src IN"""
import argparse,sys
MAIN='/home/user/name-town/index.html'
A=("const hd=new THREE.Group();hd.position.set(.065,.1,0);h.add(hd);part(hd,SPH(.022,8,6).scale(1.3,1,.9),hc,.012,0,0);[-1,1].forEach(e=>{part(hd,SPH(.011,6,4).scale(1.4,.5,.8),hc,-.005,.012,e*.024);part(hd,SPH(.004,6,4),'#111',.03,.01,e*.013)});\n"
   "            anim.push(t=>{const d=Math.max(0,Math.sin(t*.0011+ph));hd.position.y=.1-d*.045;hd.rotation.z=-d*.6})};")
def B(nc): return ("/* [sheepneck] the head hangs on a neck from the shoulder, inside the front of the fleece: grazing bends it down from there, so head and body stay joined */"
   "const hd=new THREE.Group();hd.position.set(.035,.1,0);h.add(hd);part(hd,new THREE.CylinderGeometry(.013,.017,.045,10).rotateZ(Math.PI/2),%s,.0125,0,0);"
   "part(hd,SPH(.022,8,6).scale(1.3,1,.9),hc,.042,0,0);[-1,1].forEach(e=>{part(hd,SPH(.011,6,4).scale(1.4,.5,.8),hc,.025,.012,e*.024);part(hd,SPH(.004,6,4),'#111',.06,.01,e*.013)});\n"
   "            anim.push(t=>{const d=Math.max(0,Math.sin(t*.0011+ph));hd.rotation.z=-d*1.05})};")%nc
V={1:'c',2:'hc'}
def apply(t,v):
    if t.count(A)!=1: sys.exit('anchor x%d'%t.count(A))
    return t.replace(A,B(V[v]))
p=argparse.ArgumentParser();p.add_argument('--variant',type=int,default=1,choices=[1,2]);p.add_argument('--src',default=MAIN);p.add_argument('-o');p.add_argument('--check',action='store_true')
a=p.parse_args();t=open(a.src,encoding='utf8').read()
if a.check: [apply(t,v) for v in V];print('check ok');sys.exit()
if not a.o or a.o==MAIN: sys.exit('refusing: give -o, never the main file')
open(a.o,'w',encoding='utf8').write(apply(t,a.variant));print('wrote',a.o)
