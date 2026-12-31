#!/usr/bin/env python3
"""[awningflick] the striped shop awning's side: the flicker along its edge board.

Before: each fabric cheek (the triangle closing the awning's side, drawn double-sided, so it takes its own shadow and is darker) lay exactly in the plane of
the canopy's end face and the valance's end face (x = +-W/2): the darker cheek and the lighter end faces shared a strip 6 mm high along the whole slope and
the valance's whole end, and the two fought for it (every town shop, every awning colour: the end stripes and the cheek are always the awning's colour).
Now the cheeks hang 4 mm inside the awning's ends (x = +-(W/2 - .004)): the canopy's and the valance's ends stand 4 mm proud of them, nothing shares a plane.
The shopping arcade's awning (a striped canvas and a drop valance of the same width, the canopy's front end running 4 mm into the valance's end at each side,
their striped ends in one plane): the valance is 3 mm shorter at each end.
Checked and left: the library's blue awning and its fascia (one colour, one facing: no visible difference), the zoo's ticket booth (done by flickerfix).

usage: fix_awningflick.py --src IN --check | -o OUT"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('--check', action='store_true'); ap.add_argument('-o')
a = ap.parse_args()
E = [
 ("const g=new THREE.BufferGeometry(),x=e*W/2;g.setAttribute('position',new THREE.Float32BufferAttribute([x,0,0, x,dy,cy",
  "const g=new THREE.BufferGeometry(),x=e*(W/2-.004)/* [awningflick] the cheek hangs 4 mm inside the canopy's and the valance's ends: no shared plane */;g.setAttribute('position',new THREE.Float32BufferAttribute([x,0,0, x,dy,cy"),
 ("const v=new THREE.Mesh(new THREE.BoxGeometry(W,.03,.006),m);v.position.set(0,y-.035,.096);",
  "const v=new THREE.Mesh(new THREE.BoxGeometry(W-.006,.03,.006)/* [awningflick] its ends 3 mm inside the canvas's ends */,m);v.position.set(0,y-.035,.096);"),
]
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
