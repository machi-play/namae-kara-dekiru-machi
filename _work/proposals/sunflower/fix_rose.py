#!/usr/bin/env python3
"""バラ (later_list 299): a name's 薔薇・ばら・rose brings roses as they are really grown, not a flower field.
v1: つるバラのフェンス - climbing roses trained along a low white fence beside two houses
v2: バラ園 - a formal rose garden on the field's plots: stone-edged rectangular beds of bushes with lawn paths between and a four-post rose arch over the head of the middle path
    (after 旧古河庭園 and park rose gardens); smooth leaf masses on canes standing on the soil, cup-shaped blooms rising out of the leaves
v3: バラ園と散歩道 - v2's garden with the roses as a rose garden grows them and walks to stroll on (after 神代植物公園 ばら園 and 旧古河庭園): low loose bushes on
    visible canes with many blooms on their top and outer face, walks of the town's park footpath between, round and beside the beds, a way in from
    the nearest street when no lot of the garden meets one, and a visitor strolling on a walk of each lot
usage: fix_rose.py --check [--src IN] | --variant 1|2|3 [--src IN] -o OUT   (never writes the main file)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gardencore as G
GARDEN = ("const c=P[(s.c.i*3+s.c.j)%5];[-1,1].forEach(e=>{const bx=x0+e*.21;"
          "/* the whole bed, to its kerbs, clear of every tree crown and flight of steps */if(![-.13,0,.13].every(u=>[-.36,-.18,0,.18,.36].every(v=>gdnFree(bx+u,z0+v,.02))))return;"
          "/* the bed: a low stone edging (four kerbs, 12 mm proud) round soil 8 mm proud, the bushes standing on the soil */"
          "[-1,1].forEach(f=>{put(new THREE.BoxGeometry(.012,.024,.72).translate(bx+f*.124,ty,z0),'#c9bba2');put(new THREE.BoxGeometry(.236,.024,.012).translate(bx,ty,z0+f*.354),'#c9bba2')});"
          "put(new THREE.BoxGeometry(.235,.018,.695).translate(bx,ty-.001,z0),'#6b4a33');"
          "[-.055,.055].forEach(u=>[-.27,-.09,.09,.27].forEach(v=>K.bush(bx+u,ty+.008,z0+v,e>0?c:P[(s.c.i+s.c.j*3+1)%5],q,.92)))});"
          "/* the arch stands over the middle path between the beds at the head of the beds, its four posts on the path */"
          "if((s.c.i+s.c.j)%2===0&&[-1,1].every(e=>[-1,1].every(f=>gdnFree(x0+e*.075,z0-.415+f*.055,.03))))K.arch(x0,ty,z0-.415,0,q)")
V = {1: dict(at='side', n=2, lb='つるバラのフェンス', draw="K.fence(s,x0,ty,z0,q)"),
     2: dict(at='area', n=1, area=4, lb='バラ園', draw=GARDEN),
     3: dict(at='area', n=1, area=4, lb='バラ園', draw='K.garden3(s,x0,ty,z0,q,P)', js2='rose_walks.js')}
# v3: the way in from the street, laid before the town's plots are drawn (so its plots get the footpath and no lawn tufts)
LOOP = "    for(const c of L.all){yield;const x0=WX(c.i)+.5,z0=WX(c.j)+.5,ty=topY(c);"
def apply(t, v):
    t = G.kind(t, 'rose', 'rose.js', V[v])
    if v == 3:
        t = G.rep(t, LOOP, open(os.path.join(G.D, 'js', 'rose_approach.js'), encoding='utf-8').read() + LOOP)
    return t
if __name__ == '__main__':
    G.main(__doc__, apply, [1, 2, 3])
