#!/usr/bin/env python3
"""Zoo, the giraffe pen's pool: its pale rim (.13 x .11 round (1.08,-.5)) reached x=1.21, 1.5 cm into the pen's east wall (inner face 1.195), and on the
gate side stopped 5 mm from the wall's face (-.39 against -.385), under its coping. The pool now lies at (1.03,-.53), the same size:
3.5 cm of pen floor between its rim and both walls, 6 cm clear of the giraffe's feet. The guide map of fix_mapboard.py follows by itself (any order).
usage: fix_zoopool.py --check [--src IN] | --src IN -o OUT"""
import argparse, pathlib, sys
EDITS = [
    ("pool(1.08,-.5,.1,.08,'#6fb7d8');tuft(.48,-.42);", "pool(1.03,-.53,.1,.08,'#6fb7d8');tuft(.48,-.42);"),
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
