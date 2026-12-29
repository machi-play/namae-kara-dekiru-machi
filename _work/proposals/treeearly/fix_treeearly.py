#!/usr/bin/env python3
"""[treeearly] 町ができていく途中、まだ生えてくる前のはずの木（雪のない緑の小さな杉）が、はじめから出ている (B34, 526_tree_early.webp: 冬・山のまち).
A tree or bush model is drawn as one instanced mesh per part (trunk, each tier of the crown). The reveal decided part by part what stays still, and its
rule "flat under a higher ground next to it stays" (meant for flat things lying by a step) also caught a part of a plant: beside a step one level up, a
conifer's lowest tier ends just under the upper ground's height, so that tier alone stood there from the start, green and without its snow, while the
trunk, the upper tiers and the snow grew later. (A bush beside a step was caught whole in the same way, in every season.)
Now that rule is not applied to the plant models, as it already is not to flowers: every part of a plant on the ground grows with the others.
Only the reveal changes; the finished town is the same.
usage: fix_treeearly.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
OLD = "if((!fl&&bb.max.y<=g1+.07)||bb.min.y<g0-.3||bb.min.y>g1+2.6)continue;any=1;"
NEW = "/* [treeearly] a plant model's part is never \"flat by a higher ground\": beside a step a conifer's lowest tier (or a whole bush) ends under the upper ground, and must still grow with the rest */if((!fl&&!im.userData.plant&&bb.max.y<=g1+.07)||bb.min.y<g0-.3||bb.min.y>g1+2.6)continue;any=1;"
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
