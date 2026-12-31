#!/usr/bin/env python3
"""[lightbeam] the lighthouse's two turning night beams were faint (pale, opacity .32) and read as a haze (user, 12/31, with a picture of a bold
yellow beam: "two streaks going round, at night only"). The two beams stay as they are built (two opposite level fans turning with the lens,
shown over the sea only), but now read as streaks of light: a warm yellow, stronger, and each with a narrower bright core inside it
(the same fan at .45 of its spread, sharing the beam's material so it fades and hides with it).
  --variant 1  strong (opacity .55)      --variant 2  bold, as the picture (.8)
usage: fix_lightbeam.py (--check | -o OUT) --src IN [--variant 1|2]"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--variant', default='1', choices=['1', '2'])
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
op = {'1': '.55', '2': '.8'}[a.variant]
R = [("new THREE.MeshBasicMaterial({color:'#fff3b0',alphaMap:am,transparent:true,opacity:.3,blending:THREE.AdditiveBlending,", "new THREE.MeshBasicMaterial({color:'#ffd95e'/* [lightbeam] a warm yellow streak */,alphaMap:am,transparent:true,opacity:.3,blending:THREE.AdditiveBlending,"),
     ("m.geometry.rotateZ(.012);m.rotation.y=a0;pv.add(m);return m});", "m.geometry.rotateZ(.012);m.rotation.y=a0;/* [lightbeam] a narrower bright core inside the fan, of the beam's own material */m.add(new THREE.Mesh(m.geometry.clone().scale(1,.45,.45),m.material));pv.add(m);return m});"),
     ("m.material.opacity=.32*THREE.MathUtils.smoothstep(v,.3,1)*THREE.MathUtils.smoothstep(c,-.2,.3);", "m.material.opacity=%s*THREE.MathUtils.smoothstep(v,.3,1)*THREE.MathUtils.smoothstep(c,-.2,.3);" % op)]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
