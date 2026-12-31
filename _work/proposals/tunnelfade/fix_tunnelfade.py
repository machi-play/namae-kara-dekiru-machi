#!/usr/bin/env python3
"""[tunnelfade] a road tunnel turned dark in one step at its mouth (user, 12/31: "can't it get dark little by little?").
How the dark is made: the bore's lining is unlit with baked vertex colours (concrete at the mouth, near black at the back), and the road inside is the
ordinary lit street with one see-through "film" lying on it whose darkness (alpha) is baked per vertex. The film's alpha was (depth)^0.7, a curve that
is steepest right at the mouth (a third of all the darkening in the first 8 cm), so the road stepped down there; the day lining did the opposite and
stayed at full brightness for the first 12 % of the bore, so road and walls did not darken together either.
Now one ramp (a smoothstep: no slope at the mouth, none at the dark end) drives both the film's alpha and the lining's colour, day and night, and the
film has 16 strips instead of 8 so the curve stays smooth. Nothing else changes: same meshes, same materials, same end values (road 92 % dark, lining
'#121115'), the street under the film is untouched (so snow and cobbles still match the street outside at the mouth), no random draw is touched.
--variant 1 (default): the ramp runs the whole bore (to a dead end's wall, or to the middle of a through bore).
--variant 2: in a dead-end road bore the ramp is over .46 from the mouth, the depth at which the cars' own darkening already ends, so road, walls
             and cars are fully dark together and the last .3 before the end wall is plain dark. Through bores and railway portals as variant 1.
usage: fix_tunnelfade.py (--check | -o OUT) --src IN [--variant 1|2]"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--variant', type=int, default=1, choices=[1, 2])
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
END = 'oB' if a.variant == 1 else '(rail||thru?oB:Math.min(D-.08,oB+.3))'
WHY = ("the whole bore" if a.variant == 1 else "a dead-end road bore's first .46, where the cars' own darkening (tDark) ends; else the whole bore")
R = [("const colF=(o,u,y)=>{const t=(oF-o)/(oF-oB),base=tLerp(night?nf:front,back,THREE.MathUtils.smoothstep(t,night?0:.12,1.02)**(night?.9:1.15));",
      "/* [tunnelfade] one ramp for the lining and the road's film, 0 at the headwall's front to 1 in the dark, with no slope at either end, so nothing steps at the mouth: over "
      + WHY + " */const ramp=o=>THREE.MathUtils.smoothstep((D-o)/(D-" + END + "),0,1);\n"
      "      const colF=(o,u,y)=>{const t=(oF-o)/(oF-oB),base=tLerp(night?nf:front,back,ramp(o)**(night?.9:1));"),
     ("emit('film',film(r-.01,oB,D,rail?.066:.0065,o=>Math.min(.92,Math.max(0,(D-o)/(D-oB))**.7*.95),night?[.12,.06,.02]:[.02,.02,.025]));",
      "emit('film',film(r-.01,oB,D,rail?.066:.0065,o=>.92*ramp(o),night?[.12,.06,.02]:[.02,.02,.025],16));")]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
