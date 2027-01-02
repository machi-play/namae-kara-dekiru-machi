#!/usr/bin/env python3
"""The mountain's rocks: a rock stood level on the lowest ground under its foot, 3 cm sunk; on a steep slope (up to 22 cm of relief across it) the slope rose over its top and it was buried whole (detect_floating.js: a rock 8 mm under the face, seen from nowhere).
Each point of the rock now rides on the drawn ground under it (its base 3 cm under the ground all round, the upper ring and the tip over it): on level ground the same rock as before, on a slope it leans with the slope. The draws from the cell's stream are the same, in the same order.
usage: fix_attach_mtrock.py --check [--src IN] | --src IN -o OUT"""
import argparse, pathlib, sys
EDITS = [('const y=footY(x,z,r)-.03,ph=q()*6.28;solid(col,[ring(x,y,z,r,5,ph,.35,q),ring(x,y+r*.55,z,r*.62,5,ph+.5,.3,q)],[x+(q()-.5)*r*.4,y+r*(.8+q()*.4),z+(q()-.5)*r*.4],x,z)};', 'const f=footY(x,z,r),y=f-.03,ph=q()*6.28,on=P=>{P[1]+=surfY(P[0],P[2])-f;return P};solid(col,[ring(x,y,z,r,5,ph,.35,q).map(on),ring(x,y+r*.55,z,r*.62,5,ph+.5,.3,q).map(on)],on([x+(q()-.5)*r*.4,y+r*(.8+q()*.4),z+(q()-.5)*r*.4]),x,z)};')]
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
