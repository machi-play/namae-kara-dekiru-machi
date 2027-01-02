#!/usr/bin/env python3
"""Zoo gate: a 9 mm line of lawn showed across the gateway between the zoo's pale paving and the grey driveway. The paving of the way in ended at
z=1.45 of the plot, the driveway's ramp starts at 1.459 (LMG zoo k=.041: 1.5-.041), and the lawn under both shows in between.
The paving now ends at 1.462: 3 mm over the ramp's start and 1.5 mm above it (.006 against .0045), as the driveway's rule asks, so no face is shared.
usage: fix_zoogate.py --check [--src IN] | --src IN -o OUT"""
import argparse, pathlib, sys
EDITS = [
    [("B(.62,.006,.4,pave,0,.03,1.25,{},false);", "B(.62,.006,.412,pave,0,.03,1.256,{},false);"),
     ("[.62,.006,.4,1.25]].forEach(([w,t,d,pz])=>", "[.62,.006,.412,1.256]].forEach(([w,t,d,pz])=>")],  # the line without / with fix_mapboard.py
]
ap = argparse.ArgumentParser(); ap.add_argument('--src', default='/home/user/namae-kara-dekiru-machi/index.html'); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); t = pathlib.Path(a.src).read_text(encoding='utf8')
for e in EDITS:  # an edit is (old, new), or a list of them of which exactly one fits (the line as it is with or without the sister fix)
    alt = [e] if isinstance(e, tuple) else e; n = sum(t.count(old) for old, new in alt)
    if n != 1:
        sys.exit('anchor x%d: %s' % (n, alt[0][0][:70]))
    for old, new in alt:
        t = t.replace(old, new)
if a.check:
    print('ok: %d anchors, each exactly once' % len(EDITS)); sys.exit(0)
if not a.o:
    sys.exit('-o OUT needed')
o = pathlib.Path(a.o).resolve()
if str(o).startswith('/home/user/name-town'):
    sys.exit('refusing to write under /home/user/name-town')
o.write_text(t, encoding='utf8'); print('wrote', o)
