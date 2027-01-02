#!/usr/bin/env python3
"""[bannerband] the dyed banners' two pale bands sat 5 mm toward the pole from the cloth (cloth x .013-.113, bands .008-.108), on both faces,
so a strip of band hung off one edge and a strip of cloth showed at the other (user, 12/31: "slightly out of place").
The bands are now centred on the cloth (.063; the back face's mirror offset .116 -> .126).
usage: fix_bannerband.py (--check | -o OUT) --src IN"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
R = [("bandG.translate(.058,0,.001);", "bandG.translate(.063,0,.001);/* [bannerband] on the cloth's own centre */"),
     ("bk.rotation.y=Math.PI;bk.position.x=.116;", "bk.rotation.y=Math.PI;bk.position.x=.126;")]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
