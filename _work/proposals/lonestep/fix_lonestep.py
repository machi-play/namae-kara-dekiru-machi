#!/usr/bin/env python3
"""[lonestep] raised ground that a street cut off from the hill comes down (the wide rule; goes on top of fix_lonestep1.py, whose narrow rule it replaces).
What was wrong (「道で切られたらリセットです。2個あったとしても違和感なので」): the hill's lowest terrace (level 2) reaches across a street. The street is always cut
    down to level 1, so the terrace's plots on the far side are left as a raised patch of their own: one plot, a pair or a block of up to eight, with or without
    houses, a step above the street and everything round them. The narrow rule lowered only a single empty plot.
The fix: at the very end of the layout (after every random draw, so nothing else in the town changes) the raised plots (level 2 and up) are grouped edge to edge.
    A group that holds hill ground (a plot of level 3 or more, where nothing is ever built) is the hill itself with its terraces and stays. Any other group is
    cut off from the hill (streets, level 1, are never part of a group) and comes down to level 1, houses, sheds and trees with it: the ground, its earth faces,
    plinths, steps and fences are all drawn from the plots' levels.
Not changed: the hill and every terrace joined to it; a cut-off group that holds or touches something made for its level (a landmark's site or forecourt, a pond,
    water, the waterfall, the lookout, rice terraces, a grove or field, a railway) stays whole as it is.
usage: fix_lonestep.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
EDITS = [
 ("  /* [lonestep] a single plot of plain lawn (at most trees on it) left one step up with nothing at its level beside it (the terrace's end that the street cut off) comes down to the ground round it.\n"
  "     Here, after every random draw of the layout, so nothing else in the town changes; a plot with a house, a raised run of two or more and the hill (3 steps up) stay */\n"
  "  all.forEach(c=>{if(c.t==='grass'&&c.e===2&&(!c.o||c.o.k==='t')&&!c.clear&&!c.use&&!c.fld&&!c.flw&&!c.grv&&!c.pond&&!c.wet&&!c.bsn&&!c.fallc&&!c.tana&&!c.fore&&!c.fst&&!c.lkp&&!c.rail&&!c.railCut\n"
  "    &&[[1,0],[-1,0],[0,1],[0,-1]].every(([a,b])=>!(C[c.i+a]?.[c.j+b]?.e>=2)))c.e=1});\n",
  "  /* [lonestep] raised ground that a street cut off from the hill comes down to the ground round it: the raised plots (level 2 and up) are grouped edge to edge; a group with hill ground in it\n"
  "     (level 3 or more) is the hill with its terraces and stays, any other (one plot or a block, with its houses, sheds and trees) goes to level 1. A group that holds anything but lawn, houses,\n"
  "     trees and small uses, or has a railway beside it, stays whole. Here, after every random draw of the layout, so nothing else in the town changes */\n"
  "  {const D4=[[1,0],[-1,0],[0,1],[0,-1]],seen=new Set(),plain=c=>c.t==='grass'&&(!c.o||c.o.k==='t'||c.o.k==='b')&&!c.fld&&!c.grv&&!c.pond&&!c.wet&&!c.bsn&&!c.fallc&&!c.tana&&!c.fore&&!c.fst&&!c.lkp&&!c.rail&&!c.railCut;\n"
  "    all.forEach(c=>{if(c.e<2||seen.has(c))return;const G=[c];seen.add(c);let keep=false;\n"
  "      for(let k=0;k<G.length;k++){const p=G[k];if(p.e>=3||!plain(p))keep=true;D4.forEach(([a,b])=>{const n=C[p.i+a]?.[p.j+b];if(!n)return;if(n.rail)keep=true;if(n.e>=2&&!seen.has(n)){seen.add(n);G.push(n)}})}\n"
  "      if(!keep)G.forEach(p=>{p.e=1})})}\n"),
]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for old, new in EDITS:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
for old, new in EDITS:
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
