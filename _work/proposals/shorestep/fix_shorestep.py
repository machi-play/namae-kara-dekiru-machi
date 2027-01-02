#!/usr/bin/env python3
"""[shorestep] along the beach the white foam line and the water's edge jump sideways at one spot, with a sharp straight
seam (user 494, 港町, summer day: 「段差が大きすぎる」).

Cause: everything on the shore is drawn from smooth noise (where the drained water rests, how far each wave runs up,
the wave's timing along the coast, the foam's wobble), and that noise is value noise over a grid: each grid corner
gets a random number from the hash fract(sin(dot(corner, vec2(127.1,311.7)))*43758.5453), and the four corners
around a point are blended. The blend is only continuous if the two sides of a grid line get exactly the same number
for the corner they share. They compute it in two different ways (one side as h(i+vec2(1,0)), the other as h(i') with
i' = i+1), and the weights 127.1 and 311.7 are not whole numbers, so dot() rounds. A GPU that is allowed to rewrite
float maths (Metal, which Safari and Chrome on a Mac use, has fast-math on; mobile GPUs do the same) turns
dot(i+vec2(1,0),k) into dot(i,k)+127.1, which can round one step differently, and *43758.5453 blows that one step up
to a completely different random number. So the noise has cracks along its grid lines: on lines .5 apart (the rest
line, the foam wobble), .48, .33 (the run-up length) and .77 (the wave's timing). The water's edge jumps by up to
.1-.15 (the rest line alone by up to .12) wherever it crosses one, and since many of those lines are the cells' edges
(every whole and half unit) the seam shows at a cell boundary. The software renderer used for the test shots does not
rewrite float maths, so there it never showed; computing the shared corner as dot(i,k)+dot(o,k), as such a GPU does,
reproduces the user's seams. Modelled that way along every waterline of 145 seaside towns (the edge sampled every
.005, 16 moments per wave), the water's edge jumps by more than .03 at 5846 places (up to .33, in every town); with
this fix at none (no jump over .012 anywhere).

Fix: the three hash functions of the shore's water shaders (the shared swell timing wph, the sea's surface and the swash
sheet on the beach; the sea's vertex shader has a fourth, hs0, that nothing calls) use whole-number weights vec2(127.,311.): dot(corner,k) of a whole-number
corner is then an exact whole number however the GPU arranges the sum, so both sides of every grid line get the same
number and the noise is seamless. The CPU copy of the swell timing (WPH, which times the sea's swell lines and the
cliff-foot swash) uses the same weights, so it stays the same formula as the shader. The noise keeps its look (another
random pattern of the same kind); the waves, the foam animation, snow, night and the beach shelves are unchanged.

  python3 fix_shorestep.py -o OUT [--src index.html]   write the patched app (OUT must not be under /home/user/name-town)
  python3 fix_shorestep.py --check [--src index.html]   only verify that every anchor is found exactly once

Stacks on the main app, and after fix_swashcol.py 1, fix_shelfhide.py 1 and fix_swashlinger.py 1/2/3 (in any order:
none of them touches these anchors), and with fix_wavepace.py. Every replacement is exact-once; no geometry, no random
draws from the town's stream.
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'
GUARD = '/home/user/name-town'
OLD = "{return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}"
NEW = "{return fract(sin(dot(p,vec2(127.,311.)))*43758.5453);}"
NOTE = ("/* [shorestep] whole-number weights: dot() of a grid corner is then exact however the GPU arranges the sum, so the two sides of a "
        "grid line always get the same random number and the noise has no seams (with 127.1/311.7 a GPU allowed to rewrite float maths "
        "rounded the shared corner differently on each side, and the water's edge jumped along the grid lines) */")

# (name, anchor, replacement): the shared swell timing (WGL), the sea's surface, the swash sheet, and the CPU copy of the swell timing
EDITS = [
    ('wph', "const WGL=`uniform sampler2D uSDF;uniform float uHN;\nfloat hW(vec2 p)" + OLD,
     "const WGL=`uniform sampler2D uSDF;uniform float uHN;\n" + NOTE + "\nfloat hW(vec2 p)" + NEW),
    ('seaF', "float hs(vec2 p)" + OLD, "float hs(vec2 p)" + NEW),
    ('swash', "float h1(vec2 p)" + OLD, "float h1(vec2 p)" + NEW),
    ('WPH', "const WPH=(()=>{const h=(x,z)=>{const v=Math.sin(x*127.1+z*311.7)*43758.5453;",
     "const WPH=(()=>{const h=(x,z)=>{const v=Math.sin(x*127+z*311)*43758.5453;/* [shorestep] the same whole-number weights as the shaders' hW */"),
]


def apply(src):
    for name, a, b in EDITS:
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor %s found %d times (need exactly 1)' % (name, n))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', dest='out')
    ap.add_argument('--src', default=MAIN)
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        ok = True
        for name, anc, _ in EDITS:
            n = src.count(anc)
            print('%-6s %d' % (name, n))
            ok &= n == 1
        sys.exit(0 if ok else 1)
    if not a.out:
        ap.error('-o OUT or --check')
    if os.path.realpath(a.out).startswith(os.path.realpath(GUARD) + os.sep):
        sys.exit('refusing to write under %s: give -o elsewhere' % GUARD)
    open(a.out, 'w', encoding='utf-8').write(apply(src))
    print('->', a.out)


if __name__ == '__main__':
    main()
