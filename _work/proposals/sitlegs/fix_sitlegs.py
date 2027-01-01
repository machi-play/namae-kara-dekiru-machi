#!/usr/bin/env python3
"""[sitlegs] people sitting (the heart garden's benches, the onsen's footbath, the library's ring bench): the legs.

Before: a thigh .055 long that ended inside the body's front, and a flat-topped shin standing through its end straight down to the floor: no knee, no foot,
so the legs read as two posts under the body.
Now one leg builder (sitLeg) for the seated figures sitter() makes: the thigh lies on the seat from the hip to a round knee .052 in front of the hip (2.3 cm clear of the
body's front, the calf 4 mm or more in front of each seat's front edge), the shin drops from the knee, and a shoe (.024 x .009 x .028) points forward with its
sole on the floor the call gives (the paving, the footbath's floor). The bathers in the hot spring keep their legs hidden, by the legs' mark.
Left as it is: the band's drummer (its own sit(), the legs behind the drum kit, the feet on the pedals between the stands' legs: a stand's leg
stands where a shoe would be). No random draw is added or moved.

usage: fix_sitlegs.py --src IN --check | -o OUT"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('--check', action='store_true'); ap.add_argument('-o'); ap.add_argument('--foot', choices=['box', 'none', 'round'], default='box')
a = ap.parse_args()
E = [
 ("      const seatH=sc=>.05*sc,sitter=(px,py,pz,col,sc=1,ry=0,fy=0)=>{const p=new THREE.Group();p.userData.person=1;p.userData.sit=1;p.position.set(px,py,pz);p.rotation.y=ry;const lg=mat(mix(col,'#2b2e36',.55)),L=py-fy+.012*sc;\n"
  "        [-1,1].forEach(e=>{const th=new THREE.Mesh(new THREE.CylinderGeometry(.012*sc,.012*sc,.055*sc,6).rotateX(Math.PI/2),lg);th.position.set(e*.014*sc,.012*sc,.022*sc);const sh=new THREE.Mesh(new THREE.CylinderGeometry(.011*sc,.012*sc,L,6),lg);sh.position.set(e*.014*sc,.012*sc-L/2,.048*sc);th.castShadow=sh.castShadow=true;p.add(th,sh)});\n",
  "      const seatH=sc=>.05*sc,\n"
  "        /* [sitlegs] one leg of a seated figure (e: -1 right, 1 left; m: its material; the seat's top at the figure's origin, the floor dy under it): the thigh lies on the seat from the hip to a round knee\n"
  "           in front of the body and of the seat's front edge, the shin drops from the knee, and a shoe (the shin sunk half into it) points forward, its sole on the floor. [thigh, shin, shoe], each marked leg */\n"
  "        sitLeg=(m,e,sc,dy)=>{const r=.012*sc,x=e*.014*sc,kz=.052*sc,fh=.009*sc,L=dy+r-fh/2,th=new THREE.Mesh(new THREE.CapsuleGeometry(r,kz,3,8).rotateX(Math.PI/2),m),\n"
  "            sh=new THREE.Mesh(new THREE.CylinderGeometry(r,.011*sc,L,6),m),ft=new THREE.Mesh(new THREE.BoxGeometry(.024*sc,fh,.028*sc),m);\n"
  "          th.position.set(x,r,kz/2);sh.position.set(x,r-L/2,kz);ft.position.set(x,fh/2-dy,kz+.002*sc);return @RET@.map(o=>{o.castShadow=true;o.userData.leg=1;return o})},\n"
  "        sitter=(px,py,pz,col,sc=1,ry=0,fy=0)=>{const p=new THREE.Group();p.userData.person=1;p.userData.sit=1;p.position.set(px,py,pz);p.rotation.y=ry;const lg=mat(mix(col,'#2b2e36',.55));\n"
  "        [-1,1].forEach(e=>p.add(...sitLeg(lg,e,sc,py-fy)));\n"),
 ("p.position.y=-.004;p.children.forEach(m=>{const t=m.geometry.type;if(t==='CylinderGeometry')m.visible=false;else if(t==='CapsuleGeometry'){",
  "p.position.y=-.004;p.children.forEach(m=>{if(m.userData.leg)/* [sitlegs] */m.visible=false;else if(m.geometry.type==='CapsuleGeometry'){"),
]
FOOT = {'box': None,
 # no shoe: the shin is a round-ended post down to the floor, as a standing figure's leg ends
 'none': ("sh=new THREE.Mesh(new THREE.CylinderGeometry(r,.011*sc,L,6),m),ft=new THREE.Mesh(new THREE.BoxGeometry(.024*sc,fh,.028*sc),m);", "sh=new THREE.Mesh(new THREE.CapsuleGeometry(.011*sc,dy+r-.011*sc,3,8),m);",
          "sh.position.set(x,r-L/2,kz);ft.position.set(x,fh/2-dy,kz+.002*sc);return @RET@", "sh.position.set(x,(r-dy+.011*sc)/2,kz);return [th,sh]",
          "and a shoe (the shin sunk half into it) points forward, its sole on the floor. [thigh, shin, shoe]", "round-ended on the floor, with no shoe (as a standing figure's leg ends). [thigh, shin]"),
 # a rounded shoe: a low dome (half an ellipsoid, flat on the floor) with its toe forward
 'round': ("ft=new THREE.Mesh(new THREE.BoxGeometry(.024*sc,fh,.028*sc),m);", "ft=new THREE.Mesh(new THREE.SphereGeometry(1,12,6,0,Math.PI*2,0,Math.PI/2).scale(.0125*sc,.012*sc,.02*sc),m);",
           "ft.position.set(x,fh/2-dy,kz+.002*sc);return @RET@", "ft.position.set(x,-dy,kz+.006*sc);return [th,sh,ft]",
           "and a shoe (the shin sunk half into it) points forward", "and a rounded shoe (a low dome, the shin sunk into it) points forward")}
old, new = E[0]
f = FOOT[a.foot]
if f:
    for i in range(0, len(f), 2):
        if new.count(f[i]) != 1: sys.exit('foot anchor: ' + f[i][:50])
        new = new.replace(f[i], f[i + 1])
E[0] = (old, new.replace('@RET@', '[th,sh,ft]'))
t = open(a.src, encoding='utf-8').read()
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:70]))
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
