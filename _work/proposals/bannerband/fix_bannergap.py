#!/usr/bin/env python3
"""[bannergap] two dyed banners could stand 8 cm apart (user, 12/31: "the two banners are too close"): a banner stands .46 along the street from
its cell's middle, on either side by a coin, so the neighbouring cell's banner on the other side lands 8 cm away (and round a corner as near).
Now a banner is left out when another already stands within 3 m (.3) of it. The banners' own random stream is drawn exactly as before
(the test comes after the draws); nothing else in the town uses it.
usage: fix_bannergap.py (--check | -o OUT) --src IN"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
R = [("||LP.some(([lx,lz])=>Math.hypot(lx-px,lz-pz)<.24))return;\n        const g=new THREE.Group();",
      "||LP.some(([lx,lz])=>Math.hypot(lx-px,lz-pz)<.24)||BP.some(([lx,lz])=>Math.hypot(lx-px,lz-pz)<.3)/* [bannergap] nor within 3 m of another banner */)return;BP.push([px,pz]);\n        const g=new THREE.Group();"),
     (",DIRS=[[1,0],[-1,0],[0,1],[0,-1]];\n      /* nor next to a crossroads, whose corners carry the signal poles */", ",DIRS=[[1,0],[-1,0],[0,1],[0,-1]],BP=[];\n      /* nor next to a crossroads, whose corners carry the signal poles */")]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
