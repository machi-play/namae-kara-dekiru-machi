#!/usr/bin/env python3
"""The playing field's ball net (運動場): the upright wires stood 8.5 mm beside the line of the cross wires and the top bar, touching neither (detect_floating.js: gap .003 to the bar, .0055 to the cross wires).
They now stand 2 mm off that line, crossing the cross wires and ending inside the top bar's underside (the lower side's bar is 1 cm lower, so its uprights are 1 cm shorter).
usage: fix_attach_net.py --check [--src IN] | --src IN -o OUT"""
import argparse, pathlib, sys
EDITS = [
    ("GB(.003,.55,.003,along?m[0]+.0085:m[0]+v,y1+.03,along?m[1]+v:m[1]+.0085,'#9aa1a8')}",
     "GB(.003,.55-i*.01,.003,along?m[0]+.002:m[0]+v,y1+.03,along?m[1]+v:m[1]+.002,'#9aa1a8')}"),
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
