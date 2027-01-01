#!/usr/bin/env python3
"""[lonestep] one empty plot standing a step above everything round it.
What was wrong (「ここが急に一段上がっているのがよく分からない」, 文佳町 born in June): the mountain's lowest terrace (level 2) reaches down the island's edge past the
    cross street. The street is always cut down to level 1, so the one terrace plot on its far side is left alone: a square of lawn one step up, with an earth
    face on every side, its neighbours and the street all at level 1. (The same happens, rarely, to a noise bump of a hill town.)
The fix: at the very end of the layout (after every random draw, so nothing else in the town changes) a plot of level 2 that is plain lawn (nothing on it, or
    only trees) and has no neighbour at its own level or higher (all four sides, the island's edge aside) comes down to level 1, the level of the ground round it.
    The ground, its earth faces, the island's side and the trees are all drawn from the plot's level, so they follow.
Not changed: a plot with a house or anything else on it, a raised run of two plots or more, the hill itself (level 3 and up).
usage: fix_lonestep.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
EDITS = [
 ("T2.end='buffer'});return {N,C,all,maxE:Math.max(...all.map(c=>c.e)),ring,apex,pond,fall,lms,wf};",
  "T2.end='buffer'});\n"
  "  /* [lonestep] a single plot of plain lawn (at most trees on it) left one step up with nothing at its level beside it (the terrace's end that the street cut off) comes down to the ground round it.\n"
  "     Here, after every random draw of the layout, so nothing else in the town changes; a plot with a house, a raised run of two or more and the hill (3 steps up) stay */\n"
  "  all.forEach(c=>{if(c.t==='grass'&&c.e===2&&(!c.o||c.o.k==='t')&&!c.clear&&!c.use&&!c.fld&&!c.flw&&!c.grv&&!c.pond&&!c.wet&&!c.bsn&&!c.fallc&&!c.tana&&!c.fore&&!c.fst&&!c.lkp&&!c.rail&&!c.railCut\n"
  "    &&[[1,0],[-1,0],[0,1],[0,-1]].every(([a,b])=>!(C[c.i+a]?.[c.j+b]?.e>=2)))c.e=1});\n"
  "  return {N,C,all,maxE:Math.max(...all.map(c=>c.e)),ring,apex,pond,fall,lms,wf};"),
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
