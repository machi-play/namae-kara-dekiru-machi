#!/usr/bin/env python3
"""[hokwhite] the wayside shrine (祠): the white paper under its porch is taken away (user, 12/31: "the white one is not needed"):
the two 紙垂 and their thin rope under the porch beam, and the white paper slip on the 頭貫. The torii keeps its three 紙垂.
usage: fix_hokwhite.py (--check | -o OUT) --src IN"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
R = [("\n    rod([-.033,yr,-.125],[.033,yr,-.125],.0012,SH,6);[-.017,.017].forEach(s=>shide(s,yr,-.125));", ""),
     ("Bx(.006,.007,.001,-.013,.1505,-.1445,'#f7f5ef',false);", ""),
     (",RW=.062,yr=.142,XS=", ",RW=.062,XS="),
     (", a white paper slip on the 頭貫 */", " */"),
     ("/* 紙垂 under the torii's 貫 and under the porch beam, each row hung on a thin straight rope (no しめ縄): three under the torii, two at the shrine */", "/* 紙垂 under the torii's 貫, hung on a thin straight rope (no しめ縄): three ([hokwhite] none at the shrine's porch) */")]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
i = t.find("if(u.k==='hok'){"); j = t.find("if(u.k==='veg'){")
if 'yr' in __import__('re').findall(r'\byr\b', t[i:j]):
    sys.exit('yr still used')
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
