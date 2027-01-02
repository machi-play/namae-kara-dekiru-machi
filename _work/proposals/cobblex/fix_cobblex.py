#!/usr/bin/env python3
"""[cobblex] the cobbled town's crossroads (石畳の旧市街):
 - 「ここがちょっと何なのか気になる」: a crossroads cell drew the lengthwise kerb course of a street (the darker row of long stones along each kerb) along two of its
   own edges, where no kerb is: a band of long stones right across two of the streets, between the junction and their zebras. A crossroads has no such course now.
 - 「横断歩道が石畳だと見えづらいかも」 --zebra 1: the stripes in the white every other town has (they were a dull stone white, #d2cbbd)
                                      --zebra 2: white stripes on a band of dark stone from kerb to kerb
                                      --zebra 0: the stripes as they are
usage: fix_cobblex.py (--check | -o OUT) --src IN --zebra N   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--zebra', type=int, required=True, choices=[0, 1, 2])
a = ap.parse_args(); z = a.zebra
t = open(a.src, encoding='utf-8').read()
E = [("eg=step(.33,abs(u)),'", "eg=step(.33,abs(u))*step(cm.g,.75),'/* [cobblex] no kerb course in a crossroads cell (g 1): it has no kerb along its edges */")]
if z:
    E.append(("for(let k=-2;k<=2;k++){const lat=k*.15;box(a?.17:.075,.007,a?.075:.17,x0+a*.64+(a?0:lat),ty-.003,z0+b*.64+(a?lat:0),cobAt(n)?'#d2cbbd':'#fbfaf5',{},0,false)}",
              ("if(cobAt(n)&&!winter)box(a?.2:.738,.006,a?.738:.2,x0+a*.64,ty-.004,z0+b*.64,'#77736c',{},0,false);/* [cobblex] on cobbles the zebra lies on a band of dark stone from kerb to kerb, 2 mm proud of the pavers, the stripes 2 mm proud of it */\n            " if z == 2 else "")
              + "for(let k=-2;k<=2;k++){const lat=k*.15;box(a?.17:.075,.007,a?.075:.17,x0+a*.64+(a?0:lat),ty-.003,z0+b*.64+(a?lat:0),'#fbfaf5',{},0,false)}"))
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
    t = t.replace(old, new)
if a.check:
    print('ok', z); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
