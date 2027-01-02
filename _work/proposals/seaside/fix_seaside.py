#!/usr/bin/env python3
"""[seaside] 419 「海の下に見えているこの線を見えなくしたい」「地面だと思う」

Cause: the sandy shelf under the sea near a low shore ends 6 cm above the sea floor where it meets a sea cell without a shelf (or the island's
edge), with nothing closing that step. Seen through the see-through side of the sea, the eye looks into that slot under the shelf and sees the
dark earth face of the land at the shore behind it: a thin dark line across the water's side (it is the ground, as the user thought).

  python3 fix_seaside.py --variant N --src IN.html -o OUT.html   write the patched app to OUT (refuses to write the main app)
  python3 fix_seaside.py --check --src IN.html                   only verify that every anchor occurs exactly once; writes nothing

  --variant 0  the app unchanged (現在)
  --variant 1  砂の段を閉じる: where the shelf's edge stands over a lower floor (the island's edge, or a neighbouring sea or river cell with no
               shelf of its own) a sand face of the shelf's own colour runs from the shelf's edge straight down to the floor, so the shelf
               reads as one solid sand bank, as the drop-off (かけあがり) of a real sandy beach does; at the island's edge it stands 4 mm inside the
               water's side. The face is lit as the level sand is, so it does not show as a band of its own. Nothing else of the sea changes.

Every replacement is exact-once. Nothing draws from the town's random stream.
"""
import argparse, hashlib, os, sys

MAIN = '/home/user/name-town/index.html'

EDITS = [
  ("g.translate(x0,0,z0);g.computeVertexNormals();put(g.clone(),'#dcc394',{side:THREE.DoubleSide},false,true);",
   "g.translate(x0,0,z0);g.computeVertexNormals();put(g.clone(),'#dcc394',{side:THREE.DoubleSide},false,true);\n"
   "          /* where the shelf's edge stands over the lower floor (-.18: the island's edge, or a sea or river cell with no shelf of its own) a sand face closes the step straight down to\n"
   "             the floor, so no slot under the shelf (and the dark ground at the shore behind it) shows through the water's side; at the island's edge it stands 4 mm inside the water's side.\n"
   "             It is lit as the level sand is (normals up), so it reads as part of the same sand bed, not as a shaded band */\n"
   "          {const SK=[],shf=n=>n.t==='sea'&&[[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]].some(([a,b])=>lowL(C[n.i+a]?.[n.j+b]));\n"
   "            [[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{const n=C[c.i+a]?.[c.j+b];if(n&&(!isW(n)||shf(n)))return;const e=n?.5:.496,E=[];\n"
   "              for(let k=0;k<ps.count;k++){const u=ps.getX(k)-x0,v=ps.getZ(k)-z0;if(Math.abs((a?a*u:b*v)-.5)<1e-4)E.push([a?v:u,ps.getY(k)])}E.sort((p,q)=>p[0]-q[0]);\n"
   "              const P=(t,y)=>a?[x0+a*e,y,z0+t]:[x0+t,y,z0+b*e];for(let k=0;k+1<E.length;k++){const [t0,y0]=E[k],[t1,y1]=E[k+1];SK.push(...P(t0,y0),...P(t1,y1),...P(t1,-.18),...P(t0,y0),...P(t1,-.18),...P(t0,-.18))}});\n"
   "            if(SK.length){const gs=new THREE.BufferGeometry();gs.setAttribute('position',new THREE.Float32BufferAttribute(SK,3));upN(gs);put(gs,'#dcc394',{side:THREE.DoubleSide,flatShading:false},false,true)}}"),
]

ALL = EDITS


def edits(variant):
    return [[], EDITS][variant]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=[0, 1])
    ap.add_argument('--src', required=True)
    ap.add_argument('-o')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    print('source md5', hashlib.md5(t.encode('utf-8')).hexdigest())
    bad = [(o[:80], t.count(o)) for o, _ in ALL if t.count(o) != 1]
    if bad:
        for o, n in bad:
            print('anchor x%d: %s' % (n, o))
        sys.exit(1)
    if a.check:
        print('check ok: %d anchors, each exactly once' % len(ALL))
        return
    if a.variant is None or not a.o:
        ap.error('--variant and -o are required unless --check')
    ro = os.path.realpath(a.o)
    if ro == os.path.realpath(MAIN) or ro.startswith(os.path.realpath(os.path.dirname(MAIN)) + os.sep):
        sys.exit('refusing to write into the main app folder: ' + a.o)
    for o, n in edits(a.variant):
        assert t.count(o) == 1, o[:80]
        t = t.replace(o, n)
    open(a.o, 'w', encoding='utf-8').write(t)
    print('variant %d written to %s' % (a.variant, a.o))


if __name__ == '__main__':
    main()
