#!/usr/bin/env python3
"""[azumayalamp] the light under the lookout park's rest house (東屋) roof at dusk and night. It was a bare glowing box with nothing holding it
(the user: 「なにがひかっているの」) under a wide glow.
  --variant 1  a paper lantern (ちょうちん): a rounded warm body with dark caps top and bottom, hung on a cord from the roof; a smaller glow
  --variant 2  a small lantern like the park's lamps: a dark roof plate and base, warm glass between, hung on a cord; a smaller glow
  --variant 3  no light in the rest house
usage: fix_azumayalamp.py (--check | -o OUT) --src IN [--variant N]   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--variant', type=int, choices=[1, 2, 3], default=1)
a = ap.parse_args()
OLD = "if(lit)inV(()=>{B(.03,.04,.03,winLit,sx,.24,sz,lampE,false);const sp=new THREE.Sprite(glowMat);sp.position.set(sx,.26,sz);sp.scale.setScalar(.35);g.add(sp)})}"
GLOW = "const sp=new THREE.Sprite(glowMat);sp.position.set(sx,.236,sz);sp.scale.setScalar(.2);g.add(sp)})}"
NEW = {1: "/* [azumayalamp] a paper lantern on a cord from the roof */if(lit)inV(()=>{CY(.002,.002,.036,4,'#2b2620',sx,.262,sz,{},false);CY(.011,.013,.006,10,'#2b2620',sx,.257,sz,{},false);add(new THREE.SphereGeometry(.021,12,8).scale(1,1.2,1),winLit,sx,.236,sz,lampE,false);CY(.012,.01,.005,10,'#2b2620',sx,.209,sz,{},false);" + GLOW,
       2: "/* [azumayalamp] a small lantern on a cord from the roof */if(lit)inV(()=>{CY(.002,.002,.036,4,'#30373a',sx,.262,sz,{},false);B(.036,.005,.036,'#30373a',sx,.257,sz,{},false);B(.024,.036,.024,winLit,sx,.221,sz,lampE,false);B(.032,.005,.032,'#30373a',sx,.216,sz,{},false);" + GLOW,
       3: "}"}[a.variant]
t = open(a.src, encoding='utf-8').read()
if t.count(OLD) != 1:
    sys.exit('anchor x%d: %s' % (t.count(OLD), OLD[:60]))
t = t.replace(OLD, NEW)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
