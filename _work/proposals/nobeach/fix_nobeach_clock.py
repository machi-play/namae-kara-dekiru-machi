#!/usr/bin/env python3
"""[nobeach] follow-up: 時計台は、土台ぜんぶが砂の上になる所だけ避ける (user, on the picture of 菫 & 灯: 「これだけ避けるイメージで」; half on grass, half on sand: 「こちらは許容」).
The clock tower leaves the list of landmarks that may stand anywhere on the beach (the lighthouse and the shrine gate stay on it), and for it the
site to avoid is one whose plots are all sand: such a site is a last resort, as a sandy site is for the inland landmarks (in a town for two the
tower crosses the river when its own side offers nothing else). A site half on grass and half on sand is scored as before, its path too.
No random draw is involved.
usage: fix_nobeach_clock.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
R = [
 ("const BEACHLM=['light','torii','clock'];", "const BEACHLM=['light','torii'];"),
 ("for any other a site with sand in its plots or under its forecourt is a last resort */",
  "for any other a site with sand in its plots or under its forecourt is a last resort (the clock tower: only a site whose plots are all sand) */"),
 ("inland=!BEACHLM.includes(k),sandy=c=>SQ.some(([a,b])=>C[c.i+a][c.j+b].t==='sand')||",
  "inland=!BEACHLM.includes(k),sandy=c=>k==='clock'?SQ.every(([a,b])=>C[c.i+a][c.j+b].t==='sand'):SQ.some(([a,b])=>C[c.i+a][c.j+b].t==='sand')||"),
]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for old, new in R:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
for old, new in R:
    t = t.replace(old, new)
open(a.o, 'w', encoding='utf-8').write(t)
