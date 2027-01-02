#!/usr/bin/env python3
"""見晴らし公園の入口と、すぐ横まで上がってくる階段 (later_list 395)
「なんで絶対こっちの方が近いのにそっちを向いているの？」: in 丘のまち (the 見晴らし公園 test page, 案1/案2) a town flight of steps
comes up from the lower lawn right beside the park, yet the park's gate opens on the far side.

Cause: on top of fix_lookoutway.py (v1, v2) the gate goes to the plot beside the park that the walk from the streets reaches
in the fewest plots. Here two plots tie (6 plots each): the plot on the far side, reached across the lawn from another flight,
and the top of the flight beside the park. The tie was broken only by the fixed order of the park's sides
(+z, +x, -x, -z), so the far side won.

Fix: on a tie, the plot that a town flight of steps comes up onto (a shared flight between two lawns, or a level's flight up
from its street) wins over plain lawn. Then the old side order applies. No random draw. That flight is kept as the gate's
own: the pruning of needless flights and the moves that keep two flights apart leave it where it is (in v2 this was
already so for the flight at the end of the gravel path).

Bases: needed on fix_lookoutway.py v1 and v2 output. Main is not affected: there the park lays its own path down to a street
and its gate is chosen with that path. Run on main, this script refuses.
usage: fix_stairdir.py --src IN -o OUT  |  --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'

R = []
# the gate: on a tie in the walk from the streets, the top of a town flight first
R.append(("let gate=null;for(const [gentle,mx] of [[1,.35],[0,.65]]){",
          "/* [stairdir] (later_list 395) a plot that a town flight of steps comes up onto (a shared flight between lawns, or a level's flight from its street; not a door's) */"
          "const lkUp=q=>LSTAIR.some(f=>f.c===q&&f.c.o?.k!=='b')||(e=>!!e&&typeof e==='object'&&!e.mid)(STAIRS.get(q))?0:1;"
          "let gate=null;for(const [gentle,mx] of [[1,.35],[0,.65]]){"))
R.append(("gate=[...G.keys()].filter(q=>dist.has(q)).sort((p,q)=>dist.get(p)-dist.get(q))[0]||wayTo(",
          "gate=[...G.keys()].filter(q=>dist.has(q)).sort((p,q)=>dist.get(p)-dist.get(q)||lkUp(p)-lkUp(q)/* [stairdir] on a tie, where a flight comes up beside the park */)[0]||wayTo("))
R.append(("if(!gate)return null;lkFace(R,G.get(gate),gate);R.gate=gate;",
          "if(!gate)return null;lkFace(R,G.get(gate),gate);R.gate=gate;"
          "/* [stairdir] the flight that comes up at the gate stays there */if(!lkUp(gate)){LSTAIR.forEach(f=>{if(f.c===gate)f.lk=1});const e=STAIRS.get(gate);if(e&&typeof e==='object')e.lk=1}"))
# v1 only: the pruning and the moves leave a kept (lk) flight alone (v2 already does)
V1 = [("[...LSTAIR.filter(f=>f.c.o?.k!=='b'&&!f.zp).map(f=>[1,f,f.c,nb(f.c,f.a,f.b)]),...[...STAIRS].filter(([c,e])=>typeof c==='object'&&!e.mid&&",
       "[...LSTAIR.filter(f=>f.c.o?.k!=='b'&&!f.zp&&!f.lk).map(f=>[1,f,f.c,nb(f.c,f.a,f.b)]),...[...STAIRS].filter(([c,e])=>typeof c==='object'&&!e.mid&&!e.lk&&"),
      ("mv=f=>f.c.o?.k!=='b'&&!f.zp,", "mv=f=>f.c.o?.k!=='b'&&!f.zp&&!f.lk,")]
V2_MARK = "mv=f=>f.c.o?.k!=='b'&&!f.zp&&!f.lk,"


def apply(t):
    if 'const LKG=' not in t:
        sys.exit('not a fix_lookoutway.py (v1/v2) build: main lays the park its own path, nothing to change here')
    if '[stairdir]' in t:
        sys.exit('already applied')
    rs = R + ([] if V2_MARK in t else V1)
    for old, new in rs:
        n = t.count(old)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, old[:80]))
        t = t.replace(old, new)
    return t


p = argparse.ArgumentParser()
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if a.check:
    apply(t)
    print('check ok', 'v2' if V2_MARK in t else 'v1')
    sys.exit()
if not a.o or os.path.realpath(a.o).startswith('/home/user/name-town/'):
    sys.exit('refusing: give -o, outside /home/user/name-town/')
open(a.o, 'w', encoding='utf8').write(apply(t))
print('wrote', a.o)
