#!/usr/bin/env python3
"""[lstairtop] 階段のいちばん上が、上がった先の地面より高い (12/29, the user's picture of a flight between two levels of open ground).
The treads end level with the upper ground, but the stone cheeks either side stood 3 cm (30 cm) over every tread, the top one too: so at the head of the flight
a block of stone stood up over the lawn it leads to. Now the cheek beside the top tread ends level with the upper ground; lower down they step as before.
usage: fix_lstairtop.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
OLD = "[-1,1].forEach(sd=>box(a?tr+.002:LSCW,h+.03,a?LSCW:tr+.002,px+ta*sd*(W/2+LSCW/2),tn,pz+tb*sd*(W/2+LSCW/2),'#b3aa9b'))}});RVT=0;"
NEW = "/* [lstairtop] beside the top tread the cheek ends level with the upper ground */[-1,1].forEach(sd=>box(a?tr+.002:LSCW,h+(k?.03:0),a?LSCW:tr+.002,px+ta*sd*(W/2+LSCW/2),tn,pz+tb*sd*(W/2+LSCW/2),'#b3aa9b'))}});RVT=0;"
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
