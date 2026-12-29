#!/usr/bin/env python3
"""[swashcol] the water changes colour where a wave runs from the sea up onto the sand (later_list 314).

Cause: over the sandy shelf near the beach two layers of water lie one over the other: the sea surface (alpha .62, the
shallow colour) and, flat on it, the shallows' sheet of the swash (alpha .62, the same colour), which fades out only from
.25 to .62 out to sea. Landward of where the shelf comes out of the water there is only the sheet. So the same water is
1-(.38*.38) = .86 opaque before it reaches the sand and .62 after: it turns paler and more see-through as it comes up.
On the sand the run-up is then one even .62 sheet right up to its tip, so the tip reads as a coloured tongue, not a thin film.

  python3 fix_swashcol.py --variant N [-o OUT] [--src index.html]   write the patched app (OUT must not be the main app)
  python3 fix_swashcol.py --check [--src index.html]                 only verify that every anchor is found exactly once

  --variant 0  the app unchanged (現在)
  --variant 1  一枚の水: where the shallows' sheet lies on the sea surface, the sea gives way under it (its alpha is solved
               so the two together are exactly as opaque as the sea alone), so the water has one colour and one opacity
               from the sea up across the waterline; on the sand the run-up thins toward its tip (clear thin water over
               darker wet sand) and keeps its white foam edge, as a real swash film does

Every replacement is exact-once; only two fragment shaders change (no geometry, no random draws).
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

# the sea surface's colour and opacity (fragment)
A_SEA = "diffuseColor.rgb=mix(wc,vec3(1.),foam);diffuseColor.a=mix(.62,.94,dep)+foam*.3;"
V1_SEA = ("diffuseColor.rgb=mix(wc,vec3(1.),foam);diffuseColor.a=mix(.62,.94,dep);"
          "/* [swashcol] where the shallows' sheet lies on the sea (the same fade as the sheet's own: within .25-.62 of the waterline, over a shelf) the sea gives way under it: "
          "its alpha is solved so that sheet and sea together are as opaque as the sea alone, so the water is one layer from the open sea up onto the sand */"
          "{float sw=.62*smoothstep(-.62,-.25,-SD.r)*smoothstep(.15,.85,SD.b);diffuseColor.a=max(0.,1.-(1.-diffuseColor.a)/(1.-sw));}"
          "diffuseColor.a+=foam*.3;")
# the swash sheet's colour and opacity (fragment)
A_SW = "diffuseColor.rgb=mix(D<0.?uw2:uWet,wc,sheet);diffuseColor.a=max(max(max(sheet*(.62+.3*edge)*(1.-back*.12),wet),under*.62),brk*.9);"
V1_SW = ("/* [swashcol] on the sand the run-up is a film that thins toward its tip: full water at the waterline (the same colour and opacity as the water just "
         "seaward of it), toward the front clear thin water over the darker wet sand, with the white foam edge kept */"
         "float th=D>0.?1.-smoothstep(0.,max(lim,.06),D):1.;"
         "diffuseColor.rgb=mix(D<0.?uw2:uWet,mix(mix(uWet,uw2,.35+.65*th),vec3(1.),.8*edge),sheet);"
         "diffuseColor.a=max(max(max(sheet*(mix(.32,.62,th)+.3*edge)*(1.-back*.12),wet),under*.62),brk*.9);")
# the sheet's water-and-foam colour, which V1 builds in place (so it is not left unused)
A_WC = "vec3 uw2=mix(uW,vec3(1.),.8*brk),wc=mix(uw2,vec3(1.),.8*edge);"
V1_WC = "vec3 uw2=mix(uW,vec3(1.),.8*brk);"

VARIANTS = [0, 1]


def edits(variant):
    return [(A_SEA, V1_SEA), (A_SW, V1_SW), (A_WC, V1_WC)] if variant == 1 else []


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
        for name, anc in (('sea', A_SEA), ('swash', A_SW), ('wc', A_WC)):
            n = src.count(anc)
            print('%-6s %d' % (name, n))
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
