#!/usr/bin/env python3
"""[instcull] fix for instanced models that vanish when the camera comes close (trees, parked cars, anything drawn with inst()/flushI).

  python3 fix_instcull.py --check [--src index.html]          only verify that every anchor occurs exactly once; writes nothing
  python3 fix_instcull.py --src index.html -o out.html        write the patched app (never into /home/user/name-town/)

The cause (three r160): an InstancedMesh keeps its own boundingSphere, computed once, lazily, the first time the renderer needs it. The renderer
needs it not only to cull but also to sort (sortObjects), so it is computed even while frustumCulled is false. The reveal (lift/move/land) turns
culling off on every instanced mesh it moves and parks each instance on a zero matrix until its turn. When no frame was drawn between the build and
the reveal (the opening still moving, a quick tap, a slow device), the first draw happens during the reveal and the sphere is built from those zero
matrices: a point at the world origin. land() puts the matrices and frustumCulled back but kept that sphere, so from then on the whole mesh (every
copy of that model part) is culled as soon as the origin leaves the view, i.e. when zoomed in away from the middle. Parts the reveal never moved
(a car's low bumper band and hub discs, the ground patches under trees) keep a correct sphere and stay.

The fix: land() drops the reveal-time bounds of every instanced mesh it puts back, so they are computed again from the real matrices at the next draw.
"""
import argparse, hashlib, os, sys

A_LAND = "M.isave.forEach(([im,arr,fc])=>{im.instanceMatrix.array.set(arr);im.instanceMatrix.needsUpdate=true;im.frustumCulled=fc});"
B_LAND = ("M.isave.forEach(([im,arr,fc])=>{im.instanceMatrix.array.set(arr);im.instanceMatrix.needsUpdate=true;im.frustumCulled=fc;"
          "/* [instcull] bounds the renderer may have taken from the reveal's zero matrices are dropped: they are made again from the real ones at the next draw */"
          "im.boundingSphere=im.boundingBox=null});")


def edits():
    return [(A_LAND, B_LAND)]


def apply(t):
    for a, b in edits():
        n = t.count(a)
        if n != 1:
            raise SystemExit('anchor occurs %d times: %s' % (n, a[:100]))
        t = t.replace(a, b)
    return t


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    ap.add_argument('-o', dest='out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    print('source', a.src, hashlib.md5(src.encode('utf-8')).hexdigest())
    if a.check:
        bad = [x for x, _ in edits() if src.count(x) != 1]
        for x in bad:
            print('anchor occurs %d times: %s' % (src.count(x), x[:90]))
        print('check', 'ok' if not bad else 'FAILED')
        sys.exit(1 if bad else 0)
    if not a.out:
        raise SystemExit('-o out.html is required')
    if os.path.realpath(a.out).startswith('/home/user/name-town/'):
        raise SystemExit('refusing to write into the main app folder')
    out = apply(src)
    open(a.out, 'w', encoding='utf-8').write(out)
    print('written', a.out, hashlib.md5(out.encode('utf-8')).hexdigest())
