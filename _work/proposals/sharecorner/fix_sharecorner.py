#!/usr/bin/env python3
"""[sharecorner] The share picture of a town with a mountain (山あい: world.userData.peak) is taken from the corner of the island
diagonally opposite the summit, so the island is a diamond with its near corner towards the viewer and the mountain at the far corner
(user, on a picture seen almost face-on with the mountain at the back left: 「こうじゃなくて、この端から見るようにしたい」).

What was there: [sharemt] turned a mountain town's picture by 0 from "the starting pose" (resetPose). That pose is not one side: it is
45° (over the +x,+z corner) for a town, but 0° (edge on, over the +z edge; [introspin]) while R3.still is set, and the summit is always
at the -x,-z corner (cell 1.35,1.35 of the N×N island: x = z = 1.35 - N/2). So the rule only gave the corner view as long as the
starting pose happened to be the 45° one; from the 0° pose the picture is face-on, the mountain at the back left.

Now the eye's bearing for a mountain town is worked out from the summit itself: atan2(-peak.x, -peak.z) round the island's middle
(= 45°, the corner across from the summit), and the eye is turned from wherever the starting pose put it to that bearing. Height (56°
from the vertical), distance (the starting view's, ×1.15 for the summit), the look-at point and the 2D fit (the island's own outline cut
out and fitted between the words and the card, in the picture's own units) are untouched, so in the usual state the picture is the same
as before; a town without a mountain does not reach the new code (same pictures), and the live view is not touched. No random draw.

Usage: fix_sharecorner.py --src IN (--check | -o OUT)"""
import argparse, os, sys
E = [("tg=new V(0,-N*.22+mtDY,0),az=/* [sharemt] a mountain town: the starting side, the mountain at the back */world.userData.peak?0:Math.atan2(was.p.x-controls.target.x,was.p.z-controls.target.z)-Math.PI/4,L={birds:0,glow:bloom.enabled};",
      "tg=new V(0,-N*.22+mtDY,0),pk=world.userData.peak,az=/* [sharemt] a mountain town: the mountain at the back; [sharecorner] the eye's own bearing then, over the corner across the island from the summit */pk?Math.atan2(-pk[0],-pk[2]):Math.atan2(was.p.x-controls.target.x,was.p.z-controls.target.z)-Math.PI/4,L={birds:0,glow:bloom.enabled};"),
     ("camera.position.sub(tg).applyAxisAngle(new V(0,1,0),az).add(tg);camera.lookAt(tg);",
      "camera.position.sub(tg).applyAxisAngle(new V(0,1,0),/* [sharecorner] a mountain town: from wherever the starting pose stands (a corner, or edge on) round to that bearing */pk?az-Math.atan2(camera.position.x,camera.position.z):az).add(tg);camera.lookAt(tg);"),
     ("turned to the side the view faces now ([sharemt] a mountain town: always the starting side).",
      "turned to the side the view faces now ([sharemt] a mountain town: always the mountain at the back; [sharecorner] seen from the corner across the island from the summit, whichever side the starting pose is on).")]
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True); p.add_argument('--check', action='store_true'); p.add_argument('-o')
    a = p.parse_args()
    if not a.check and not a.o: sys.exit('--check or -o OUT')
    t = open(a.src, encoding='utf-8').read()
    for o, n in E:
        if t.count(o) != 1: sys.exit('anchor x%d: %s' % (t.count(o), o[:60]))
        t = t.replace(o, n)
    if a.check: print('ok'); return
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refuse')
    open(a.o, 'w', encoding='utf-8').write(t); print('ok')
main()
