#!/usr/bin/env python3
"""[cobbletunnel] B39 石畳の道: 「道がトンネルに入るときは、トンネルの中も石畳にする（今はトンネルの中だけふつうの道になる）」
What was wrong: in a 石畳の旧市街 town the granite pavers are drawn by the road top's shader (COBR), which the street cells' tops get. The road on the floor of a tunnel's
    bore is a slab of its own inside the hill's cell (tunCarve) and was put with the plain road material, and each portal laid the asphalt streets' white centre
    dash inside the bore, which a cobbled street does not have: so the street turned into ordinary asphalt at the mouth.
The fix: in a cobbled town
    - the bore's floor gets the same road-top material (COBR) as the street that enters it. The pattern is drawn from the town's own coordinates, so the courses and
      the stones run on through the mouth with no seam, in every season (in winter the same packed snow with the stones showing faintly);
    - the hill's cell is given the bore's axis in the shader's map of street cells (only the "way" channel; it stays a non-street cell for everything else), so the
      courses lie across the road in a bore along j as well;
    - no white centre dash inside the bore, as on the cobbled street outside.
A town that is not cobbled is drawn exactly as before (same materials, same parts). No random draw is added or moved.
usage: fix_cobbletunnel.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
EDITS = [
 ("if(!q.rail)put(fr(q)(bx(-r,r,-.013,0,o0,o1)),capC(q.c));else{",
  "if(!q.rail)put(fr(q)(bx(-r,r,-.013,0,o0,o1)),capC(q.c),cobAt(q.c)?COBR:{}/* [cobbletunnel] a cobbled street stays cobbled inside the bore */);else{"),
 ("if(!rail){const a=thru?-.5:Math.max(-.65,oB+.012),b=-.35;",
  "if(!rail&&!COB/* [cobbletunnel] a cobbled street has no centre line, in the bore as outside */){const a=thru?-.5:Math.max(-.65,oB+.012),b=-.35;"),
 ("D[k+2]=e*16});const tx=new THREE.DataTexture(D,N,N);",
  "D[k+2]=e*16});/* [cobbletunnel] a tunnel's hill cell: the bore's way, for the road on its floor */TUN.forEach((e,n)=>{if(e.j>e.i)D[(n.j*N+n.i)*4+1]=128});const tx=new THREE.DataTexture(D,N,N);"),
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
