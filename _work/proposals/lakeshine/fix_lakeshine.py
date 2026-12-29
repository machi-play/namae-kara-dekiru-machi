#!/usr/bin/env python3
"""The big lake (晴れた日の湖) shines too much (later_list 320): its water is nearly mirror-glossy (roughness .08), so the sun
lays a big white glint on it and the ripple normal map flashes. Only the big lake changes; the garden pond and the frozen lake keep theirs.
v1: roughness .45, ripples a little flatter: a soft sheen (as the zoo water's v1)
v2: roughness .65, ripples flatter still: mostly matte, only a faint sky sheen at grazing angles toward the far side (as the zoo water's v2)
usage: fix_lakeshine.py --variant 1|2 --src IN -o OUT  |  --check [--src IN]"""
import argparse,sys
MAIN='/home/user/name-town/index.html'
R=[("roughness:winter?.35:.08,metalness:0,polygonOffset:true",
    {1:"roughness:winter?.35:big?.45:.08,metalness:0,polygonOffset:true",2:"roughness:winter?.35:big?.65:.08,metalness:0,polygonOffset:true"}),
   ("wmM.normalMap=tx;wmM.normalScale=new THREE.Vector2(.15,.15)}",
    {1:"wmM.normalMap=tx;wmM.normalScale=new THREE.Vector2(big?.1:.15,big?.1:.15)}",2:"wmM.normalMap=tx;wmM.normalScale=new THREE.Vector2(big?.06:.15,big?.06:.15)}"})]
def apply(t,v):
    for a,b in R:
        if t.count(a)!=1: sys.exit('anchor x%d: %s'%(t.count(a),a))
        t=t.replace(a,b[v])
    return t
p=argparse.ArgumentParser();p.add_argument('--variant',type=int,default=1,choices=[1,2]);p.add_argument('--src',default=MAIN);p.add_argument('-o');p.add_argument('--check',action='store_true')
a=p.parse_args();t=open(a.src,encoding='utf8').read()
if a.check: [apply(t,v) for v in (1,2)];print('check ok');sys.exit()
if not a.o or a.o==MAIN or a.o.startswith('/home/user/name-town/'): sys.exit('refusing: give -o outside /home/user/name-town/')
open(a.o,'w',encoding='utf8').write(apply(t,a.variant));print('wrote',a.o)
