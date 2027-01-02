#!/usr/bin/env python3
"""[parkcolour] the car parks' asphalt in the street's own colour (user, 12/31: "make the car parks' asphalt the same colour as the road").
Two car parks had a grey of their own; both now ask the street's colour function, capC({t:'road'}) ('#74777d', in winter '#cdd3d8'),
as the hospital's car park and every landmark's driveway already do:
  - the city hall's car park and its driveway (was '#8d9096', lighter than the street; still kept clear of the app's snow cover);
  - the 月極駐車場 on a street lot (was '#6b6f75', darker than the street).
In the cobbled town the streets are setts drawn over the same asphalt colour; the car parks stay asphalt there, as the hospital's does.
usage: fix_parkcolour.py (--check | -o OUT) --src IN"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
R = [("const m=B(x1-x0,.004,z1-z0,'#8d9096',", "const m=B(x1-x0,.004,z1-z0,capC({t:'road'})/* [parkcolour] the street's own asphalt */,"),
     ("const own=R.lm==='hall'?mat('#8d9096',{roughness:.9}):null;", "const own=R.lm==='hall'?mat(asph/* [parkcolour] */,{roughness:.9}):null;"),
     ("Bx(s1-s0,.012,.92,(s0+s1)/2,0,.04,'#6b6f75',false)}", "Bx(s1-s0,.012,.92,(s0+s1)/2,0,.04,capC({t:'road'})/* [parkcolour] the street's own asphalt */,false)}")]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
