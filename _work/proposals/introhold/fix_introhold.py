#!/usr/bin/env python3
"""[introhold] the how-to card's first showing lasts as long as the demo town is seen in every later round.
The card first stood fully shown for 3 s and then started its story over, so the turning 3D town was gone after 3 s
(the user: 「始めの回る時間が短すぎ」). In each later round the town rises at 3.8 s and stays until the round ends at 13.5 s: 9.7 s.
The first showing now holds 9.7 s too.
usage: fix_introhold.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
OLD = "const IH=3000,IL=13500;"
NEW = "const IH=9700/* [introhold] as long as the demo town shows in each later round (it rises at 3.8 s of IL) */,IL=13500;"
t = open(a.src, encoding='utf-8').read()
if t.count(OLD) != 1:
    sys.exit('anchor x%d: %s' % (t.count(OLD), OLD))
t = t.replace(OLD, NEW)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
