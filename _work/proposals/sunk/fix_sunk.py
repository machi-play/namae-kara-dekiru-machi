#!/usr/bin/env python3
"""Sunk props (later_list 278: 「そもそも沈み込んでいる　他に沈み込んでいるものがないか確認」).
Props whose base was set on the plot's ground (y 0 of the landmark) or a few mm low, under the paving or lawn they stand on,
are raised onto that surface exactly (their bottom face meets the surface's top face; opposite-facing, so no new coplanar pair):
  1 野外ステージ  speaker stacks: on the .03 ground slab (were 3 cm into it)
  2 新しいビルの工事  the plaza's four planters: on the .03 paving slab (were 3 cm into it), each young tree raised with its planter (tree() takes an optional base height)
  3 病院  the two potted shrubs by the door: on the entrance apron (top .036; were 1.6 cm into it), shrub raised with its pot
  4 動物園  the three benches: on the walk (top .037, the 7 mm paving strip; legs were 7 mm into it)
(The 商店街's parked bicycle is taken away by proposals/arcadebike/fix_arcadebike.py, not here.)
usage: fix_sunk.py --src IN -o OUT  |  --check --src IN"""
import argparse, sys
MAIN = '/home/user/name-town/index.html'
R = [
 ("        [-1,1].forEach(e=>{for(let q=0;q<3;q++){B(.18,.16,.16,'#1b1d22',e*.82,q*.16,-.5);add(new THREE.CircleGeometry(.05,14),'#4a4f5a',e*.82,q*.16+.08,-.418,{},false)}});",
  "        /* standing on the ground slab (top .03), not sunk into it */[-1,1].forEach(e=>{for(let q=0;q<3;q++){B(.18,.16,.16,'#1b1d22',e*.82,.03+q*.16,-.5);add(new THREE.CircleGeometry(.05,14),'#4a4f5a',e*.82,.03+q*.16+.08,-.418,{},false)}});"),
 ("[[-.75,.82],[-.25,.85],[.25,.85],[.75,.82]].forEach(([px,pz])=>{B(.18,.07,.18,'#bfb6a3',px,0,pz);tree(px,pz,.3)});",
  "[[-.75,.82],[-.25,.85],[.25,.85],[.75,.82]].forEach(([px,pz])=>{B(.18,.07,.18,'#bfb6a3',px,.03,pz)/* on the paving slab (top .03); its young tree raised with it, the trunk's foot 5 mm above the box's floor so the two bottoms are not one plane */;tree(px,pz,.3,undefined,.035)});"),
 ("const tree=(px,pz,h=.5,col)=>{const tm=treeM(col||(T.season==='秋'?'#e08a3a':T.season==='春'?'#f38db3':'#5aa35a'),Math.abs(Math.round(px*97+pz*31)),h);if(tm){tm.position.set(px,0,pz);g.add(tm)}};",
  "const tree=(px,pz,h=.5,col,py=0)=>{const tm=treeM(col||(T.season==='秋'?'#e08a3a':T.season==='春'?'#f38db3':'#5aa35a'),Math.abs(Math.round(px*97+pz*31)),h);if(tm){tm.position.set(px,py,pz);g.add(tm)}};"),
 ("[-.62,-.22].forEach(px=>{CYL(.025,.02,.045,'#d9d4ca',px,.02,tf+.06);add(new THREE.SphereGeometry(.035,10,8),hedgeT,px,.09,tf+.06,{flatShading:false})});",
  "/* on the entrance apron (top .036) */[-.62,-.22].forEach(px=>{CYL(.025,.02,.045,'#d9d4ca',px,.036,tf+.06);add(new THREE.SphereGeometry(.035,10,8),hedgeT,px,.106,tf+.06,{flatShading:false})});"),
 ("const bench=(bx,bz,ry)=>{const h=benchG(g,bx,.03,bz,ry);",
  "const bench=(bx,bz,ry)=>{/* on the walk's paving (top .037), not 7 mm into it */const h=benchG(g,bx,.037,bz,ry);"),
]
def apply(t):
    for a, b in R:
        n = t.count(a)
        if n != 1: sys.exit('anchor x%d: %s' % (n, a[:80]))
        t = t.replace(a, b)
    return t
p = argparse.ArgumentParser(); p.add_argument('--src', default=MAIN); p.add_argument('-o'); p.add_argument('--check', action='store_true')
p.add_argument('--variant', type=int, default=1, choices=[1])
a = p.parse_args(); t = open(a.src, encoding='utf8').read()
if a.check: apply(t); print('check ok (%d replacements, each exactly once)' % len(R)); sys.exit()
if not a.o: sys.exit('refusing: give -o OUT')
import os
if os.path.realpath(a.o) == os.path.realpath(MAIN) or os.path.realpath(a.o).startswith('/home/user/name-town/'): sys.exit('refusing: never write the main app')
open(a.o, 'w', encoding='utf8').write(apply(t)); print('wrote', a.o)
