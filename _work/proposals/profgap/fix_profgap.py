#!/usr/bin/env python3
"""Profile card before a town is made: the empty chip row and empty list kept their bottom margins (18 + 16 px) under the heading; hide them while the card is empty, and drop the rule above the line (nothing above it to divide)."""
import argparse,sys
R=[(".card.pre .aft{display:none!important}",".card.pre .aft,.card.pre #mean,.card.pre #prof{display:none!important}.card.pre .story{border-top:0;padding-top:0}")]
ap=argparse.ArgumentParser();ap.add_argument('src',nargs='?',default='/home/user/name-town/index.html');ap.add_argument('--check',action='store_true');ap.add_argument('-o');a=ap.parse_args()
s=open(a.src,encoding='utf-8').read()
for o,n in R:
    if s.count(o)!=1:print('anchor count',s.count(o),o);sys.exit(1)
    s=s.replace(o,n)
print('OK',len(R))
if not a.check:open(a.o or a.src,'w',encoding='utf-8').write(s)
