#!/usr/bin/env python3
"""[bannertap] a tap on a dyed banner (のぼり, the 衣 effect) gave the street's card (「道路」): the banners carried no mark, so the tap fell
through to the ground under them, and they stand at the street's edge (user, 12/31).
Now each banner's group is marked, and a tap on its pole or cloth gives the banners' own card (染め物の旗).
usage: fix_bannertap.py (--check | -o OUT) --src IN"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
R = [("const g=new THREE.Group();g.position.set(px,ty,pz);const pm=new THREE.Mesh(pole,M('#5a4a3c'));pm.castShadow=true;g.add(pm);",
      "const g=new THREE.Group();g.userData.banner=1/* [bannertap] a tap on it is the banners' card */;g.position.set(px,ty,pz);const pm=new THREE.Mesh(pole,M('#5a4a3c'));pm.castShadow=true;g.add(pm);"),
     ("if(up.some(q=>q.userData.signal))return 'signal';", "if(up.some(q=>q.userData.signal))return 'signal';if(up.some(q=>q.userData.banner))return 'banners';")]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
