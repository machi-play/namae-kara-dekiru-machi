#!/usr/bin/env python3
"""Zoo duck pond: the ducks stop circling the rim together like a carousel (later_list 273).
Each duck now paddles on its own: it picks a spot somewhere on the pond, turns toward it gradually,
paddles there slowly (slowing while it turns), rests and bobs for a while, then picks another spot.
Spots lie well inside the pond's ellipse, so a straight paddle between two of them never leaves the water.
v1: unhurried paddling with short rests (a few seconds), like ducks on a park pond in the daytime
v2: slower, with long rests, mostly floating in place (like ducks loafing on still water)
usage: fix_ducks.py --variant 1|2 --src IN -o OUT  |  --check --src IN"""
import argparse,sys
MAIN='/home/user/name-town/index.html'
A="anim.push(t=>dk.forEach((d,q)=>{const a=t*.0004+q*2.1;d.position.x=.52+Math.cos(a)*.13;d.position.z=.5+Math.sin(a)*.1;d.rotation.y=-a}))}"
def B(spd,rest): return ("/* [ducks] each duck paddles on its own: to a spot inside the pond, turning toward it as it goes, then rests a while and picks another */"
 "const st=dk.map((d,q)=>({x:d.position.x,z:d.position.z,h:q*2.1,tx:0,tz:0,w:q*1.3,lt:0})),pick=s=>{const a=Math.random()*6.283,r=Math.sqrt(Math.random())*.14;s.tx=.52+Math.cos(a)*r;s.tz=.5+Math.sin(a)*r*.8};st.forEach(pick);"
 "anim.push(t=>dk.forEach((d,q)=>{const s=st[q],dt=s.lt?Math.min(.1,(t-s.lt)/1000):0;s.lt=t;"
 "if(s.w>0)s.w-=dt;else{const dx=s.tx-s.x,dz=s.tz-s.z;if(Math.hypot(dx,dz)<.008){pick(s);s.w=%s*(.5+Math.random())}else{const dh=((Math.atan2(-dz,dx)-s.h+Math.PI)%%6.283+6.283)%%6.283-Math.PI;s.h+=dh*Math.min(1,dt*1.2);const v=%s*Math.max(0,Math.cos(dh));s.x+=Math.cos(s.h)*v*dt;s.z-=Math.sin(s.h)*v*dt}}"
 "d.position.set(s.x,.075+Math.sin(t*.0025+q*2)*.0015,s.z);d.rotation.y=s.h}))}")%(rest,spd)
V={1:(.022,3),2:(.013,8)}
def apply(t,v):
    if t.count(A)!=1: sys.exit('anchor x%d'%t.count(A))
    return t.replace(A,B(*V[v]))
p=argparse.ArgumentParser();p.add_argument('--variant',type=int,default=1,choices=[1,2]);p.add_argument('--src',default=MAIN);p.add_argument('-o');p.add_argument('--check',action='store_true')
a=p.parse_args();t=open(a.src,encoding='utf8').read()
if a.check: [apply(t,v) for v in V];print('check ok');sys.exit()
if not a.o or a.o==MAIN: sys.exit('refusing: give -o, never the main file')
open(a.o,'w',encoding='utf8').write(apply(t,a.variant));print('wrote',a.o)
