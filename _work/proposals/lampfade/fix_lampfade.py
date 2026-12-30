#!/usr/bin/env python3
"""[lampfade] 「電灯の光がスクロールアップしていくと急に着く」: the street lamps' real lights faded in as the eye came from 9 to 5 from the point it looks at, one or two
steps of the wheel, so they seemed to switch on.
  --variant 1  the fade is spread over 14 to 5
  --variant 2  9 to 5 as before, but the brightness follows over about half a second instead of jumping with the wheel
  --variant 3  both
usage: fix_lampfade.py (--check | -o OUT) --src IN --variant N   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--variant', type=int, required=True, choices=[1, 2, 3])
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
far = '14' if a.variant in (1, 3) else '9'
E = [("all of them fading out as the eye pulls back from 5 to 9 */", "all of them fading out as the eye pulls back from 5 to %s%s ([lampfade]) */" % (far, '' if a.variant == 1 else ', the fade following over about half a second so a turn of the wheel never switches them')),
     ("z=1-THREE.MathUtils.smoothstep(camera.position.distanceTo(controls.target),5,9);",
      "z=1-THREE.MathUtils.smoothstep(camera.position.distanceTo(controls.target),5,%s);" % far if a.variant == 1 else
      "z=(S.z+=(1-THREE.MathUtils.smoothstep(camera.position.distanceTo(controls.target),5,%s)-S.z)*.07,S.z<.004?0:S.z);" % far)]
if a.variant != 1:
    E.append(("W.add(s);W.add(s.target);return s}),P=new THREE.Vector3();", "W.add(s);W.add(s.target);return s}),P=new THREE.Vector3();S.z=0;"))
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:50]))
    t = t.replace(old, new)
if a.check:
    print('ok', a.variant); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
