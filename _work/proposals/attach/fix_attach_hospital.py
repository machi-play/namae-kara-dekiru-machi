#!/usr/bin/env python3
"""The hospital (detect_floating.js):
- the tree behind the front hedge has no bed of its own, but stood at a bed's height: 3 cm over the paving. It now stands on the paving.
- the lobby's three windows hovered 9 mm before the lobby wall; they now sit 1 mm inside it.
usage: fix_attach_hospital.py --check [--src IN] | --src IN -o OUT"""
import argparse, pathlib, sys
EDITS = [
    ('if(tm){tm.position.set(px,.05,pz);g.add(tm)}};',
     'if(tm){tm.position.set(px,nb?.02:.05,pz);g.add(tm)}};'),
    ('[-.6,-.22,-.12].forEach(px=>{pane(.08,.13,px,.07,tf-.006)});',
     '[-.6,-.22,-.12].forEach(px=>{pane(.08,.13,px,.07,tf-.016)});'),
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
