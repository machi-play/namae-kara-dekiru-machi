#!/usr/bin/env python3
"""[lookoutstep] the lookout deck's two steps looked cut off from the deck (user, 12/31: "join this").
The top step (top .10) stands against the deck's front edge, but the deck is a 3 cm slab whose underside is at .11, open below:
from above one saw past the step, under the deck, so the steps read as a separate block.
Now a riser board of the same wood (30 cm wide like the steps, 1.6 cm thick) closes the deck's front behind the steps, from the paving
up to the deck's underside; it stops 2 mm short of the deck's middle post.
usage: fix_lookoutstep.py (--check | -o OUT) --src IN"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
OLD = "[[.06,dz0-.0825],[.1,dz0-.0275]].forEach(([h,z])=>B(.3,h-.02,.055,wood,cx,.02,z))});"
NEW = "[[.06,dz0-.0825],[.1,dz0-.0275]].forEach(([h,z])=>B(.3,h-.02,.055,wood,cx,.02,z));/* [lookoutstep] a riser board behind the top step, up to the deck's underside: the steps join the deck (no seeing under it past them) */B(.3,dy-.05,.016,wood,cx,.02,dz0+.008)});"
if t.count(OLD) != 1:
    sys.exit('anchor x%d' % t.count(OLD))
t = t.replace(OLD, NEW)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
