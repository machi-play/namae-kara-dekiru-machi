#!/usr/bin/env python3
"""[bridgelampcol] the lamps on a bridge's newels: their colours sat oddly beside the rest of the town (user, 12/31: "the colouring feels a
little off compared with the town round it - think of a few versions"). They were dark green iron (#2c3a34) with amber glass (#e2c27f).
  --variant 1  the charcoal iron of the park's lamp (#30373a) with pale cream glass (#f3ead2): one family with the town's other lamps (chosen)
  --variant 2  warm bronze (#5b4a3b) with cream glass (#f1e3bd)
  --variant 3  soft grey, near the stone it stands on (#7d8482), with pale cream glass (#f5eedb)
  --dusk a|b   the user, of variant 1: "at dusk it is a little blown out". At dusk the glass was the lit-window colour at the windows' strength
               (#ffe2b0, emissive .85), which burns to white inside the dark frame while the sky is still bright. With this, at dusk only, the
               glass is a deeper amber and glows more gently: a = #f3c97c at .5, b = #e9b964 at .3. By night it is as before.
usage: fix_bridgelampcol.py (--check | -o OUT) --src IN [--variant 1|2|3] [--dusk a|b]"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--variant', default='1', choices=['1', '2', '3']); ap.add_argument('--dusk', choices=['a', 'b'])
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
iron, glass = {'1': ('#30373a', '#f3ead2'), '2': ('#5b4a3b', '#f1e3bd'), '3': ('#7d8482', '#f5eedb')}[a.variant]
lit = "lit?winLit:'%s',lit?emis:{});" % glass
if a.dusk:
    c, k = {'a': ('#f3c97c', '.5'), 'b': ('#e9b964', '.3')}[a.dusk]
    lit = "lit?(night?winLit:'%s'):'%s',lit?(night?emis:{emissive:'#ffbf73',emissiveIntensity:%s,flatShading:true}/* [bridgelampcol] gentler at dusk */):{});" % (c, glass, k)
R = [("const m=new THREE.Mesh(BGU.mergeGeometries(I),mat('#2c3a34'));m.position.set(x,y,z);", "const m=new THREE.Mesh(BGU.mergeGeometries(I),mat('%s'/* [bridgelampcol] */));m.position.set(x,y,z);" % iron),
     ("x,y+h+.03,z,q),lit?winLit:'#e2c27f',lit?emis:{});", "x,y+h+.03,z,q)," + lit)]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
