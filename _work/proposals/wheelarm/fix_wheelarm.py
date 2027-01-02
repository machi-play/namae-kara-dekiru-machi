#!/usr/bin/env python3
"""[wheelshadow3] the Ferris wheel's gondolas hang from the wheel in its shadow too.

Review: 「観覧車の影だけど、単純化しすぎてゴンドラが宙に浮いているように見える」
The spokes, the cross-bars and the yokes cast no shadow (too thin for the shadow map: the line broke into flickering dashes), so each gondola's shadow stood apart from the rim's.
Each gondola now has unseen arms that cast one, as thick as the wheel's own rings, whose shadows do not flicker.
  --variant 1: from the rim out to the gondola   --variant 2: all the way from the hub
  python3 fix_wheelarm.py --variant N --src IN.html -o OUT.html   |   --check
"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--variant', type=int, default=1, choices=[1, 2]); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); t = open(a.src, encoding='utf8').read()
x = "wh.add(bar);\n          const pv=new THREE.Group();pv.position.set(ca*Rp,sa*Rp,0);pv.scale.setScalar(1.2);"
if t.count(x) != 1: sys.exit('anchor x%d' % t.count(x))
r0 = 'R' if a.variant == 1 else '.1'
t = t.replace(x, "wh.add(bar);\n          /* [wheelshadow3] what holds the gondola does cast a shadow, through an unseen shape as thick as the wheel's rings (so it does not flicker): an arm on each side " + ("from the rim" if a.variant == 1 else "from the hub") + " to the pivot, and the cross-bar */\n"
  "          {const w=.044,r0=" + r0 + ",ar=new THREE.Mesh(BGU.mergeGeometries([...[-.15,.15].map(zz=>new THREE.BoxGeometry(Rp-r0,w,w).translate((Rp+r0)/2,0,zz)),new THREE.BoxGeometry(w,w,.3).translate(Rp,0,0),new THREE.BoxGeometry(w,w,.3).translate(Rp,0,0)].slice(0,3)),SHM);ar.rotation.z=a;ar.raycast=()=>{};wh.add(ar)}\n"
  "          const pv=new THREE.Group();pv.position.set(ca*Rp,sa*Rp,0);pv.scale.setScalar(1.2);")
t = t.replace(",new THREE.BoxGeometry(w,w,.3).translate(Rp,0,0),new THREE.BoxGeometry(w,w,.3).translate(Rp,0,0)].slice(0,3))", ",new THREE.BoxGeometry(w,w,.3).translate(Rp,0,0)])")
if a.check: print('ok')
else:
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refused')
    open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)
