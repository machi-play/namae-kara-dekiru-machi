#!/usr/bin/env python3
"""[wavepace] the waves come in a little faster (the user: 「波が来るペースをもう少し早くしてみて」).

How the pace is set: one wave clock, `uT*${T.cv.has('calm')?'.075':'.13'}` (waves per second), is written out three times:
  * the sea's vertex shader: the swell line that lifts the sea surface near the shore (sin of 2pi*(off+uT*.13));
  * the sea's fragment shader: the white breaker line that rolls in toward the beach (phW);
  * the shallows' swash sheet: the run-up on the sand, its foam edge, the wet sand, the breaker over the shelf and the
    lapping at the waterline (ph); with fix_swashlinger.py also its drying sand, which is timed in waves.
So a wave reaches the beach every 1/.13 = 7.7 s (凪 / calm towns: 1/.075 = 13.3 s). Nothing in JavaScript runs on this
clock (boats, birds, the whale and the foam shimmer each keep their own time), so changing the three together keeps the
breaker, the swell, the run-up, the foam edge and the wet sand in step: the breaker still turns into the swash's foam edge
at the waterline at the same moment, only sooner.

This script puts the rate in one constant WSPD (set once per town, next to the swell direction) and has the three shaders
read it, so the three can never drift apart.

  python3 fix_wavepace.py --variant N [-o OUT] [--src index.html]   write the patched app (OUT must not be under /home/user/name-town)
  python3 fix_wavepace.py --check [--src index.html]                 only verify that every anchor is found exactly once

  --variant 0  the app unchanged (現在): a wave every 7.7 s (calm: 13.3 s)
  --variant 1  案A 少し早く: 0.8 x the period, a wave every 6.2 s (calm: 10.7 s)
  --variant 2  案B 早く: 0.65 x the period, a wave every 5.0 s (calm: 8.7 s)
Real gentle beach waves come every 6-10 s; on the app's small island, where a run-up is a few tens of cm, a slightly
shorter period than a real beach reads as natural (the run-up and backwash shapes are unchanged, just quicker).

Independent of fix_shelfhide.py, fix_swashlinger.py and fix_shorestep.py (no shared anchors): apply in any order.
Every replacement is exact-once; nothing draws from the town's random stream.
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'
GUARD = '/home/user/name-town'
CLK = "uT*${T.cv.has('calm')?'.075':'.13'}"

# where the constant is defined: right before the swell direction (same scope as the three shaders' template strings)
A_DEF = "    /* the swell comes in from the open sea in one direction"
# the three places that read the wave clock
A_SEAV = "/* swell lines that travel toward the nearest land whatever way the coast faces; a crest reaches the shore every 1/.13 s, when the swash starts its run */\nvO=off;vL=offL;vDL=dL;float sp=6.2832*(off+" + CLK + ")"
A_SEAF = "phW=fract(wph(vP)+" + CLK + "-.25)"
A_SW = "ph=fract((CL?vO:wph(P0))+" + CLK + "-.25)"

RATES = {1: ('.094', '.1625'), 2: ('.115', '.2')}  # (calm, normal) waves per second


def edits(variant):
    if variant == 0:
        return []
    calm, norm = RATES[variant]
    return [(A_DEF, "    /* [wavepace] the wave clock (waves per second) shared by the sea's swell, its breaker and the swash on the sand: a wave every %.1f s (凪: %.1f s) */\n"
                    "    const WSPD=T.cv.has('calm')?'%s':'%s';\n%s" % (1 / float(norm), 1 / float(calm), calm, norm, A_DEF)),
            (A_SEAV, A_SEAV.replace("every 1/.13 s", "every 1/WSPD s").replace(CLK, "uT*${WSPD}")),
            (A_SEAF, A_SEAF.replace(CLK, "uT*${WSPD}")),
            (A_SW, A_SW.replace(CLK, "uT*${WSPD}"))]


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %r' % (n, a[:100]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=[0, 1, 2])
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', dest='out')
    ap.add_argument('--src', default=MAIN)
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        ok = True
        for name, anc in (('def', A_DEF), ('seaV', A_SEAV), ('seaF', A_SEAF), ('swash', A_SW)):
            n = src.count(anc)
            print('%-6s %d' % (name, n))
            ok &= n == 1
        sys.exit(0 if ok else 1)
    if a.variant is None:
        ap.error('--variant or --check')
    out = a.out or a.src
    if os.path.realpath(out).startswith(os.path.realpath(GUARD) + os.sep):
        sys.exit('refusing to write under %s: give -o elsewhere' % GUARD)
    open(out, 'w', encoding='utf-8').write(apply(src, edits(a.variant)))
    print('variant', a.variant, '->', out)


if __name__ == '__main__':
    main()
