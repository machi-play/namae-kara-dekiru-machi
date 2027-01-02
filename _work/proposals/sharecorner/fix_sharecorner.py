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
from the vertical), distance (the starting view's, ×1.15 for the summit) and the 2D fit (the island's own outline cut out and fitted
between the words and the card, in the picture's own units, never device pixels) are untouched.

The summit inside the view: the lens lifts the eye by the stage's own mtDY, which is 2.1 on a wide stage but 0 on a tall one (a phone,
390×844). There the summit of a 13-cell island stood 1 % under the view's top and that of a 10-cell island (小さな村) was cut off by it.
For a mountain town the eye and the point it looks at are now raised further, in steps of .1, until the summit is at most 88 % up the
view (the rule the stage itself uses); on a wide stage nothing is raised (80..84 % already), so those pictures are as before.

A town without a mountain does not reach the new code (same pictures); the live view is not touched. No random draw.

Usage: fix_sharecorner.py --src IN (--check | -o OUT)"""
import argparse, os, sys
E = [("tg=new V(0,-N*.22+mtDY,0),az=/* [sharemt] a mountain town: the starting side, the mountain at the back */world.userData.peak?0:Math.atan2(was.p.x-controls.target.x,was.p.z-controls.target.z)-Math.PI/4,L={birds:0,glow:bloom.enabled};",
      "tg=new V(0,-N*.22+mtDY,0),pk=world.userData.peak,az=/* [sharemt] a mountain town: the mountain at the back; [sharecorner] the eye's own bearing then, over the corner across the island from the summit */pk?Math.atan2(-pk[0],-pk[2]):Math.atan2(was.p.x-controls.target.x,was.p.z-controls.target.z)-Math.PI/4,L={birds:0,glow:bloom.enabled};"),
     ("camera.position.sub(tg).applyAxisAngle(new V(0,1,0),az).add(tg);camera.lookAt(tg);",
      "camera.position.sub(tg).applyAxisAngle(new V(0,1,0),/* [sharecorner] a mountain town: from wherever the starting pose stands (a corner, or edge on) round to that bearing */pk?az-Math.atan2(camera.position.x,camera.position.z):az).add(tg);camera.lookAt(tg);"
      "if(pk){/* [sharecorner] the summit stays inside the picture's view on every stage: mtDY is the stage's own lift, none on a tall stage (a phone), and there a small island's summit was cut off at the view's top. The eye and the point it looks at are raised until the summit is at most 88% up the view (the stage's own rule) */camera.updateMatrixWorld();world.updateMatrixWorld(true);"
      "const S=world.localToWorld(new V(...pk)),u=new V().setFromMatrixColumn(camera.matrixWorld,1),f=tg.clone().sub(camera.position).normalize(),up=()=>{const v=S.clone().sub(camera.position);return v.dot(u)/(v.dot(f)*t)};"
      "for(let i=0;i<80&&up()>.88;i++){tg.y+=.1;camera.position.y+=.1}}"),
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
