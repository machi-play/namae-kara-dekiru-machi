#!/usr/bin/env python3
"""[stemshort] りんごの実のつり下がりを短く (next_week B26: 「枝から実までの長さ（軸）が長すぎる → 今の0.6倍くらい」).
A hanging apple's centre was 1.4 radii under the leaves (a stalk of .4 radius showing); now 1.24 radii (.24 radius: 0.6 times).
The pickers reach for the apples where they hang, so their hands follow. The pears are shortened in fix_nashi.py (bt).
usage: fix_stemshort.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
EDITS = [("hanging 1.4 radii below the", "hanging 1.24 radii below the"),
         ("v=V3(cl[0]+Math.cos(g)*d,w[0]-1.4*r,cl[2]+Math.sin(g)*d)", "v=V3(cl[0]+Math.cos(g)*d,w[0]-1.24*r,cl[2]+Math.sin(g)*d)"),
         ("w[0]-(kd==='u'?.64*r:1.4*r)", "w[0]-(kd==='u'?.64*r:1.24*r)")]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for old, new in EDITS:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
