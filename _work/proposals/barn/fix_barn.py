#!/usr/bin/env python3
"""[barn] the petting farm's red barn (later_list 347: 「屋根が浮いているし、ちょっとざつ」).

  python3 fix_barn.py --variant N --src IN -o OUT    write IN with variant N to OUT (never the main file)
  python3 fix_barn.py --check [--src IN]             only verify that the anchor is found exactly once; writes nothing

Was: a red box with a squashed three-sided cylinder floating above it for a roof (the lighter top of the box showed through its open gable), and a
flat grey slab with two rods for a door on the long side.
Now the gable end with the doors faces the sandy pens. The walls are one prism extruded from the barn's cross-section, so the gable ends are walls too.
The roof is one bent plate, 8 mm thick, whose underside sits 1 mm into the wall tops (no gap), overhanging the eaves and both gables.
White trim (corner boards, rake boards under the roof edge on both gables, a double door and a hayloft door framed and X-braced, framed windows on the
long walls) is one merged mesh, and the dark red door and window panels another: four meshes in all (was six). The roof keeps its snow in winter.

  --variant 1  切妻（gable）: a 35° roof
  --variant 2  腰折れ屋根（gambrel）: a 60° lower and 24° upper slope, and a louvred cupola on the ridge

Every replacement is exact-once and stays clear of the horse code; nothing draws from the town's random stream, so every town lays out as before.
The anchor reads the same on the main file and on the main file with fix_horse applied.
"""
import argparse, os, sys

D = os.path.dirname(os.path.abspath(__file__))
MAIN = '/home/user/name-town/index.html'
TPL = open(os.path.join(D, 'src', 'barn.js'), encoding='utf-8').read().rstrip('\n')

A = ("const bx=-.66,bz=.6;B(.3,.2,.22,'#b8322a',bx,.034,bz);\n"
     "          {const rf=new THREE.CylinderGeometry(.13,.13,.34,3,1);rf.rotateZ(Math.PI/2);rf.rotateX(Math.PI/6);rf.scale(.94,.5,.95);add(rf,'#f2efe6',bx,.3,bz)}"
     "B(.1,.13,.008,'#f2efe6',bx,.034,bz-.114);[-1,1].forEach(e=>rod(bx-.05,.04+(e>0?0:.12),bz-.118,bx+.05,.04+(e>0?.12:0),bz-.118,.004,'#f2efe6'));\n")

# pf: the wall tops' cross-section from eave to eave (x across, y up from the pen floor; its first y is the eave height); hl/hh: hayloft door sill and height
CUP = ("\n            /* a louvred cupola on the ridge, its foot 4 mm under the roof where the roof is lowest beneath it */"
       "const cy=off(pf,.008)[2][1]-.012,ch=.04;wh.push(Bx(.036,ch,.036,0,cy+ch/2,0));rf.push(new THREE.ConeGeometry(.034,.024,4).rotateY(Math.PI/4).translate(0,cy+ch+.011,0));\n"
       "            FA.forEach(([a])=>{dk.push(Bx(.024,.024,.004,0,cy+ch/2,-.0185).rotateY(a));[-1,1].forEach(s=>wh.push(Bx(.018,.003,.003,0,cy+ch/2+s*.006,-.0215).rotateY(a)))});")
CFG = {1: dict(pf="[[-.12,.14],[0,.224],[.12,.14]]", hl=".145", hh=".04", cup=""),
       2: dict(pf="[[-.12,.12],[-.08,.189],[0,.225],[.08,.189],[.12,.12]]", hl=".132", hh=".045", cup=CUP)}


def new(v):
    return TPL % CFG[v] + "\n"


def apply(src, v):
    n = src.count(A)
    if n != 1:
        sys.exit(f"barn anchor found {n}x (need exactly 1)")
    return src.replace(A, new(v))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=sorted(CFG))
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        n = src.count(A)
        print('barn anchor x%d' % n)
        sys.exit(0 if n == 1 else 1)
    if not a.variant or not a.o:
        ap.error('--variant and -o are needed (or --check)')
    if os.path.realpath(a.o) == os.path.realpath(MAIN):
        sys.exit('refusing to write the main file')
    open(a.o, 'w', encoding='utf-8').write(apply(src, a.variant))
    print(f'wrote {a.o} (variant {a.variant})')


if __name__ == '__main__':
    main()
