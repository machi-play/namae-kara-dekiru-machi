#!/usr/bin/env python3
"""The shopping street's bunting: the flags followed a sagging line (up to 12 mm down in the middle) while their string is a straight rod, so the middle flags hung up to 11 mm under the string (detect_floating.js).
The flags now hang from the string along its whole length.
usage: fix_attach_bunting.py --check [--src IN] | --src IN -o OUT"""
import argparse, pathlib, sys
EDITS = [
    ('x,.53-.012*Math.sin(Math.PI*i/(n-1)),z,{},false);tg.rotation.y=Math.PI/2}}',
     'x,.53,z,{},false);tg.rotation.y=Math.PI/2}}'),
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
