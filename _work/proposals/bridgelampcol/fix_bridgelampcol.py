#!/usr/bin/env python3
"""[bridgelampcol] the lamps on a bridge's newels: their colours sat oddly beside the rest of the town (user, 12/31: "the colouring feels a
little off compared with the town round it - think of a few versions"). They were dark green iron (#2c3a34) with amber glass (#e2c27f).
  --variant 1  the charcoal iron of the park's lamp (#30373a) with pale cream glass (#f3ead2): one family with the town's other lamps
  --variant 2  warm bronze (#5b4a3b) with cream glass (#f1e3bd)
  --variant 3  soft grey, near the stone it stands on (#7d8482), with pale cream glass (#f5eedb)
  --variant 1b / 1c  as 1 with deeper glass (#e9d8ad / #e2c98f): the user chose 1 but found its glass washed out to white at dusk
By night the glass is the lit window colour as before.
usage: fix_bridgelampcol.py (--check | -o OUT) --src IN [--variant 1|2|3]"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--variant', default='1', choices=['1', '2', '3', '1b', '1c'])
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
iron, glass = {'1': ('#30373a', '#f3ead2'), '2': ('#5b4a3b', '#f1e3bd'), '3': ('#7d8482', '#f5eedb'), '1b': ('#30373a', '#e9d8ad'), '1c': ('#30373a', '#e2c98f')}[a.variant]
R = [("const m=new THREE.Mesh(BGU.mergeGeometries(I),mat('#2c3a34'));m.position.set(x,y,z);", "const m=new THREE.Mesh(BGU.mergeGeometries(I),mat('%s'/* [bridgelampcol] */));m.position.set(x,y,z);" % iron),
     ("x,y+h+.03,z,q),lit?winLit:'#e2c27f',lit?emis:{});", "x,y+h+.03,z,q),lit?winLit:'%s',lit?emis:{});" % glass)]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
