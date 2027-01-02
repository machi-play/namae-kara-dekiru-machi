#!/usr/bin/env python3
"""[doorbar] 「この線がいやだ」: the automatic glass doors (city hall, hospital, school) had a transom bar across both leaves at .8 of their height (.75 at the school). It is taken out
(the bar and its setting); the frame, the meeting stile and the handles stay.
usage: fix_doorbar.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
E = [("function autoDoor(B,w,h,px,py,pz,tr=.8/* the transom bar's height as a share of the door's, 0 for none */){", "function autoDoor(B,w,h,px,py,pz){"),
     ("add(new THREE.BoxGeometry(w,h,d),c2,px,py+h/2,pz,o2,sh)},.22,.2,0,.02,tz+.04,.75);", "add(new THREE.BoxGeometry(w,h,d),c2,px,py+h/2,pz,o2,sh)},.22,.2,0,.02,tz+.04);"),
     ("B(.008,h,.016,fr,px,py,pz+.012,{},false);if(tr)B(w,.01,.016,fr,px,py+h*tr,pz+.012,{},false);", "B(.008,h,.016,fr,px,py,pz+.012,{},false);")]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
