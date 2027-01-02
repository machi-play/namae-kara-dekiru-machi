#!/usr/bin/env python3
"""[pedturn] the pedestrian head on a signal pole faced the wrong way at a T-junction (user, 12/31: "the pedestrian signal faces the wrong way").
Each pole (on the far-left corner of its approach) carries a pedestrian head facing back along the street, for people walking beside the cars
and crossing the side street on the left. Where there is no street on the left (the top of a T) nobody crosses there: the head showed its
lamps to a pavement that just runs on. There it now faces along the zebra crossing that starts at its foot (across the street the pole
stands on, toward the far kerb) and shows that crossing's phase (the other axis: people cross while the cars of this street wait).
The yellow push-button box turns with it. Nothing else changes; no random draw is involved.
usage: fix_pedturn.py (--check | -o OUT) --src IN"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
R = [("const ph=new THREE.Group();ph.position.set(0,.36,.024);g.add(ph);",
      "/* [pedturn] no street on the left (the top of a T): the head faces along the crossing at the pole's foot, across this street, and shows that crossing's phase */const sd=!st&&!link(c,DIR.findIndex(([u,v])=>u===lx&&v===lz)),pa=sd?(a==='i'?'j':'i'):a,ph=new THREE.Group();ph.position.set(sd?.024:0,.36,sd?0:.024);if(sd)ph.rotation.y=Math.PI/2;g.add(ph);"),
     ("M3(new THREE.BoxGeometry(.03,.034,.004),LMAT['p'+a+k],0,yy,.015,ph)", "M3(new THREE.BoxGeometry(.03,.034,.004),LMAT['p'+pa+k],0,yy,.015,ph)")]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
