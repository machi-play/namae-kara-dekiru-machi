#!/usr/bin/env python3
"""[seams] joints that show on one continuous surface (user, 12/31: "remove the step here", "remove the joint lines",
"also look for other places that are one surface but show a seam", "align the side of here and here").

--part roadline
  What the line was: every plot (a street cell, a lawn, a square) has a top slab 8 cm thick, a box. Where two plots stand at the same
  height their tops meet edge to edge, exactly, but both boxes still had their side faces standing in the joint, hidden under the surface
  (their top edge had been let down 2 mm so that they would not show). Seen at a slant such a face lies almost edge-on to the eye, and the
  graphics card's depth test cannot hold a nearly edge-on face 2 mm under another surface: one sample of a pixel in four lets it through, and
  it is lit as a wall facing away from the sun. That is the thin dark hairline straight across the carriageway from kerb to kerb (and, fainter,
  between two lawns): no gap, no step, no shadow, just a hidden wall leaking through. It never showed right under the camera, only to the sides.
  Fix: where the next plot has a whole top slab at the same height, the side face in the joint is not built at all. With nothing standing in
  the joint the two tops share one edge and the surface is unbroken. (Next to water, a basin, a stair notch, a landmark's floor or a bridge the
  face is kept as it was.) Fewer triangles, nothing new drawn.

No random draw is added, removed or moved.
usage: fix_seams.py (--check | -o OUT) --src IN [--part roadline ...]   (default: every part)"""
import argparse, os, sys
PARTS = {
 'roadline': [
  ("const seamCap=(c,w,h,d,NT)=>{const g=new THREE.BoxGeometry(w,h,d),P=g.attributes.position;[[0,1,0],[4,-1,0],[16,0,1],[20,0,-1]].forEach(([s,a,b])=>{const n=C[c.i+a]?.[c.j+b];",
   "const seamCap=(c,w,h,d,NT)=>{const g=new THREE.BoxGeometry(w,h,d),P=g.attributes.position,cut=[];[[0,1,0],[4,-1,0],[16,0,1],[20,0,-1]].forEach(([s,a,b])=>{const n=C[c.i+a]?.[c.j+b];"),
  ("for(let k=s;k<s+4;k++)if(P.getY(k)>0)P.setY(k,P.getY(k)-(winter?.01:.002))});return g};",
   "/* [seams] the next plot has a whole top slab at this height: no side face is built in the joint at all (hidden 2 mm under the surface it leaked through as a dark hairline across the street) */if(!n.wet&&!n.bsn&&!notchOf(n)){cut.push(s/4);return}\n"
   "        for(let k=s;k<s+4;k++)if(P.getY(k)>0)P.setY(k,P.getY(k)-(winter?.01:.002))});if(cut.length)g.setIndex([...g.index.array].filter((v,k)=>!cut.includes(Math.floor(k/6))));return g};"),
 ],
}
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--part', action='append', choices=sorted(PARTS))
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for p in (a.part or sorted(PARTS)):
    for o, n in PARTS[p]:
        if t.count(o) != 1:
            sys.exit('%s: anchor x%d: %s' % (p, t.count(o), o[:60]))
        t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
