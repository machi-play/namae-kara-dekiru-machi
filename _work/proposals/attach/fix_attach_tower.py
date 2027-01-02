#!/usr/bin/env python3
"""The observation tower's antenna mast stood in the middle of the open top frame of the lattice, touching nothing (detect_floating.js: 6.3 cm of air to the frame on every side).
A red deck now closes the top frame (inside its four members, its faces 5 mm under / over theirs) and the mast stands in it.
usage: fix_attach_tower.py --check [--src IN] | --src IN -o OUT"""
import argparse, pathlib, sys
EDITS = [
    ('const ay=U0+.44;CY(.014,.016,.42,8,wht,0,ay,0);',
     'const ay=U0+.44;B(.19,.011,.19,red,0,ay-.005,0,{},false);CY(.014,.016,.42,8,wht,0,ay,0);'),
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
