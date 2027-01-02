#!/usr/bin/env python3
"""The mountain's rocks are not built any more. Every one of them lay buried whole inside the steep slope (12 of 12 in 48 towns: tops 1.4-2.6 cm under the surface), so nothing that was seen changes.
What a rock took is kept: its 14 draws from the cell's random stream (none where the relief under it is over .22, as before) and its place among the mountain's trees (SPOT), so every tree keeps its spot, size, colour and shape.
usage: fix_norock.py --check [--src IN] | --src IN -o OUT"""
import argparse, pathlib, sys
EDITS = [('const rock=(x,z,r,col,q)=>{if(relief(x,z,r)>.22)return;const y=footY(x,z,r)-.03,ph=q()*6.28;solid(col,[ring(x,y,z,r,5,ph,.35,q),ring(x,y+r*.55,z,r*.62,5,ph+.5,.3,q)],[x+(q()-.5)*r*.4,y+r*(.8+q()*.4),z+(q()-.5)*r*.4],x,z)};', "/* no rock is drawn any more (each one lay buried whole in the steep slope); its place among the trees and its 14 draws from the cell's stream are kept, so every tree stands as it did */const rock=(x,z,r,q)=>{if(relief(x,z,r)>.22)return;for(let k=0;k<14;k++)q()};"), ("{flushCell();RVT=1;rock(x,z,.08,'#5e4a46',q);flushCell();RVT=RVGR}}VCM=false};", 'rock(x,z,.08,q)}VCM=false};'), (", a few rocks at the gravel's edge */", ' */')]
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
