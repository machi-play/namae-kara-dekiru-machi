#!/usr/bin/env python3
"""Wall lamps beside doors that hovered off the wall, found by detect_floating.js:
- every house's door lamp: its back was 5 mm off the wall. Lamp and bulb move 6 mm back (the back is 1 mm inside the wall).
- the lamp pair of a landmark's door (door(): the clock tower's): 6 mm off the wall; both parts move 7 mm back.
- the lighthouse's door lamp: 2 mm off the vestibule's end wall; both parts move 3 mm back.
usage: fix_attach_lamps.py --check [--src IN] | --src IN -o OUT"""
import argparse, pathlib, sys
EDITS = [
    ("B(.03,.05,.03,lu,.02,y0+.22,'#3a3a40');B(.022,.035,.026,lu,.03,y0+.228,",
     "B(.03,.05,.03,lu,.014,y0+.22,'#3a3a40');B(.022,.035,.026,lu,.024,y0+.228,"),
    ("Bx(.028,.045,.028,e*(w/2+.075),.02,y+h*.62,'#34343a');Bx(.02,.032,.022,e*(w/2+.075),.03,y+h*.62+.007,",
     "Bx(.028,.045,.028,e*(w/2+.075),.013,y+h*.62,'#34343a');Bx(.02,.032,.022,e*(w/2+.075),.023,y+h*.62+.007,"),
    ("B(.024,.034,.024,.1,doorO+.008,.15,'#34343a');B(.016,.024,.016,.1,doorO+.02,.154,lampC,lampO);",
     "B(.024,.034,.024,.1,doorO+.005,.15,'#34343a');B(.016,.024,.016,.1,doorO+.017,.154,lampC,lampO);"),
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
