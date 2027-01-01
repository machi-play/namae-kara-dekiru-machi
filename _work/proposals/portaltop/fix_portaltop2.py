#!/usr/bin/env python3
"""[portaltop2] the top of a road tunnel's portal where the hill's top is level with it: all stone, no turf (user: 「緑を置くのをやめて、全部白で」).
Before: behind the coping lay a 7 cm turf wedge, 1.6 to 2.6 cm under the hill's top, of another tone than the lawn, and 1 cm narrower than
the headwall at each end (the pale wall top showed there).
Now: where the hill's top is level with the coping's top or up to 3 cm over it (not the mountain's field, no pond, no stair notch, no
landmark let into it), the wedge is left out and the coping itself is as deep as the headwall: one stone slab from the hill's face to the
front. Over a higher hill the wedge stays (the slope is needed there), 4 mm wider than the wall at each end so no wall top shows.
A railway portal keeps its wedge (wider in the same way). No random draw is touched.
usage: fix_portaltop2.py --src IN (--check | -o OUT)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('--check', action='store_true'); ap.add_argument('-o')
a = ap.parse_args()
E = [
 ("const tunBuild=(emit,dh,rail,grassC,bore)=>{", "const tunBuild=(emit,dh,rail,grassC,bore,flat)=>{"),
 ("emit('#bdb6aa',bx(-.495,.495,Hw-.006,Hw+.028,D-.075,D+.014));",
  "emit('#bdb6aa',bx(-.495,.495,Hw-.006,Hw+.028,/* [portaltop2] flat: the coping runs back into the hill's face */flat?-.012:D-.075,D+.014));"),
 ("emit(grassC,extU([[-.016,Hw-.037],[D-.07,Hw-.037],[D-.07,Hw+.02],[-.016,Ytop]],-.47,.47));",
  "/* [portaltop2] not under the deep coping; 4 mm wider than the headwall at each end, so none of its pale top shows */"
  "if(!flat)emit(grassC,extU([[-.016,Hw-.037],[D-.07,Hw-.037],[D-.07,Hw+.02],[-.016,Ytop]],-.484,.484));"),
 (",info=tunBuild((kd,g)=>parts.push([kd,g]),dh,false,capC(n),bore);RVT=1;tMesh(parts,world,k,F);",
  ",/* [portaltop2] flat: the hill's top is level with the coping's top or up to 3 cm over it */Hc=tunH(dh,.12+TRR).Hw+.028,"
  "flat=dh>=Hc&&dh<Hc+.03&&!MSET.has(n)&&!n.wet&&!notchOf(n)&&!(n.o?.k==='lm'&&LFL[n.o.ref.lm]),"
  "info=tunBuild((kd,g)=>parts.push([kd,g]),dh,false,capC(n),bore,flat);RVT=1;tMesh(parts,world,k,F);"),
]
t = open(a.src, encoding='utf-8').read()
for old, new in E:
    if t.count(old) != 1: sys.exit('anchor x%d: %s' % (t.count(old), old[:70]))
    t = t.replace(old, new)
if a.check: print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t); print('ok')
