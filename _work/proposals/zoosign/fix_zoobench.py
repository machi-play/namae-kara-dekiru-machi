#!/usr/bin/env python3
"""Zoo, the three benches by the round bed: the back board (y .08-.13 over the paving) hung 1.1 cm above the seat (top .069) with nothing carrying it,
and the legs (1.4 cm wide at x=+-.08) sat 1.3 cm in from the seat's ends. Each end now has a leg 1.8 cm wide at x=+-.088 that runs back under the
back board (z -.048 to .025, paving to the seat's underside .055) and an upright on it behind the seat (y .055-.12) that the back board is fixed to.
The benches stay where they are, on the walk's paving (.037).
usage: fix_zoobench.py --check [--src IN] | --src IN -o OUT"""
import argparse, pathlib, sys
EDITS = [
    ("[-1,1].forEach(e=>pc(.014,.055,.05,'#6b5a48',e*.08,0,0))};",
     "/* an end frame each side: the leg, run back under the back board, and on it the upright that carries the back */[-1,1].forEach(e=>{pc(.018,.055,.073,'#6b5a48',e*.088,0,-.0115);pc(.018,.065,.018,'#6b5a48',e*.088,.055,-.039)})};"),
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
