#!/usr/bin/env python3
"""ひまわり 案1 + 日の当たる向きと場所 (later_list 403: 「ひまわりは案１でいいんだけど、絶対光が当たっていない」).
On top of fix_sunflower.py --variant 1 (the row of six along the side of a house):
 - where: a sunflower row only along the wall the morning and the midday sun both shine on (the town's LIGHT 朝 and 昼), never in a house's or flats' shade;
   the garden spot search simply skips the other walls for a kind that needs the sun (sun:1), so no draw is added to the town's random stream
 - facing: the open heads face east, toward the morning sun (LIGHT 朝), as a sunflower in bloom does, each turned a little its own way (the row's own q(), as before)
usage: fix_sunflower_sun.py --check | [--src IN] -o OUT   (never writes inside /home/user/name-town/)"""
import os, sys, argparse
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import gardencore as G
import fix_sunflower as S
rep = G.rep
TOWN = '/home/user/name-town'

def apply(t):
    t = S.apply(t, 1)
    # the kind says it needs the sun
    t = rep(t, "{at:'side',n:2,\n      /* a sunflower as grown",
            "{at:'side',n:2,sun:1/* needs the sun: only along a wall the morning and midday sun shine on */,\n      /* a sunflower as grown")
    # the spot search: for such a kind, a side strip only where the wall faces the morning and the midday sun
    t = rep(t, "doorOf(n).join()!==[-a,-b].join(),",
            "doorOf(n).join()!==[-a,-b].join()&&(!K.sun||[LIGHT['朝'],LIGHT['昼']].every(l=>{const z=THREE.MathUtils.degToRad(l.az);return -a*Math.cos(z)-b*Math.sin(z)>0})),")
    t = rep(t, "'side' a strip along the side wall of a house,",
            "'side' a strip along the side wall of a house (sun: only a wall the morning and midday sun shine on),")
    # the heads face east, toward the morning sun, not the town's first view
    t = rep(t, "turned to the south-east like its neighbours (toward the town's first view)",
            "turned east toward the morning sun like its neighbours (as an open sunflower does)")
    t = rep(t, "draw(s,x0,ty,z0,q){const fa=.45+.2*q(),K=this;",
            "draw(s,x0,ty,z0,q){const fa=Math.PI/2-THREE.MathUtils.degToRad(LIGHT['朝'].az)+.2*(q()-.5),K=this;")
    return t

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--src', default=G.MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf-8').read()
    if a.check:
        apply(t)
        print('check ok')
        sys.exit(0)
    if not a.o:
        sys.exit('refusing: give -o OUT')
    o = os.path.realpath(a.o)
    if o == os.path.realpath(TOWN) or o.startswith(os.path.realpath(TOWN) + os.sep):
        sys.exit('refusing: never write inside %s' % TOWN)
    open(o, 'w', encoding='utf-8').write(apply(t))
    print('wrote', o)
