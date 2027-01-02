#!/usr/bin/env python3
"""[swingmax] ブランコ: a pushed swing may go higher (the user: 「振れはもう少し大きくまで行ってもいい」), and optionally a push counts by where the seat is.
  --cap R     the highest swing in radians (was .9; default 1.2)
  --timing    a push is a shove away from the eye (as if one pushed from where one looks on) of the same strength wherever the seat is: given as the seat goes away it adds to the
              swing (most as the seat passes the bottom, little near the top); given as the seat comes back it takes from the swing
              (before: every push added .3 rad whatever the seat's place and way)
usage: fix_swingmax.py (--check | -o OUT) --src IN [--cap R] [--timing]   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--cap', type=float, default=1.2); ap.add_argument('--timing', action='store_true')
a = ap.parse_args()
cap = ('%g' % a.cap).lstrip('0')
EDITS = [
 ("each push adds .3 rad to its swing, up to .9 rad, the way it is going;",
  ("each push is a shove away from the eye: as the seat goes away it adds to the swing (.3 rad at the bottom, less toward the top, up to %s rad), as the seat comes back it takes from it;" if a.timing else "each push adds .3 rad to its swing, up to %s rad, the way it is going;") % cap + " [swingmax]"),
 ("e=>e.s.kick(Math.min(.9,Math.hypot(e.s.x,e.s.v/w)+.3))",
  ("e=>{/* the shove goes away from the eye, as if pushed from where one looks on */const s=e.s,c=o.parent.worldToLocal(rxV().copy(camera.position)).sub(o.position),d=c.x*Math.sin(o.rotation.y)+c.z*Math.cos(o.rotation.y)<0?-1:1,v=s.v/w+d*.3,m=Math.sqrt(Math.max(0,%s-s.x*s.x));s.v=w*Math.max(-m,Math.min(m,v))}" % ('%g' % (a.cap * a.cap)) if a.timing else "e=>e.s.kick(Math.min(%s,Math.hypot(e.s.x,e.s.v/w)+.3))" % cap)),
]
t = open(a.src, encoding='utf-8').read()
for old, new in EDITS:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
for old, new in EDITS:
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
