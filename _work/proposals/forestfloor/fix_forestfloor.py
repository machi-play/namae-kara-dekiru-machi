#!/usr/bin/env python3
"""深い森: no dark rectangles of forest floor on the lawn (review: 「深い森だけど、ここの色の違いが気になる」, two bare dark plots circled).
What it was: fix_forest.py darkens the whole top of every woods plot (leaf litter, needle litter or moss; half as dark on a plot at the woods' edge).
That colour is part of the ground, so it is there before any tree: while the town comes down (the reveal 「ぽよん」) every plant waits until the buildings
have landed, and for about two seconds the woods are bare dark rectangles with straight edges along the plot lines. Once the trees stand, the same
rectangles still show wherever a woods plot has a corner or a side without a tree.
  1 木の足もとだけ: the ground of a woods plot is plain lawn like any plot. The floor is a flat round patch under each tree of the woods, as wide as its
    crown, in the same floor colour (now one strength everywhere). It belongs to the plants, so it grows with the trees in the reveal; patches of trees
    side by side run together, and where no tree stands the lawn shows. No patch in winter (snow), none on a flight of steps.
  2 色を変えない: no floor colour at all; the woods stand on the plain lawn.
Applies on top of fix_forest.py (any --variant 1|2|3), with or without fix_forest2.py and fix_forestside.py after it, in any order with those two:
  body -> fix_forest.py --variant N -> [fix_forest2.py] -> [fix_forestside.py] -> fix_forestfloor.py --variant 1|2
(the body alone has no forest floor: it is refused). No draw of any random stream is added, removed or moved: every tree and plant stands where it stood.
usage: fix_forestfloor.py --variant 1|2 --src IN -o OUT  |  --check --src IN
"""
import argparse, os, re, sys
MAIN = '/home/user/name-town'

# the ground colour: fix_forest.py's tinted cap (its colours and strength differ by its variant, so they are read from it)
R_CAP = re.compile(r"    /\* \[forest\] the floor under the trees: [^\n]*? \*/\n"
                   r"    const capC=c=>FST\(c\)&&!winter\?mix\(capC0\(c\),(\{[^{}]*\})\[T\.season\],FSE\(c\)\.length\?(\.\d+)\*\.55:(\.\d+)\):capC0\(c\),capC0=c=>\{if\(c\.t==='sand'\)")
def cap(m, v):
    col, k, k2 = m.groups()
    assert k == k2
    if v == 2:
        return ("    /* [forestfloor] the woods stand on the plain lawn: no floor colour */\n"
                "    const capC=c=>{if(c.t==='sand')")
    return ("    /* [forestfloor] a woods plot's ground is plain lawn; FLC: the colour of the floor under its trees (wood() lays a patch of it under each tree) */\n"
            f"    const FLC=c=>mix(capC(c),{col}[T.season],{k}),capC=c=>{{if(c.t==='sand')")

# wood(): a patch under each tree
A_DEF = "        /* trunks: crowns may overlap, but no trunk stands inside another tree's crown */\n"
B_DEF = ("        /* [forestfloor] the floor: a flat round patch under each tree, as wide as its crown (so, like the crown, inside the plot on every side where the woods stop);\n"
         "           a plant for the reveal, so it grows with the trees. Each plot's patches lie at a height of their own (5 to 7.4 mm), so patches meeting across a plot line never fight */\n"
         "        litter=(x,z,r)=>{if(!winter&&!onSteps(x,z,r))rvAs(RVPL,()=>cyl(r,r,.005+(c.i*3+c.j*5)%7*.0004,10,x,ty,z,FLC(c),undefined,false))},\n") + A_DEF
A_TREE = "mine.push([x,z,r]);"
B_TREE = A_TREE + "litter(x,z,r);"

def once(t, a, b):
    n = t.count(a)
    if n != 1:
        sys.exit(f'anchor x{n}: {a[:90]}')
    return t.replace(a, b)

def patch(t, v):
    if '[forestfloor]' in t:
        sys.exit('already applied')
    ms = R_CAP.findall(t)
    if len(ms) != 1:
        sys.exit(f"anchor x{len(ms)}: fix_forest.py's floor colour (apply fix_forest.py first)")
    t = R_CAP.sub(lambda m: cap(m, v), t)
    if v == 1:
        t = once(t, A_DEF, B_DEF)
        t = once(t, A_TREE, B_TREE)
    return t

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--variant', type=int, choices=(1, 2)); ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = open(a.src, encoding='utf8').read()
    if a.check:
        for v in (1, 2):
            patch(t, v)
        print('ok: anchors found exactly once (both variants)'); sys.exit(0)
    if not a.o or not a.variant:
        sys.exit('give --variant 1|2 and -o OUT, or --check')
    if os.path.realpath(a.o).startswith(MAIN + '/') or os.path.realpath(a.o) == MAIN:
        sys.exit('refusing to write into ' + MAIN)
    open(a.o, 'w', encoding='utf8').write(patch(t, a.variant))
    print('wrote', a.o)
