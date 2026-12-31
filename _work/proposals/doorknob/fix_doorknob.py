#!/usr/bin/env python3
"""[doorknob] a front door's knob: off the lower panel, onto the stile.

Before (a house's front door): the knob (a 16 mm cube, .052 to .068 from the door's middle, .133 to .149 up) stood on the right lower panel's edge
(the panel reaches .0645) and ran 9 mm down into the ledge over that panel (.13 to .142; the ledge's face .029 out, the knob from .02 to .04 out).
Now it is an 11 mm knob on the stile (the plain upright between the panels and the door's edge, .0645 to .0825), .068 to .079 from the middle, on the
lock rail between the ledge's top (.142) and the light's frame (.162): .1465 to .1575 up, 1.0 m on a 2.1 m door. It touches the leaf only.
The shared panelled door (doorW: the clock tower's) had the same layout (the knob over the panel's edge, .8 mm above the ledge at this door's height and
in it at the default height): its knob goes to the same place by the door's own measures (the stile's middle w*.45, the lock rail's middle .02 + h*.4).
Checked and left: the school gate house's door (its knob 5 mm above the panels) and the cafe's door (a round knob on the stile).

usage: fix_doorknob.py --src IN --check | -o OUT"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('--check', action='store_true'); ap.add_argument('-o')
a = ap.parse_args()
E = [
 ("B(.016,.016,.02,u+.06,.03,y0+.133,'#d8b45a',{metalness:.6,roughness:.3});",
  "B(.011,.011,.02,u+.0735,.03,y0+.1465,'#d8b45a',{metalness:.6,roughness:.3});/* [doorknob] on the stile (.0645 to .0825 out from the middle), on the lock rail between the lower panel's ledge (top .142) and the light's frame (.162) */"),
 ("Bx(.016,.016,.02,w*.36,.03,y+h*.42,'#d8b45a',{metalness:.6,roughness:.3});",
  "Bx(.011,.011,.02,w*.45,.03,y+.0145+h*.4,'#d8b45a',{metalness:.6,roughness:.3});/* [doorknob] on the stile (w*.4 to w*.5), in the middle of the lock rail between the lower panel's ledge (top .04+h*.3) and the light (h*.5) */"),
]
t = open(a.src, encoding='utf-8').read()
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:70]))
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
