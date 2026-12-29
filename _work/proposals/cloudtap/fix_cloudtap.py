#!/usr/bin/env python3
"""[cloudtap] 雲を押してもカードが出る (12/29). A tap on a cloud was looked past (the thing behind it got the card, or nothing). Now a cloud that is the
nearest thing under the tap gives the 雲 card (the app already had its text), and the card follows the cloud as it drifts.
usage: fix_cloudtap.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
OLD = "      for(const i of hs){const o=i.object;if(!o.isMesh||puff(o))continue;"
NEW = ("      for(const i of hs){const o=i.object;if(!o.isMesh)continue;\n"
       "        /* [cloudtap] a cloud that is the nearest thing under the tap: its own card, following it as it drifts */\n"
       "        if(puff(o)){const cg=o.parent;if(!cg.visible||o.material.opacity<.05||CARD.clouds===undefined)continue;if(best&&best.d<i.distance)break;return {k:'clouds',pt:()=>cg.getWorldPosition(W)}}")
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
