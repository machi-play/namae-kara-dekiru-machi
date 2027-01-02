#!/usr/bin/env python3
"""[seaslab] the sandy shelf under the sea showed as a slab: a hard straight edge and a darker vertical face in the water (later_list 312).

Cause: where a sea cell's shelf (its flat part at y=-.12) meets sea without a shelf (or the island's edge), a vertical sand
face closes the 6 cm step down to the floor (-.18). That face is drawn DoubleSide with its normals set straight up; seen from
its back (half of the edges, by how their triangles are wound) three.js flips the normal, so it is lit from below and shows
as a dark band, and at a shelf corner as a dark sliver. The step itself, a ruler-straight 6 cm ledge, is also not how a
real shelf ends.

  python3 fix_seaslab.py --variant N [-o OUT] [--src index.html]   write the patched app (OUT must not be the main app)
  python3 fix_seaslab.py --check [--src index.html]                 only verify that every anchor is found exactly once

  --variant 0  the app unchanged (現在)
  --variant 1  段はそのまま、面の向きをそろえる: the step's face is wound to face the open water and drawn front-side only, so it is lit as the level sand and never from below
  --variant 2  なだらかな駆け下がり: no step in the sea; the shelf itself runs down to the sea floor over its last .35 toward sea without a
               shelf (a smooth toe, like the 駆け上がり at the edge of a real sandbank), so the vertical face is gone; only at the island's
               edge a sand face still closes the shelf (seen through the water's side), wound and drawn as in 1; the slope from the beach
               also levels off smoothly into the shelf's flat (no crease, which showed as a pale line along the coast)

Every replacement is exact-once. Nothing here draws from the town's random stream, so every town lays out as before.
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

# the shelf's height at each point of its grid (the highest of the slopes from the shores, never above the beach top)
A_H = "fa[k]=fk;ow[k]=WPH(x0+wx,z0+wz);ps.setY(k,Math.min(h,Math.max(...src.map(q=>q[2]))));"
# the vertical sand face that closes the step from the shelf's edge down to the floor
A_SK = "          /* where the shelf's edge stands over the lower floor (-.18: the island's edge, or a sea or river cell with no shelf of its own) a sand face closes the step straight down to\n             the floor, so no slot under the shelf (and the dark ground at the shore behind it) shows through the water's side; at the island's edge it stands 4 mm inside the water's side.\n             It is lit as the level sand is (normals up), so it reads as part of the same sand bed, not as a shaded band */\n          {const SK=[],shf=n=>n.t==='sea'&&[[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]].some(([a,b])=>lowL(C[n.i+a]?.[n.j+b]));\n            [[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{const n=C[c.i+a]?.[c.j+b];if(n&&(!isW(n)||shf(n)))return;const e=n?.5:.496,E=[];\n              for(let k=0;k<ps.count;k++){const u=ps.getX(k)-x0,v=ps.getZ(k)-z0;if(Math.abs((a?a*u:b*v)-.5)<1e-4)E.push([a?v:u,ps.getY(k)])}E.sort((p,q)=>p[0]-q[0]);\n              const P=(t,y)=>a?[x0+a*e,y,z0+t]:[x0+t,y,z0+b*e];for(let k=0;k+1<E.length;k++){const [t0,y0]=E[k],[t1,y1]=E[k+1];SK.push(...P(t0,y0),...P(t1,y1),...P(t1,-.18),...P(t0,y0),...P(t1,-.18),...P(t0,-.18))}});\n            if(SK.length){const gs=new THREE.BufferGeometry();gs.setAttribute('position',new THREE.Float32BufferAttribute(SK,3));upN(gs);put(gs,'#dcc394',{side:THREE.DoubleSide,flatShading:false},false,true)}}"
# the face's material: DoubleSide, so its back is lit from below
A_PUT = "put(gs,'#dcc394',{side:THREE.DoubleSide,flatShading:false},false,true)"

V1_SEG = "SK.push(...P(t0,y0),...P(t1,y1),...P(t1,-.18),...P(t0,y0),...P(t1,-.18),...P(t0,-.18))"
V1_SEG_NEW = ("/* wound to face the open water (away from the shelf) on every side, so the front side is the side one sees */"
              "if(a-b<0)SK.push(...P(t0,y0),...P(t1,-.18),...P(t1,y1),...P(t0,y0),...P(t0,-.18),...P(t1,-.18));else SK.push(...P(t0,y0),...P(t1,y1),...P(t1,-.18),...P(t0,y0),...P(t1,-.18),...P(t0,-.18))")
V1_PUT = "put(gs,'#dcc394',{flatShading:false},false,true)"

V2_H = ("fa[k]=fk;ow[k]=WPH(x0+wx,z0+wz);"
        "/* the toe: within TOE of sea without a shelf (or a river) the shelf runs smoothly down to the floor (to 3 mm over it), so it ends in a slope, never in a step */"
        "const dd=Math.min(TOE,...DR.map(([a,b])=>Math.hypot(Math.max(Math.abs(u-a)-.5,0),Math.max(Math.abs(v-b)-.5,0))));"
        "ps.setY(k,-.177+(Math.min(h,Math.max(...src.map(q=>q[2])))+.177)*THREE.MathUtils.smoothstep(dd,0,TOE));/* 3 mm over the floor at its foot, so where two sides fall away together the corner never lies flat on the floor */")
A_LY = "if(src.length){const ly=-.12,RUN=.55,"
V2_LY = ("if(src.length){const ly=-.12,RUN=.55,TOE=.35,"
         "shf=n=>n.t==='sea'&&[[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]].some(([a,b])=>lowL(C[n.i+a]?.[n.j+b])),"
         "DR=[[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]].filter(([a,b])=>{const n=C[c.i+a]?.[c.j+b];return n&&isW(n)&&!shf(n)})/* the neighbours in the island whose floor lies bare at -.18 */,")
# v2 keeps a sand face only at the island's edge (seen through the water's side), wound and drawn as in v1
V2_SK = (A_SK.replace("""          /* where the shelf's edge stands over the lower floor (-.18: the island's edge, or a sea or river cell with no shelf of its own) a sand face closes the step straight down to
             the floor, so no slot under the shelf (and the dark ground at the shore behind it) shows through the water's side; at the island's edge it stands 4 mm inside the water's side.""",
"""          /* at the island's edge a sand face closes the shelf straight down to the floor (-.18), 4 mm inside the water's side, so no slot under the shelf
             (and the dark ground at the shore behind it) shows through the water's side.""")
          .replace("{const SK=[],shf=n=>n.t==='sea'&&[[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]].some(([a,b])=>lowL(C[n.i+a]?.[n.j+b]));", "{const SK=[];")
          .replace("if(n&&(!isW(n)||shf(n)))return;const e=n?.5:.496,E=[];", "if(n)return;const e=.496,E=[];")
          .replace(V1_SEG, V1_SEG_NEW).replace(A_PUT, V1_PUT))
assert V2_SK.count("{const SK=[];") == 1 and V2_SK.count("if(n)return;") == 1 and V2_SK.count("if(a-b<0)") == 1 and V2_SK.count("{flatShading:false}") == 1

# the slope from a shore down to the plateau: a straight run with a crease where it meets the flat, which shows through the water as a pale line along the coast
A_RUN = "const t=hy-(hy-ly)*Math.min(d,RUN)/RUN,"
V2_RUN = "const t=hy-(hy-ly)*(x=>x+x*x-x*x*x)(Math.min(d,RUN)/RUN)/* the same slope at the shore, levelling off smoothly into the plateau: no crease */,"

VARIANTS = [0, 1, 2]


def edits(variant):
    if variant == 1:
        return [(V1_SEG, V1_SEG_NEW), (A_PUT, V1_PUT)]
    if variant == 2:
        return [(A_LY, V2_LY), (A_RUN, V2_RUN), (A_H, V2_H), (A_SK, V2_SK)]
    return []


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %r' % (n, a[:100]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', dest='out')
    ap.add_argument('--src', default=MAIN)
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        ok = True
        for name, anc in (('height', A_H), ('ly', A_LY), ('run', A_RUN), ('skirt', A_SK), ('put', A_PUT), ('seg', V1_SEG)):
            n = src.count(anc)
            print('%-7s %d' % (name, n))
            ok &= n == 1
        sys.exit(0 if ok else 1)
    if a.variant is None:
        ap.error('--variant or --check')
    out = a.out or a.src
    if os.path.realpath(out) == os.path.realpath(MAIN):
        sys.exit('refusing to write the main app (%s): give -o elsewhere' % MAIN)
    open(out, 'w', encoding='utf-8').write(apply(src, edits(a.variant)))
    print('variant', a.variant, '->', out)


if __name__ == '__main__':
    main()
