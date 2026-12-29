#!/usr/bin/env python3
"""[swashlinger] after a wave pulls back, the band at the water's edge on the sand holds still for a moment (user 439.png),
and a pale line with a faint band beside it stays standing on the sand just above the water (user 471: 「ここの部分ってまだ残ってるくない？」).

Cause (the shallows' swash sheet, fragment shader):
  * the run-up is a straight line in time (ke=1 for a full-size beach) that stops dead at its top at ph=.3, and the
    backwash then starts on smoothstep(.3,.85,ph), whose speed is zero at the start: the water's tip and its white foam
    edge stand still at the top for about 0.6-0.8 s (ph .3-.4) while the foam fades out (ph .25-.4), then slide back;
  * the backwash also ends on the flat tail of that smoothstep, so the last few hundredths of the sheet creep and
    stand near the waterline (ph .75-.85) before the next wave;
  * the wet sand is one fixed strip (alpha .32 from the waterline, fading out by .5 up the sand) that does not follow
    the water at all: it shows as soon as the sheet slides off and is the same width on a beach the swell barely reaches;
  * the line left standing (471): the sheet never drains below `rest`, a fixed noisy line .01-.13 up the sand, so a thin
    strip of turquoise film lies on the bright beach the whole time; and just seaward of the waterline the sheet's opacity
    is multiplied by smoothstep(.15,.85,SD.b), where SD.b (1 over a sea cell with a shelf, 0 on land) is a blurred mask
    that is only about .5 at the waterline and reaches 1 some .15 out. So right at the join the film is half as opaque
    and the dry top of the shelf (the shelf runs from the beach top .3 down through the water level .2, so its first
    ~.13 lies above the sea surface and only the film covers it) shows through as a pale tan line. Turquoise strip on the
    sand + pale line + water = a band that stands still while the waves come and go. The same half-covered shelf top,
    and the shelf just under the surface out to about .25 (deeper than that fix_shelfhide's depth colour takes over),
    is the tan/whitish strip between the beach and the sea (「砂浜と海の接合部も下の茶色が見えないように」). The broad pale
    band further out in the water (472) is the breaker over the shelf: one flat, opaque white band .15 wide (beige in the
    dusk light) that rolls in, which from above reads as a sand bar under the water; it is cut off at the waterline by
    step(0.,D), a hard jagged line while the wave comes up.

  python3 fix_swashlinger.py --variant N [-o OUT] [--src index.html]   write the patched app (OUT must not be under the main app's folder)
  python3 fix_swashlinger.py --check [--src index.html]                 only verify that every anchor is found exactly once

  --variant 0  the app unchanged (現在)
  --variant 1  引き波についていく: the run-up eases into its top and the backwash leaves at once, falling faster as it goes
               (a thrown sheet of water: no stop at the top or at the bottom); the foam edge rides the front all the way
               down, thinning as it goes (taking over from the breaker across the last .04 before the waterline); the sand the water leaves stays dark and wet and dries back slowly (a few
               seconds) to a faint damp tone, only as far up as the water reached
  --variant 2  ぬれた砂だけ残る: as 1, but the foam edge dissolves within about half a second of the top (bubbles left at
               the reach line), so only the darker wet sand follows the water down and dries more slowly
  --variant 3  ぬれた砂なし: as 1, without any wet sand (the simplest)
  Variants 1-3 also fix the join: between waves the water's edge rests just over the waterline (.045-.08 up, so the
  sand's edge under it never shows) and laps a few cm in and out with the wave instead of standing still; the film keeps
  its full opacity right across the waterline (the blurred shelf mask no longer thins it there), and from the edge of the
  water out to .25 over the shelf it is near-opaque water (alpha .88, back to the sheet's own fade by .5), so the sand
  meets water at once, with no tan or pale strip between. The breaker over the shelf becomes a white foam line at its
  front with a thinner, broken tail of foam behind (the flat opaque band read as a sand bar, beige at dusk), and hands
  over to the swash's foam edge across the last .04 before the waterline instead of the two meeting in a hard, jagged line.

Also applies on top of fix_shelfhide.py --variant 1/2 (in either order: shelfhide changes only the sea floor's materials),
fix_swashcol.py --variant 1 and fix_shoreline.py --variant 1 (none of them touches these anchors). fix_calmsea.py is already
in the main app. With swashcol 1 the sea under the sheet is solved for the sheet's old .62, so over the first .5 of the
shelf the two together are a little more opaque than the sea alone (wanted here: that is where the sand must not show).
Every replacement is exact-once; only the swash sheet's fragment shader changes (no geometry, no random draws).
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'
GUARD = '/home/user/name-town'

# the run-up/backwash profile in time
A_RUN = "float run=ph<.3?1.-pow(1.-ph/.3,2.):1.-smoothstep(.3,.85,ph),back=smoothstep(.3,.85,ph);"
# the front position on the sand
A_FR = "ke=clamp(.3*1.4/Rm,1.,3.),fr=(ph<.3?Rm*(1.-pow(1.-ph/.3,ke)):Rm*run)+(n1(P0*2.)-.5)*.035*run,reach=max(rest,fr);"
# the foam edge on the sand (calmsea appends its calm factor right after these words)
A_EDGE = "edge=smoothstep(fc-.157,fc-.13,D)*(1.-smoothstep(fc-.015,fc,D))*(1.-smoothstep(.25,.4,ph))*step(0.,D)"
# the wet sand
A_WET = "float wet=(1.-smoothstep(.0,.5+.06*nz,D))*(1.-sheet)*.32;"

# up-rush .3 of a wave, back-rush .3-.8, then the sea's own film at the waterline until the next wave
V_RUN = ("/* [swashlinger] a thrown sheet of water: the run-up eases into its top, the backwash leaves at once and falls faster as it goes */"
         "float run=ph<.3?1.-pow(1.-ph/.3,2.):max(0.,1.-pow((ph-.3)/.5,2.)),back=smoothstep(.3,.8,ph);")
V_FR = ("ke=clamp(.3*1.4/Rm,1.,3.),"
        "x0=clamp(ph/.3,0.,1.),m0=min(.42/Rm,3.),"  # start slope matched to the breaker's speed, eased to a stop at the top (Hermite)
        "pr=ph<.3?(3.*x0*x0-2.*x0*x0*x0)+m0*(x0*x0*x0-2.*x0*x0+x0):1.-pow((ph-.3)/.5,2.),"
        "fr=Rm*pr+(n1(P0*2.)-.5)*.035*run,reach=max(rest,fr);"
        "/* [swashlinger] how long ago the backwash left this spot (in waves): the sand it uncovers is freshly wet and dries back */"
        "float uL=sqrt(clamp(1.-max(D,0.)/Rm,0.,1.)),phL=.3+.5*uL,dtL=ph>=phL?ph-phL:ph+1.-phL;")
V_EDGE = {1: "edge=smoothstep(fc-.157,fc-.13,D)*(1.-smoothstep(fc-.015,fc,D))*(1.-.75*smoothstep(.22,.75,ph))*(1.-smoothstep(.72,.8,ph))*smoothstep(-.04,0.,D)",
          2: "edge=smoothstep(fc-.157,fc-.13,D)*(1.-smoothstep(fc-.015,fc,D))*(1.-smoothstep(.27,.37,ph))*smoothstep(-.04,0.,D)",
          3: "edge=smoothstep(fc-.157,fc-.13,D)*(1.-smoothstep(fc-.015,fc,D))*(1.-.75*smoothstep(.22,.75,ph))*(1.-smoothstep(.72,.8,ph))*smoothstep(-.04,0.,D)"}
# wet: only up to where this wave reached; fresh when just uncovered, drying to a faint damp tone (tau in waves)
WET = ("/* [swashlinger] wet sand: only where the water reached, darkest just as the water leaves, drying back smoothly to a faint damp tone */"
       "float wet=(1.-smoothstep(Rm-.06,Rm+.03,D))*(1.-sheet)*.32*(%s+(1.-%s)*exp(-dtL/%s))*step(0.,D);")
V_WET = {1: WET % ('.3', '.3', '.3'), 2: WET % ('.35', '.35', '.5'), 3: "float wet=0.;/* [swashlinger] no wet sand */"}

# the drained waterline: a fixed noisy line .01-.13 up the sand
A_REST = "float rest=.01+.09*n1(P0*2.1+3.)+.03*n1(P0*6.3+11.);"
V_REST = ("/* [swashlinger] between waves the water's edge rests just over the waterline (so the sand's edge under it never shows) and laps a few cm in and out with the wave, never standing as a line on the sand */"
          "float rest=.045+.02*n1(P0*2.1+3.)+.01*n1(P0*6.3+11.)+.03*(.5+.5*cos(6.2832*(ph+.1)));")
# the sheet's fade toward the open sea and toward sea with no shelf
A_FADE = "diffuseColor.a=max(diffuseColor.a*(D>0.?1.:smoothstep(-.62,-.25,D)*smoothstep(.15,.85,SD.b)),brk*.9);"
V_FADE = ("/* [swashlinger] the blurred shelf mask is only about .5 at the waterline: it no longer thins the water there (a pale line of the dry shelf top showed through) */"
          "diffuseColor.a=max(diffuseColor.a*(D>0.?1.:smoothstep(-.62,-.25,D)*max(smoothstep(.15,.85,SD.b),1.-smoothstep(-.2,-.06,D))),brk*.9);"
          "/* [swashlinger] at the join the water is deep enough to hide the sand under it: from the water's edge out to .25 over the shelf it is near-opaque water "
          "(the shelf's top above the sea surface and the shelf just under it), back to the sheet's own fade by .5, so the sand meets water at once with no tan strip */"
          "diffuseColor.a=max(diffuseColor.a,.88*(D>0.?(1.-smoothstep(0.,rest,D))*sheet:smoothstep(-.5,-.25,D)));")

# the breaker over the shelf: a flat white band .15 wide, cut off hard at the waterline
A_BRK = "smoothstep(0.,.03,bX)*(1.-smoothstep(${T.cv.has('calm')?'.08,.11':'.17,.22'},bX))*smoothstep(-.45,-.25,D)*(1.-step(0.,D))*(CL?0.:SD.b);"
V_BRK = ("smoothstep(0.,.03,bX)*(1.-smoothstep(${T.cv.has('calm')?'.08,.11':'.17,.22'},bX))*mix(1.,.25+.3*n1(vQ*7.+vec2(uT*.2,-uT*.15)),smoothstep(.03,.09,bX))*smoothstep(-.45,-.25,D)*(1.-smoothstep(-.04,0.,D))*(CL?0.:SD.b);"
         "/* [swashlinger] the breaker is a white foam line at its front with a thinning, broken tail of foam behind it, so the water shows through it "
         "(a flat opaque band .15 wide read as a sand bar under the water, beige at dusk); it hands over to the swash's foam edge across the last .04 before the waterline instead of being cut there in a hard, jagged line */")

VARIANTS = [0, 1, 2, 3]


def edits(variant):
    if variant == 0:
        return []
    return [(A_RUN, V_RUN), (A_FR, V_FR), (A_EDGE, V_EDGE[variant]), (A_WET, V_WET[variant]), (A_REST, V_REST), (A_FADE, V_FADE), (A_BRK, V_BRK)]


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
        for name, anc in (('run', A_RUN), ('fr', A_FR), ('edge', A_EDGE), ('wet', A_WET), ('rest', A_REST), ('fade', A_FADE), ('brk', A_BRK)):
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
