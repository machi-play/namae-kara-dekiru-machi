#!/usr/bin/env python3
"""The pagoda's spire (相輪): its seven rings hung round the pole with 7.5 mm of air all round, carried by nothing (detect_floating.js).
Each ring now has a thin hub plate (radius .018, 3 mm thick) from the pole out into the ring's tube: inside both, so no face is shared.
usage: fix_attach_pagoda.py --check [--src IN] | --src IN -o OUT"""
import argparse, pathlib, sys
EDITS = [('for(let r=0;r<7;r++)add(new THREE.TorusGeometry(.02,.004,5,12).rotateX(Math.PI/2),gold,px,y+.07+r*.028,pz);', 'for(let r=0;r<7;r++){add(new THREE.TorusGeometry(.02,.004,5,12).rotateX(Math.PI/2),gold,px,y+.07+r*.028,pz);add(new THREE.CylinderGeometry(.018,.018,.003,12),gold,px,y+.07+r*.028,pz)}')]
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
