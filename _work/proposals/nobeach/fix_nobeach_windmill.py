#!/usr/bin/env python3
"""[nobeach] follow-up: 風車も砂浜に置かない (user, after seeing the four landmarks left on the beach: 「風車は砂浜の上は嫌」).
The windmill leaves the list of landmarks that may stand on sand; the lighthouse, the shrine gate and the clock tower stay on it.
It is then sited like every other inland landmark (a site with sand in its plots or under its forecourt is a last resort; in a town for two
it crosses the river when its own side offers nothing else). No random draw is involved.
usage: fix_nobeach_windmill.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
OLD = "const BEACHLM=['light','torii','mill','clock'];"
NEW = "const BEACHLM=['light','torii','clock'];"
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
if t.count(OLD) != 1:
    sys.exit('anchor x%d' % t.count(OLD))
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t.replace(OLD, NEW))
