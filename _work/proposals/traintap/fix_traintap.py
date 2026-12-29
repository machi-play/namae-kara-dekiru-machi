#!/usr/bin/env python3
"""[traintap] 電車をタップした時の反応 (12/29: 「全体が光って少し不自然。もう少し他のを考えて」).
A tap made four big soft glows (2.2 x the train's width) at the train's two ends blink twice, so the whole train seemed to light up. Three other reactions to compare:
  --variant 1  the train gives a small hop on its springs (1.4 cm up, then a smaller one), no light
  --variant 2  only its lamps flash twice: small glows (0.55 x its width) at the two ends
  --variant 3  both: the small hop and the small lamps
usage: fix_traintap.py --variant N (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
OLD = ("    /* 電車: its lights blink twice */\n"
       "    function rxLamps(g){const E=rxEnds(g),s=E.w*2.2,blink=a=>Math.max(Math.exp(-(((a-.25)/.12)**2)),Math.exp(-(((a-.75)/.12)**2)));\n"
       "      E.f.concat(E.r).forEach(p=>rxGlow(g,p,'#fff4d6',s,blink,1.2))}\n")
HOP = "rxCh(g.uuid+'hop',.8,[[g,'position','y',a=>a<.36?.014*Math.sin(Math.PI*a/.36):a<.62?.005*Math.sin(Math.PI*(a-.36)/.26):0,26]]);"
LAMP = "{const E=rxEnds(g),s=E.w*.55,blink=a=>Math.max(Math.exp(-(((a-.25)/.12)**2)),Math.exp(-(((a-.75)/.12)**2)));E.f.concat(E.r).forEach(p=>rxGlow(g,p,'#fff4d6',s,blink,1.2))}"
V = {1: ("a small hop on its springs (up 1.4 cm and down, then a smaller one), no light", HOP),
     2: ("only its lamps flash twice: small glows at its two ends, not over the whole train", LAMP),
     3: ("a small hop on its springs, and its lamps flash twice (small glows at its two ends)", HOP + LAMP)}
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--variant', type=int, choices=[1, 2, 3], required=True)
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
if t.count(OLD) != 1:
    sys.exit('anchor x%d' % t.count(OLD))
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
d, body = V[a.variant]
open(a.o, 'w', encoding='utf-8').write(t.replace(OLD, "    /* 電車 [traintap]: %s */\n    function rxLamps(g){%s}\n" % (d, body)))
