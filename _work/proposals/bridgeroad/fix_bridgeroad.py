#!/usr/bin/env python3
"""[bridgeroad] the bridge's carriageway was pale stone (#c8c1b2) between two stretches of grey asphalt (user, 12/31: "match this to the road round it").
Now the deck is the street's own surface: its colour (capC of a road: asphalt, packed snow in winter; in the cobbled town the setts' own ground),
and the street's white centre dash (.3 long, .05 wide, .004 proud, one at the middle of the cell, as on every street cell) except in the cobbled town,
whose streets have none.
usage: fix_bridgeroad.py (--check | -o OUT) --src IN"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
R = [("wd=winter?'#cdd3d8':CV.deck,", "wd=capC({t:'road'})/* [bridgeroad] the street's own surface runs on over the bridge */,"),
     ("if(CV.line)arc(-.15,.15,-.003,.004,.05,0,'#fbfaf5',false);", "if(!COB)arc(-.15,.15,-.003,.004,.05,0,'#fbfaf5',false);/* [bridgeroad] the street's centre dash (none on cobbles) */"),
     ('const CV={"deck":"#c8c1b2",', 'const CV={')]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if 'CV.deck' in t or 'CV.line' in t:
    sys.exit('CV.deck / CV.line still used')
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
