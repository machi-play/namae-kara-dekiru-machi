#!/usr/bin/env python3
"""[smallfix3] more small fixes from the user's review of 12/30:
  clouds   「雲が一か所に集まりすぎ」: the six clouds start a sixth of a turn apart, but the lower ones went round up to a third faster than the higher ones, so within a few
           minutes they caught each other up and bunched. Now all go round at one pace and keep their spacing; the start's jitter is halved (same draws).
usage: fix_smallfix3.py (--check | -o OUT) --src IN [--part clouds]   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
P = {
 'clouds': [("const a0=k/6*Math.PI*2+q()*.7,rad=", "const a0=k/6*Math.PI*2+q()*.35/* [smallfix3] */,rad="),
            ("anim.push(t=>{const a=a0-t*.00002*/* the lower ones a little faster */(1.15-.3*(yy-ch)/1.4);g.position.x=",
             "anim.push(t=>{const a=a0-t*.00002/* [smallfix3] all at one pace, so they keep their spacing and never bunch */;g.position.x=")],
}
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--part', default=','.join(P))
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for k in a.part.split(','):
    for old, new in P[k]:
        if t.count(old) != 1:
            sys.exit('anchor %s x%d: %s' % (k, t.count(old), old[:50]))
        t = t.replace(old, new)
if a.check:
    print('ok', a.part); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
