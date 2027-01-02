#!/usr/bin/env python3
"""[balconyjoin] a flat's balcony is attached to the wall (user, with a close picture of a brick block: "it is slightly not attached").
Before: the balcony's slab began 10 mm out from the wall face and its two solid side panels 15 mm out, so a slot showed between each
side panel's back edge and the wall, and the slab's back edge stood as a separate lip in front of the wall, half sunk in the floor band.
Now the slab and both side panels run back to the wall and 3 mm into it (bedded; the floor band's back is 4 mm in, so no two faces
share a plane). Their outer ends, heights, thicknesses and colours are unchanged: the slab still reaches 150 mm out and the side panels
145 mm, into the front panel. The slab passes through the floor band as before (its top 15 mm above the band's, its underside inside it).
No random draw is involved. Needs [bandjoin] only in that both touch the flats; the anchors are independent.
usage: fix_balconyjoin.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
E = [("let [px,pz]=at(u,.08);box(.3,.03,.14,px,y0+f*fh,pz,mix(stone,'#ffffff',.35),{},ry);",
      "/* [balconyjoin] the slab runs from .003 inside the wall out to .15 */let [px,pz]=at(u,.0735);box(.3,.03,.153,px,y0+f*fh,pz,mix(stone,'#ffffff',.35),{},ry);"),
     ("[-1,1].forEach(e=>{[px,pz]=at(u+e*.145,.08);box(.012,.1,.13,px,y0+f*fh+.03,pz,mix(o.wall,'#dfe7ee',.6),{},ry,false)});return}",
      "/* [balconyjoin] the side panels too: from .003 inside the wall out to .145, into the front panel */[-1,1].forEach(e=>{[px,pz]=at(u+e*.145,.071);box(.012,.1,.148,px,y0+f*fh+.03,pz,mix(o.wall,'#dfe7ee',.6),{},ry,false)});return}")]
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
