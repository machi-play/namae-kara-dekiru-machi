#!/usr/bin/env python3
"""[arcsign] the arcade's name banner on its two gates hangs higher: its top trim now meets the feet of the yellow arch over the gate (2 mm into them, so the
arch stands on it and no face of the two lies in one plane), instead of hanging at mid-post height. Same size, same trims, both faces.
The park's name board likewise hangs high on its two posts (its top 1.5 cm under theirs) instead of low near the ground.
usage: fix_arcsign.py --src IN -o OUT | --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
TOWN = '/home/user/name-town'
OLD = "B(.66,.116,.03,'#e0475a',0,.442,gz);[0,Math.PI].forEach(r=>sign(nm0,'#e0475a','#ffffff',.6,.11,0,.5,gz+Math.cos(r)*.023,r));B(.68,.014,.034,'#b8324a',0,.428,gz);B(.68,.014,.034,'#b8324a',0,.558,gz)/* the banner fills only the gap between its two trims (.442-.558)"
NEW = "B(.66,.116,.03,'#e0475a',0,.512,gz);[0,Math.PI].forEach(r=>sign(nm0,'#e0475a','#ffffff',.6,.11,0,.57,gz+Math.cos(r)*.023,r));B(.68,.014,.034,'#b8324a',0,.498,gz);B(.68,.014,.034,'#b8324a',0,.628,gz)/* [arcsign] hung high: its top trim (to .642) runs 2 mm into the feet of the arch over the gate (.64), so the arch stands on it; the banner fills only the gap between its two trims (.512-.628)"


POLD = "B(.246,.12,.012,PC.signB,bx,.075,bz,{},false);sign((T.A.first||'みどり')+'公園',PC.signB,'#3a7d44',.23,.105,bx,.135,bz+.0105)"
PNEW = "/* [arcsign] the park's name board hangs high on its posts: its top 1.5 cm under theirs */B(.246,.12,.012,PC.signB,bx,.105,bz,{},false);sign((T.A.first||'みどり')+'公園',PC.signB,'#3a7d44',.23,.105,bx,.165,bz+.0105)"


def apply(t):
    for o, n in ((OLD, NEW), (POLD, PNEW)):
        if t.count(o) != 1:
            sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
        t = t.replace(o, n)
    return t


p = argparse.ArgumentParser()
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if a.check:
    apply(t)
    print('check ok')
    sys.exit()
o = os.path.realpath(a.o or '')
if not a.o or o == TOWN or o.startswith(TOWN + os.sep):
    sys.exit('refusing: give -o, never under ' + TOWN)
open(o, 'w', encoding='utf8').write(apply(t))
print('wrote', o)
