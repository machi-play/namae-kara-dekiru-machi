#!/usr/bin/env python3
"""[tulipleaf] the tulips' greenery lay over the white rim of their bed (user, 12/31: "they still overlap", the left edge circled).
 leaves: each tulip has three leaves leaning 31-43 degrees outward, their tips 3.5-4.5 cm from the stem, while a stem may stand 8 mm inside the
         soil's edge, so a leaf pointing outward covered the rim (1.4 cm wide) and passed its outer face by up to 4 mm.
         Now a leaf whose tip would pass the soil's edge is turned to point another way (opposite first, then to either side);
         if no way fits (a very narrow bed) it stands steeper (11 degrees).
 mounds: the low foliage mounds are 1.5 slots wide, so the end ones lay a quarter slot (about 9 mm) over the rim; in a bed under 7 cm deep
         they could pass it front or back too. Now each mound is held inside the soil's edge (1 mm clear).
The random draws are the same and in the same order.
usage: fix_tulipleaf.py (--check | -o OUT) --src IN"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
OLD = "[0,1,2].forEach(e=>{const l=leaf.clone();l.rotateZ(.55+r()*.2);l.rotateY(e*2.09+r()*.8);l.translate(x,top,z);put(e%2?'#6cc24a':'#62b843',l)})"
NEW = ("[0,1,2].forEach(e=>{const l=leaf.clone(),la=.55+r()*.2,lb=e*2.09+r()*.8,LL=Math.sin(la)*.064+.006/* how far its tip reaches from the stem */,"
       "lin=b=>{const px=x-Math.cos(b)*LL,pz=z+Math.sin(b)*LL;return shape==='round'||shape==='oval'?(px*px)/(bw*bw/4)+(pz*pz)/(bd*bd/4)<.96:Math.abs(px)<bw/2-.001&&Math.abs(pz)<bd/2-.001},"
       "lf=[0,Math.PI,Math.PI/2,-Math.PI/2].map(o=>lb+o).find(lin)/* [tulipleaf] no leaf lies over the bed's rim: one that would is turned another way (or, in a bed too narrow for any, stands steeper) */;"
       "l.rotateZ(lf===undefined?.2:la);l.rotateY(lf===undefined?lb:lf);l.translate(x,top,z);put(e%2?'#6cc24a':'#62b843',l)})")
O2 = "m2.scale(bw/nm*.75,.016,Math.min(bd*.42,.03));m2.translate(-bw/2+(k+.5)*bw/nm,top+.002,(r()-.5)*bd*.2);"
N2 = ("const mx=bw/nm*.75,mz=Math.min(bd*.42,.03),cl=(v,lim)=>Math.max(-lim,Math.min(lim,v))/* [tulipleaf] each mound inside the soil's edge, not over the rim */;"
      "m2.scale(mx,.016,mz);m2.translate(cl(-bw/2+(k+.5)*bw/nm,Math.max(0,bw/2-mx-.001)),top+.002,cl((r()-.5)*bd*.2,Math.max(0,bd/2-mz-.001)));")
for o, n in ((OLD, NEW), (O2, N2)):
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
