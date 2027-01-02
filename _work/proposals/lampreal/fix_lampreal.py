#!/usr/bin/env python3
"""[lampreal] 街灯の光が、地面だけでなくまわりの物にも当たる (12/29: 「地面以外も直したい」, after the test with one real light at a street lamp).
A street lamp's light was painted: a glare at the lens and a pool on the road. Nothing round it was lit: not the pavement it stands on (the pool lies at the road's
height, under the pavement), not its post, the lawn or the wall of the house beside it.
Now, at dusk and at night, the four street lamps nearest the middle of the view are real lights: a soft warm spot shining down from the lens (no shadows), so the
pavement, the kerb, the post, the lawn and the walls near them are lit as a lamp lights them. Only four lights are ever on, however many lamps the town has (the
shaders' cost does not grow with the town), they are handed from lamp to lamp as the view moves (each fades out before it is handed on, so nothing pops), and they
fade away as the view pulls back to the whole island, where every lamp shows its painted pool as before. The painted glare and pool stay on every lamp.
usage: fix_lampreal.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
EDITS = [
 ("    lampSpr=(m,g)=>{const s=new THREE.Sprite(m);if(g){s.geometry=g;s.frustumCulled=false}s.raycast=()=>{};return s};\n",
  "    lampSpr=(m,g)=>{const s=new THREE.Sprite(m);if(g){s.geometry=g;s.frustumCulled=false}s.raycast=()=>{};return s},\n"
  "    /* [lampreal] the street lamps nearest the middle of the view shine as real lights (W.userData.lamps: each lamp's lens x, y, z and its ground's height). Four soft warm spots, always four\n"
  "       (a light switched off would make every shader be built again, so one not in use only goes dark): each frame they stand at the four lamps nearest the point the eye looks at, each as\n"
  "       bright as it is nearer than the fifth nearest (so it has gone dark when it is handed to another lamp), all of them fading out as the eye pulls back from 5 to 9 */\n"
  "    lampReal=W=>{const NL=4,S=[...Array(NL)].map(()=>{const s=new THREE.SpotLight('#ffe2b0',0,1.9,1.05,.9,2);W.add(s);W.add(s.target);return s}),P=new THREE.Vector3();\n"
  "      anim.push(()=>{const A=W.userData.lamps;if(!A||!A.length)return;W.worldToLocal(P.copy(controls.target));const D=A.map(l=>[Math.hypot(l[0]-P.x,l[2]-P.z),l]).sort((a,b)=>a[0]-b[0]),dN=D[NL]?D[NL][0]:0,\n"
  "          z=1-THREE.MathUtils.smoothstep(camera.position.distanceTo(controls.target),5,9);\n"
  "        S.forEach((s,i)=>{const e=D[i];if(!e||z<=0){s.intensity=0;return}const l=e[1];s.intensity=1.5*LDIM.value*z*(dN?THREE.MathUtils.smoothstep((dN-e[0])/dN,0,.3):1);s.position.set(l[0],l[1],l[2]);s.target.position.set(l[0],l[3],l[2])})})};\n"),
 ("{const g=lampSpr(LLENS);g.scale.setScalar(.14);g.position.copy(L);world.add(g)}pool(L.x,ty,L.z,1.5)}}",
  "{const g=lampSpr(LLENS);g.scale.setScalar(.14);g.position.copy(L);world.add(g)}pool(L.x,ty,L.z,1.5);/* [lampreal] */(world.userData.lamps||(lampReal(world),world.userData.lamps=[])).push([L.x,L.y,L.z,ty])}}"),
]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for old, new in EDITS:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
for old, new in EDITS:
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
