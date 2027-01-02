#!/usr/bin/env python3
"""[libhedge] Nobody climbs onto a hedge (or a bench, or a flower bed); the library's hedge opens where its footpath comes in.

What was wrong: the walkers' net takes any surface up to one step (5.6 cm) above a walker's feet as ground to step up onto, as it must for kerbs and stairs.
A low clipped hedge is lower than that: the library's two front hedges stand 4.3 cm over the forecourt's paving (top .09, paving .047), so a walker strolling in the
library's grounds (a straight walk to a spot drawn at random in the plot) walked up onto the hedge beside the way in, along its top, stood there and walked back.
The round bench under the forecourt's tree is the same: its seat is 4 cm over the paving, and walkers stepped up onto it. So are low flower beds (the fountain
square's stand 3.9 cm over its paving; the library's planters under snow). Measured on a 2 cm grid over each landmark with a footpath, points a walker could step
up onto: library hedge 151, bench 172 (winter: planters 130); stadium hedge 94, bench 15; fountain square flower beds 157; castle hedge 13; temple hedge 12;
park hedge 3, bench 3; tower, building site, arcade none. (Anything a step and more high was already an obstacle: tall hedges, benches' backs, fences, walls.)
Also at the library the gap in the front hedge was centred on the entrance door (x -.16 to .242), not on the footpath from the street (x -.18 to .18):
the left hedge's end stood 2 cm into the footpath's width.

What the fix does:
  - in the walkers' net every hedge (hedgeM, hedgeR; in winter too), every bench and every flower bed (bedM) is an obstacle, never ground: its triangles are listed as a block from 10 cm to 30 cm
    and more over its own foot, so nothing of it is within a step of the ground beside it and the walkers' own clearance test keeps them off it. This holds for every landmark and
    every street, not only the library. Nothing of the drawing changes: only the list the walkers read.
  - the library's front hedges are cut to the footpath: the gap is x -.2 to .2, the footpath's width and 2 cm either side (a walker comes in on the footpath's
    middle, 20 cm clear of each hedge end), and the paved strip through the gap is the same width.
No draw of the town's random streams is added, removed or reordered (a hedge's own leaf pattern is seeded from its own ends: the library's right front hedge, 4 cm longer,
gets another pattern of the same kind). A walker strolling in grounds may now be refused a spot it used to reach over a hedge or a bench; it then tries another or turns
back, as it does for any spot it cannot reach (over a hedge, a bench or a bed), so the walkers' own stream goes on differently from there, as whenever a walker takes another way.
Each anchor must be found exactly once, or the script stops and names it.
usage: fix_libhedge.py --check --src IN  |  fix_libhedge.py --src IN -o OUT   (OUT never under /home/user/name-town)"""
import argparse, os, sys
MAIN = '/home/user/name-town'
REPL = [
    # a hedgeR hedge is marked (hedgeM's are marked userData.hedge already, benches userData.bench, flower beds userData.bed)
    ("geo(BD),mat('#ffffff',{vertexColors:true,flatShading:false,roughness:.8}));m.castShadow=m.receiveShadow=true;return m};",
     "geo(BD),mat('#ffffff',{vertexColors:true,flatShading:false,roughness:.8}));m.castShadow=m.receiveShadow=true;/* [libhedge] read by the walkers' net: never ground */m.userData.nostep=1;return m};"),
    # in the walkers' net a hedge, a bench or a flower bed is an obstacle, never ground
    ("V[v*3+2]=e[2]*x+e[6]*y+e[10]*z+e[14]}",
     "V[v*3+2]=e[2]*x+e[6]*y+e[10]*z+e[14]}"
     "/* [libhedge] nobody climbs onto a hedge, a bench or a flower bed: a low one (under a step high, 5.6 cm) would be ground to step up onto, so it is listed as a block from 10 cm to 30 cm and more over its own foot, an obstacle like a tall one */"
     "{let ns=false;for(let q=o;q;q=q.parent)if(q.userData.hedge||q.userData.nostep||q.userData.bench||q.userData.bed)ns=true;if(ns){const y0=bb.min.y;for(let v=0;v<pa.count;v++)V[v*3+1]=V[v*3+1]<y0+.004?y0+.1:Math.max(V[v*3+1],y0+.1)+.2}}"),
    # the library: the gap in the front hedge, and the paving through it, are the footpath's width and 2 cm either side
    ("pv(-.7,.76,FZ,.81);pv(-.16,.24,.81,.92)}",
     "pv(-.7,.76,FZ,.81);pv(-.2,.2,.81,.92)/* [libhedge] the footpath's width (.36) and 2 cm either side */}"),
    ("{p:[[-.52,.87],[-.16,.87]],y:.04,w:.08,h:.05},{p:[[.242,.87],[.74,.87]],y:.04,w:.07,h:.05}]",
     "{p:[[-.52,.87],[-.2,.87]],y:.04,w:.08,h:.05},{p:[[.2,.87],[.74,.87]],y:.04,w:.07,h:.05}/* [libhedge] the gap is the paved strip's */]"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o')
    a = ap.parse_args()
    t = open(a.src, encoding='utf8').read()
    for old, new in REPL:
        n = t.count(old)
        if n != 1:
            sys.exit('anchor found %d times (need 1): %s' % (n, old[:90]))
        t = t.replace(old, new)
    if a.check:
        print('ok: %d anchors, each found once' % len(REPL))
        return
    if not a.o:
        sys.exit('give --check or -o OUT')
    if os.path.realpath(a.o).startswith(MAIN + '/') or os.path.realpath(a.o) == MAIN:
        sys.exit('refusing to write under ' + MAIN)
    open(a.o, 'w', encoding='utf8').write(t)
    print('wrote', a.o)


if __name__ == '__main__':
    main()
