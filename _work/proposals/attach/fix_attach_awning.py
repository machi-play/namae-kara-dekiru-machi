#!/usr/bin/env python3
"""A shop's striped awning (the flats with a shop on the ground floor) hung 2 cm before the wall, joined to nothing (detect_floating.js: gap .010 to the nearest part, the window frame).
It now starts at the wall; the canopy is 2 cm longer, so its front edge reaches as far out as before (5 mm lower).
usage: fix_attach_awning.py --check [--src IN] | --src IN -o OUT"""
import argparse, pathlib, sys
EDITS = [
    ('{const W=w*.86,st=7,sw=W/st,D=.17,tl=.26,yT=y0+.31,th=Math.atan2(n[0],n[1]),[wx,wz]=at(0,.02),',
     '{const W=w*.86,st=7,sw=W/st,D=.19,tl=.26,yT=y0+.31,th=Math.atan2(n[0],n[1]),[wx,wz]=at(0,0),'),
]
ap = argparse.ArgumentParser(); ap.add_argument('--src', default='/tmp/claude-0/s/639608065090/scratchpad/build/ea.html'); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); t = pathlib.Path(a.src).read_text(encoding='utf8')
for old, new in EDITS:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:70]))
    t = t.replace(old, new)
if a.check:
    print('ok: %d anchors, each exactly once' % len(EDITS)); sys.exit(0)
if not a.o:
    sys.exit('-o OUT needed')
o = pathlib.Path(a.o).resolve()
if str(o).startswith('/home/user/name-town'):
    sys.exit('refusing to write under /home/user/name-town')
o.write_text(t, encoding='utf8'); print('wrote', o)
