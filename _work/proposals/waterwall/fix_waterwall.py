#!/usr/bin/env python3
"""[waterwall] the water's side face at the island's edge (sea and river) shows as a translucent teal sheet seen from inside the town.

  python3 fix_waterwall.py -o OUT [--src index.html] [--variant 1]   write the patched app to OUT
  python3 fix_waterwall.py --check [--src index.html]                 only verify that every anchor is found exactly once; writes nothing

  --variant 0  the app unchanged (現在)
  --variant 1  外向きの水の側面: each side face faces out of the island and is drawn one-sided (only from outside, as the glass of a
               diorama / aquarium section), always before the water's top

Cause: where a sea or river cell has no neighbour (the island's edge) a vertical plane closes the water's section. All these planes faced
+x or +z and were drawn DoubleSide, transparent, depthWrite off, with no render order: so from inside the town the far one is seen through
the water's top as a tall teal sheet, and because two transparent meshes are sorted by distance it pops over / under the top as the camera moves.
Every replacement is exact-once. Nothing here draws from the town's random stream.
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

A_GEO = "if(!n){const g=new THREE.PlaneGeometry(1,WY+.18);TR(g,x0+a*.5,-.18+(WY+.18)/2,z0+b*.5,a?Math.PI/2:0);W.side.push(g);return}"
B_GEO = ("if(!n){/* the section's face looks out of the island (it is drawn from outside only) */"
         "const g=new THREE.PlaneGeometry(1,WY+.18);TR(g,x0+a*.5,-.18+(WY+.18)/2,z0+b*.5,a?a*Math.PI/2:b>0?0:Math.PI);W.side.push(g);return}")
A_MAT = "if(w.side.length){const sm=new THREE.MeshStandardMaterial({color:col[0],transparent:true,opacity:op,roughness:.3,depthWrite:false,side:THREE.DoubleSide});world.add(new THREE.Mesh(BGU.mergeGeometries(w.side.map(clean)),sm))}"
B_MAT = ("if(w.side.length){/* one-sided, so from inside the town the far face never shows through the water as a sheet; drawn before the top, so the two never swap as the camera moves */"
         "const sm=new THREE.MeshStandardMaterial({color:col[0],transparent:true,opacity:op,roughness:.3,depthWrite:false}),sd=new THREE.Mesh(BGU.mergeGeometries(w.side.map(clean)),sm);sd.renderOrder=-1;world.add(sd)}")
ANCHORS = (('side face', A_GEO, B_GEO), ('side material', A_MAT, B_MAT))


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
    if a.check:
        bad = 0
        for name, anc, _ in ANCHORS:
            n = src.count(anc); print('%-14s %d' % (name, n)); bad |= n != 1
        if bad:
            sys.exit(1)
        print('ok: all anchors exact-once in', a.src)
        return
    if not a.out:
        ap.error('-o OUT is required (the main app is never written)')
    ro = os.path.realpath(a.out)
    if ro == os.path.realpath(MAIN) or ro.startswith(os.path.realpath(os.path.dirname(MAIN)) + os.sep):
        sys.exit('refusing to write into ' + os.path.dirname(MAIN))
    out = src if a.variant == 0 else apply(src, [(x, y) for _, x, y in ANCHORS])
    open(a.out, 'w', encoding='utf-8').write(out)
    print('variant', a.variant, '->', a.out, len(out))


if __name__ == '__main__':
    main()
