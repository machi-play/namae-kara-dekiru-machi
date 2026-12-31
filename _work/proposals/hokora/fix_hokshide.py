#!/usr/bin/env python3
"""[hokshide] the wayside shrine (祠): of the two white things under its porch, only the upper one (the paper slip on the 頭貫) was unwanted;
the lower one - the two 紙垂 on their thin rope under the porch beam - comes back (user, 12/31: "there are two white things; the upper one
is not needed, the lower one I want"). Applies after hokora/fix_hokwhite.py, which had taken both away.
usage: fix_hokshide.py (--check | -o OUT) --src IN"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
R = [("[-.04,0,.04].forEach(s=>shide(s,.184,.2));\n    return true}", "[-.04,0,.04].forEach(s=>shide(s,.184,.2));\n    rod([-.033,yr,-.125],[.033,yr,-.125],.0012,SH,6);[-.017,.017].forEach(s=>shide(s,yr,-.125));\n    return true}"),
     (",RW=.062,XS=", ",RW=.062,yr=.142,XS="),
     ("/* 紙垂 under the torii's 貫, hung on a thin straight rope (no しめ縄): three ([hokwhite] none at the shrine's porch) */", "/* 紙垂 under the torii's 貫 and under the porch beam, each row hung on a thin straight rope (no しめ縄): three under the torii, two at the shrine ([hokwhite] the paper slip above them is gone) */")]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
