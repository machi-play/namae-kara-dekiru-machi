#!/usr/bin/env python3
"""深い森: the woods run right to the island's edge (review: 「森だけど、島の端に森を置かないみたいな配慮は要らない」, the bare strip between the woods and the rim circled).
What it was: wood() (fix_forest.py) keeps every crown inside its plot on each side where the woods stop, 4 cm clear. The island's rim was such a side, so along
the rim a strip as wide as a crown (a third of a plot in the cedar rows: the whole outer row) stayed bare, with only the 林縁 shrubs on it.
Now the rim is no such side: there a tree only has to stand on the ground, its trunk's foot on the plot and its trunk at least half its crown's reach in from
the edge, so a crown hangs over the cliff by half its reach at most and no trunk floats. No 林縁 shrubs along the rim (there is no town to meet there).
A crown over the rim is drawn whole (「端に置くと穴が開くのか」「木ははみ出していいよ」): every model's material is clipped at the island's bounds (made for the cars that
drive off the edge), which cut such a crown open (a one-sided shell, its inside not drawn: rings and holes). The copies of the tree and bush models (PLANT) now
use their material without those planes, in every town; nothing else is unclipped.
Every other side is as before (a street, its pavement, a house, a landmark, a lot use, higher ground, water: the crown stays inside the plot).
Random draws: only wood()'s own stream of each plot at the rim (seeded by the town and the plot's place) makes fewer draws, the ones of the shrubs left out,
so that plot's low plants under the trees may stand elsewhere; the town's stream and layout() are untouched.
Applies after fix_forest.py (any --variant), anywhere later in the chain:  body -> fix_forest.py -> fix_forest2.py -> fix_forestfloor.py -> fix_forestpark.py -> fix_forestrim.py
usage: fix_forestrim.py --src IN -o OUT  |  --check --src IN
"""
import argparse, os, sys
MAIN = '/home/user/name-town'

A_FIT = "if(d<(open(a,b)?tr:r+pad(a,b,r)))return false}"
B_FIT = "if(d<(open(a,b)?tr:C[c.i+a]?.[c.j+b]?r+pad(a,b,r):/* [forestrim] the island's rim: the trunk half the crown's reach in from it */Math.max(tr,r/2)))return false}"
# the 林縁 (the coppice and the shrine grove have one; the cedar plantation has none)
A_EDGE = "E.forEach(([a,b])=>{const n=C[c.i+a]?.[c.j+b];if(n&&n.o&&(n.o.k==='b'||n.o.k==='lm'))return;"
B_EDGE = "E.forEach(([a,b])=>{const n=C[c.i+a]?.[c.j+b];if(!n/* [forestrim] nor along the island's rim */||n.o&&(n.o.k==='b'||n.o.k==='lm'))return;"

# a plant's copies are drawn whole: the models' materials are cut at the island's bounds (for the cars that drive off the edge), which left a crown over the rim an open shell
A_INST = "const im=new THREE.InstancedMesh(pt.g,e.tint&&pt.tint?tinted(pt.m,e.tint):pt.m,e.list.length);"
B_INST = ("const mt=e.tint&&pt.tint?tinted(pt.m,e.tint):pt.m,im=new THREE.InstancedMesh(pt.g,PLANT.test(e.k)?whole(mt):mt,e.list.length);")
A_FLUSH = "  const flushI=p=>{IN.forEach(e=>MODELS[e.k].parts.forEach(pt=>{"
B_FLUSH = ("  /* [forestrim] a tree or a bush is never cut at the island's edge (a crown may hang over it, whole): its material without the island's clipping planes, one copy per material */\n"
           "  const WHOLE=new Map(),whole=m=>{let c=WHOLE.get(m);if(!c){c=m.clone();c.clippingPlanes=null;WHOLE.set(m,c)}return c};\n") + A_FLUSH

def patch(t):
    if '[forestrim]' in t:
        sys.exit('already applied')
    n = t.count(A_FIT)
    if n != 1:
        sys.exit(f'anchor x{n}: {A_FIT} (apply fix_forest.py first)')
    t = t.replace(A_FIT, B_FIT)
    for a, b in ((A_INST, B_INST), (A_FLUSH, B_FLUSH)):
        if t.count(a) != 1:
            sys.exit(f'anchor x{t.count(a)}: {a[:70]}')
        t = t.replace(a, b)
    n = t.count(A_EDGE)
    if n > 1:
        sys.exit(f'anchor x{n}: {A_EDGE[:60]}')
    return t.replace(A_EDGE, B_EDGE), 3 + n

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t, n = patch(open(a.src, encoding='utf8').read())
    if a.check:
        print(f'ok: {n} anchor(s) found exactly once'); sys.exit(0)
    if not a.o:
        sys.exit('give -o OUT, or --check')
    if os.path.realpath(a.o).startswith(MAIN + '/') or os.path.realpath(a.o) == MAIN:
        sys.exit('refusing to write into ' + MAIN)
    open(a.o, 'w', encoding='utf8').write(t)
    print('wrote', a.o)
