#!/usr/bin/env python3
"""[lookoutparts] 見晴らし公園の見晴らし台: the steps and the coin telescope (next_week A13, images 522, 523, 528).
1. The two wooden steps stood 1.75 cm (17 cm) short of the deck, so a gap showed between the top step and the deck's floor. Now the top step lies against the
   deck's front edge and the lower one against it: three even rises of 4 cm (ground .02 -> .06 -> .10 -> deck .14), no gap.
2. The telescope was a green post with a tube and a yellow box. Now it is a pay binocular of a Japanese viewpoint (観光地の有料双眼鏡): silver; a round base
   plate bolted to the floor, a thick column, a box with a coin slot, a yoke, and a binocular head with two barrels, dark lenses toward the view, eyepieces toward
   the visitor and a handle arm on each side. It faces the railing (the view).
usage: fix_lookoutparts.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
EDITS = [
 ("[[.06,.2],[.1,.255]].forEach(([h,z])=>B(.3,h-.02,.055,wood,cx,.02,z))});",
  "/* [lookoutparts] two steps against the deck's front edge, three even rises */[[.06,dz0-.0825],[.1,dz0-.0275]].forEach(([h,z])=>B(.3,h-.02,.055,wood,cx,.02,z))});"),
 ("        /* the coin telescope: a post, a head tilted up toward the view, a yellow coin box */\n"
  "        const scope=(px,pz,py)=>{inV(()=>{CY(.012,.018,.13,8,'#5d8a6a',px,py,pz);B(.03,.03,.022,'#f2c12e',px,py+.07,pz-.022,{},false)});const h=new THREE.Mesh(new THREE.CylinderGeometry(.016,.022,.09,10).rotateX(Math.PI/2-.25),mat('#5d8a6a'));h.position.set(px,py+.15,pz+.01);h.castShadow=true;vg.add(h)};\n",
  "        /* [lookoutparts] the pay binocular of a viewpoint (観光地の有料双眼鏡), silver: a round base plate bolted down, a thick column, a box with a coin slot, a yoke,\n"
  "           and a binocular head (two barrels, dark lenses toward the view at +z, eyepieces toward the visitor, a handle arm either side) */\n"
  "        const scope=(px,pz,py)=>{const SV='#c9ced3',SD='#8e959c',LN='#2f3a44';\n"
  "          inV(()=>{CY(.028,.03,.008,14,SD,px,py,pz);[[1,1],[1,-1],[-1,1],[-1,-1]].forEach(([a,b])=>CY(.003,.003,.003,6,SV,px+a*.016,py+.008,pz+b*.016,{},false));\n"
  "            CY(.012,.014,.05,10,SV,px,py+.008,pz);B(.032,.036,.03,SV,px,py+.058,pz);B(.012,.0025,.002,LN,px,py+.08,pz-.016,{},false);CY(.007,.009,.018,8,SD,px,py+.094,pz)});\n"
  "          const hd=new THREE.Group(),M=(geo,c,x,y,z)=>{const m=new THREE.Mesh(geo,mat(c));m.position.set(x,y,z);m.castShadow=true;hd.add(m)},cz=(r0,r1,l)=>new THREE.CylinderGeometry(r0,r1,l,12).rotateX(Math.PI/2);\n"
  "          M(new THREE.BoxGeometry(.026,.016,.046),SD,0,0,0);[-1,1].forEach(e=>{M(cz(.012,.011,.07),SV,e*.014,.006,.004);M(cz(.0095,.0095,.003),LN,e*.014,.006,.0395);M(cz(.006,.007,.012),SD,e*.014,.006,-.037);\n"
  "            M(new THREE.CylinderGeometry(.003,.003,.02,6).rotateZ(Math.PI/2),SD,e*.036,.002,-.004);M(new THREE.CylinderGeometry(.0045,.0045,.02,8).rotateX(Math.PI/2),LN,e*.046,.002,-.012)});\n"
  "          hd.position.set(px,py+.12,pz);vg.add(hd)};\n"),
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
