#!/usr/bin/env python3
"""[bridgeseam2] A pinhole at each corner of the road bridge's carriageway (found when the bridge's joints were measured again after [bridgewalk]): the carriageway's
main slab is .738 wide (to .369 from the road's axis) and the footway starts at .37, and the 1 mm between them is covered by the carriageway's edge strip (.369 to .41,
under the footway). At a bank's end that strip stopped 1 mm short of the cell's edge (-.499 / .499), so a hole of 1 mm by 1 mm was left there, through which the abutment's
top (2 cm below, lighter) showed as a speck at the footway's inner edge, at all four corners of every bridge.
Now the edge strips run the cell's whole length (-.5 to .5), like the main slab beside them (same top, same underside, same end plane), so the hole is closed.
Nothing else changes: no part moves, no draw is added.
usage: fix_bridgeseam2.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
E = [("[-1,1].forEach(s=>arc(ends.includes(-1)?-.499:-.5,ends.includes(1)?.499:.5,-.014,0,.041,s*.3895,wd,false));/* the carriageway (1 mm inside the bank's pavements) meets the bank road; its edge strips under the footway stop 1 mm short of the pavement */",
      "[-1,1].forEach(s=>arc(-.5,.5,-.014,0,.041,s*.3895,wd,false));/* the carriageway (1 mm inside the bank's pavements) meets the bank road; [bridgeseam2] its edge strips under the footway run to the cell's end like it (they stopped 1 mm short, which left a 1 mm hole between the carriageway and the footway at each corner) */")]
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
