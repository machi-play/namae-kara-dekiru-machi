#!/usr/bin/env python3
"""Clouds move with the wind (audit item 5: 「雲が島のまわりを回り、半分は反対まわり」).
Before: the six clouds (three where the sky is broken: every other one, smaller) ride a ring round the island
(radius .5-.78 N, height a little above the highest ground or the summit, + up to 1.4), all at one angular speed,
and every other one (k odd / even) goes the other way round, so pairs meet and pass each other above the town.
Real clouds are carried by one wind; they all drift the same way.
  v1 偏西風: every cloud drifts straight across the sky from west to east (the westerlies over Japan; west / east
     taken from the sun's path: morning sun at az -40, noon 30, evening 115, so south is az 30, east az -60).
     They cross over the island: three a little to each side of its middle line (off it by what the old ring radius had over
     .5 N: 0-.28 N; the side by the old direction), spaced along their lane as they were spaced round the ring; the lower ones a little faster (x1.15 at the bottom of the
     cloud layer, x.85 at its top), on average as fast as the ring moved them. A cloud that has drifted 1.95 N past
     the island's middle has faded out from 1.45 N on (off the picture in the first view and when zoomed out, and
     far off and small when looked at along the wind) and comes back as far upwind, fading in the same way.
  v2 低気圧のまわり: the ring as now, but all six go round the same way: counter-clockwise seen from above, as the wind
     round a low in the northern hemisphere; the lower ones a little faster (same factor), so they slowly overtake.
  v3 季節の風: as v1, the wind by the season: winter monsoon from the north-west (a third faster), summer monsoon from
     the south-east (a fifth slower), spring and autumn the westerlies from the west.
     (Lanes near the middle keep more clouds in sight: a cloud is seen only in the sky beside the island, and fades while
     in front of it; with lanes beside the island, as wide as the ring, a sampled count over 8 views around the island
     gives about .75 clouds in sight on average, with these lanes about 1.1, for the ring about 1.9: straight drift
     spends part of each crossing far off, out of the picture.)
Unchanged: the clouds' look, count, heights, sizes, materials, the fade in front of the town, everything else.
v1/v3 also say in the clouds' card that they drift with the wind instead of round the island.
usage: fix_cloudwind.py --variant 1|2|3 --src IN -o OUT  |  --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'

RING = "anim.push(t=>{const a=a0+t*.00002*(k%2?1:-1);g.position.x=Math.cos(a)*rad;g.position.z=Math.sin(a)*rad});"
POS = "g.position.set(Math.cos(a0)*rad,yy,Math.sin(a0)*rad);"
FADE = "fade.push(()=>{hid=occ(hid?.5:0);const op=hid?0:1;"
CH = "const ch=CH,brk=T.fx.has('brokencloud');"
NOTE = "/* clouds float above the town; their soft shadows drift over the streets. The one between camera and town fades so it never hides the town */"
CARD = "clouds:{t:'雲',l:['まあるい雲が、島のまわりをのんびりと流れています。'"
LOW = "/* the lower ones a little faster */(1.15-.3*(yy-ch)/1.4)"

DRIFT = ("/* the wind carries them all one way, straight across the sky and over the island: three a little to each side of its middle line, spaced along their lane; "
         "one that has drifted far past the island (1.95 N from its middle) has faded out on the way (from 1.45 N on, off the picture) and comes back as far upwind */"
         "const D=N*1.95,ln=(k%2?1:-1)*(rad-N*.5),s0=a0/(Math.PI*2)%1*2*D,sp=N*1.28e-5*WS*" + LOW + ";let ew=1;g.position.y=yy;")
DRIFT_ANIM = ("const at=t=>{const s=(s0+t*sp)%(2*D)-D;ew=THREE.MathUtils.smoothstep(D-Math.abs(s),0,N*.5);"
              "g.position.x=WD[0]*s-WD[1]*ln;g.position.z=WD[1]*s+WD[0]*ln};at(performance.now());anim.push(at);")
DRIFT_FADE = "fade.push(()=>{hid=occ(hid?.5:0);const op=hid?0:ew;"
NOTE_D = "/* clouds float above the town; their soft shadows drift over the streets. The one between camera and town fades so it never hides the town, and so does one far downwind */"

# compass in the town (from the sun's path): east az -60, south 30; a wind blowing toward az: (cos, sin) in x, z
WIND = {
    1: ("/* the westerlies: the wind blows from the west toward the east (az -60, from the sun's path: south is az 30) */"
        "const WD=[.5,-.866],WS=1;"),
    3: ("/* the wind of the season: winter's monsoon from the north-west toward the south-east (az -15), a third faster; summer's from the south-east "
        "toward the north-west (az 165), a fifth slower; spring and autumn the westerlies from the west toward the east (az -60) (south is az 30, from the sun's path) */"
        "const WA=THREE.MathUtils.degToRad({冬:-15,夏:165}[T.season]??-60),WD=[Math.cos(WA),Math.sin(WA)],WS={冬:1.3,夏:.8}[T.season]??1;"),
}
CARDS = {1: "clouds:{t:'雲',l:['まあるい雲が、西からの風にのって、のんびりと流れていきます。'",
         3: "clouds:{t:'雲',l:['まあるい雲が、季節の風にのって、のんびりと流れていきます。'"}


def patch(h, v):
    def rep(a, b):
        nonlocal h
        c = h.count(a)
        if c != 1:
            raise SystemExit('anchor x%d: %s' % (c, a[:70]))
        h = h.replace(a, b)
    if v == 2:
        rep(RING, "/* all round the same way, counter-clockwise seen from above as the wind round a low */"
            "anim.push(t=>{const a=a0-t*.00002*" + LOW + ";g.position.x=Math.cos(a)*rad;g.position.z=Math.sin(a)*rad});")
        return h
    rep(CH, CH + WIND[v])
    rep(POS, DRIFT)
    rep(RING, DRIFT_ANIM)
    rep(FADE, DRIFT_FADE)
    rep(NOTE, NOTE_D)
    rep(CARD, CARDS[v])
    return h


p = argparse.ArgumentParser()
p.add_argument('--variant', type=int, default=1, choices=[1, 2, 3])
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
src = open(a.src, encoding='utf8').read()
if a.check:
    for v in (1, 2, 3):
        out = patch(src, v)
        assert out != src and RING not in out
        print('variant', v, 'ok', len(out) - len(src))
    print('check ok')
    sys.exit()
if not a.o or os.path.realpath(a.o).startswith('/home/user/name-town/'):
    sys.exit('refusing: give -o, never under /home/user/name-town')
open(a.o, 'w', encoding='utf8').write(patch(src, a.variant))
print('wrote', a.o)
