#!/usr/bin/env python3
"""Zoo, the giraffe's feeding hut: the ladder stood upright 3 cm out from the deck (rails at z=-.846..-.834, the deck's edge at -.87), 2.4 cm of air
between them, so it leaned on nothing. It now stands against the deck's edge, 3 mm into the floor beam (rails -.873..-.861), its rails still
1 cm over the floor (.31 against .30) and its feet in the pen floor; the rungs are 5 mm lower so the top one ends under the beam (.265 against .27).
usage: fix_zooladder.py --check [--src IN] | --src IN -o OUT"""
import argparse, pathlib, sys
EDITS = [
    ("for(let q=0;q<5;q++)B(.1,.01,.012,td,hx-.04,.06+q*.05,hz+W/2+.03);[-1,1].forEach(e=>B(.012,.28,.012,td,hx-.04+e*.05,.03,hz+W/2+.03))}",
     "for(let q=0;q<5;q++)B(.1,.01,.012,td,hx-.04,.055+q*.05,hz+W/2+.003);[-1,1].forEach(e=>B(.012,.28,.012,td,hx-.04+e*.05,.03,hz+W/2+.003))}"),
]
ap = argparse.ArgumentParser(); ap.add_argument('--src', default='/home/user/namae-kara-dekiru-machi/index.html'); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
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
