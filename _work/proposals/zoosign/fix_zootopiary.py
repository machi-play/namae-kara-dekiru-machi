#!/usr/bin/env python3
"""Zoo topiary elephant: the legs (top at y=.07, r .021, at x=.03/-.065, z=+-.032) stopped 8.4 mm (front) and 4.8 mm (back) under the faceted body
at their axes, and 3 of the 8 corners of each leg's top were not under the body at all. The legs now stand at x=.015/-.055, z=+-.026, are .095 tall
(feet still on the lawn at y=0) and a little slimmer (r .018 top, .02 foot): every corner of each top is at least 4.4 mm inside the body.
usage: fix_zootopiary.py --check [--src IN] | --src IN -o OUT"""
import argparse, pathlib, sys
EDITS = [
    ("[[.03,.032],[.03,-.032],[-.065,.032],[-.065,-.032]].forEach(([px,pz])=>lf(new THREE.CylinderGeometry(.021,.023,.07,8),px,.035,pz));",
     "[[.015,.026],[.015,-.026],[-.055,.026],[-.055,-.026]].forEach(([px,pz])=>lf(new THREE.CylinderGeometry(.018,.02,.095,8),px,.0475,pz));"),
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
