#!/usr/bin/env python3
"""[edgecorner] river bank revetment (護岸): clean corners where two banks meet.

  python3 fix_edgecorner.py -o OUT [--src index.html] [--variant 1]   write the patched app to OUT
  python3 fix_edgecorner.py --check [--src index.html]                 only verify that the anchor is found exactly once; writes nothing

  --variant 0  the app unchanged (現在)
  --variant 1  出隅・入隅の納まり: at each corner one bank's wall and coping run through and the other's stop against them
               (as on a dressed-stone revetment, where one course's corner stone / 隅石 owns the corner)

Before: each land cell beside the river gets a wall (.04 thick, just outside the cell) and a coping (.07 wide, .02 into
the plot) per river side, each exactly one cell long. At an outer corner (river on two sides) the two walls leave an empty
.04 x .04 notch at the corner and the two copings overlap in the cell's .02 x .02 corner with coincident top and bottom
faces (z-fighting); at an inner corner (land on both sides of the river) the two walls and the two copings overlap.
Every replacement is exact-once. Nothing here draws from the town's random stream.
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

A_RV = ("        /* at the island's edge the wall stops .006 short, so its end never shares a plane with the river's side face there */\n"
        "        const p=a?[0,1]:[1,0],ep=C[c.i+p[0]]?.[c.j+p[1]]?0:.006,em=C[c.i-p[0]]?.[c.j-p[1]]?0:.006,len=1-ep-em,sx=p[0]*(em-ep)/2,sz=p[1]*(em-ep)/2;\n"
        "        box(a?.04:len,ty+.18,a?len:.04,x0+a*.52+sx,-.18,z0+b*.52+sz,'#a8a196');box(a?.07:len,.04,a?len:.07,x0+a*.515+sx,ty-.03,z0+b*.515+sz,'#8e877c')})});\n")

B_RV = ("        /* at the island's edge the wall stops .006 short, so its end never shares a plane with the river's side face there.\n"
        "           Where two banks meet, one bank's wall and coping run through the corner and the other's stop against them, so the two never overlap or\n"
        "           share a face, and no new joint lies on the cell's edge (where the ground's own faces are): at an outer corner (the river on both sides)\n"
        "           the x-side wall runs on .04 and its coping .05 round the corner (no notch) and the z-side coping stops .02 short, at the x-side coping's\n"
        "           inner face; at an inner corner (land on both sides of the river) the z-side coping runs on .02 over the corner of the plot beside it\n"
        "           and the x-side wall and coping stop at the z-side wall's face and the z-side coping's outer face */\n"
        "        const p=a?[0,1]:[1,0],K=e=>{const s=C[c.i+e*p[0]]?.[c.j+e*p[1]],d=C[c.i+a+e*p[0]]?.[c.j+b+e*p[1]];return !s?-1:s.t==='river'&&d&&isW(d)?1:!isW(s)&&d&&!isW(d)?2:0},\n"
        "          kp=K(1),km=K(-1),wE=k=>.5+(k<0?-.006:a?(k===1?.04:k===2?-.04:0):0),cE=k=>.5+(k<0?-.006:a?(k===1?.05:k===2?-.05:0):(k===1?-.02:k===2?.02:0)),\n"
        "          seg=(lo,hi,h,y,w,o,col)=>box(a?w:hi-lo,h,a?hi-lo:w,x0+a*o+p[0]*(lo+hi)/2,y,z0+b*o+p[1]*(lo+hi)/2,col);\n"
        "        seg(-wE(km),wE(kp),ty+.18,-.18,.04,.52,'#a8a196');seg(-cE(km),cE(kp),.04,ty-.03,.07,.515,'#8e877c')})});\n")


def edits(variant):
    return [] if variant == 0 else [(A_RV, B_RV)]


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %r' % (n, a[:100]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=[0, 1], default=1)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', dest='out')
    ap.add_argument('--src', default=MAIN)
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    n = src.count(A_RV)
    if a.check:
        print('revetment %d' % n)
        if n != 1:
            sys.exit(1)
        print('ok: anchor exact-once in', a.src)
        return
    if not a.out:
        ap.error('-o OUT is required (the main app is never written)')
    if os.path.realpath(a.out) == os.path.realpath(MAIN) or os.path.realpath(a.out).startswith(os.path.realpath(os.path.dirname(MAIN)) + os.sep):
        sys.exit('refusing to write into ' + os.path.dirname(MAIN))
    out = apply(src, edits(a.variant))
    open(a.out, 'w', encoding='utf-8').write(out)
    print('variant', a.variant, '->', a.out, len(out))


if __name__ == '__main__':
    main()
