#!/usr/bin/env python3
"""Zoo enclosure name signs (board(): ぞう, キリン, ライオン, ペンギン): the two posts (6-sided, r .008, a corner edge at z=+.008) came .5 mm out through the
label plate (z=.0075) and 1 mm through the frame board's faces (z=+-.007), showing as a thin dark line at each end of the plate.
The frame board is now .02 thick (faces at +-.01) and the plate sits at z=.0105, so the posts are 2 mm inside the board.
usage: fix_zoosign.py --check [--src IN] | --src IN -o OUT"""
import argparse, pathlib, sys
EDITS = [
    ("new THREE.BoxGeometry(.24,.09,.014),mat('#7a5a3c'));b.position.set(0,.27,0);h.add(b);", "new THREE.BoxGeometry(.24,.09,.02),mat('#7a5a3c'));b.position.set(0,.27,0);h.add(b);"),
    ("f.position.set(0,.27,.0075);h.add(f)};", "f.position.set(0,.27,.0105);h.add(f)};"),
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
