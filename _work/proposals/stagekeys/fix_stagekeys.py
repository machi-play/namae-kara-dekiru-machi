#!/usr/bin/env python3
"""[stagekeys] On the open-air stage's two-tier keyboard stand, the two arms that carry the upper keyboard started
under the red lower keyboard (at z -.53, 9 mm inside its front face at -.521) and rose forward through its front
edge: they stuck out of the red body. Their tops also ended about 1 mm short of the upper keyboard.
Now the upper tier stands on two posts OUTSIDE the lower keyboard's ends (x .193 and .407, their near sides 4 mm
clear of its end faces at .2 and .4), so nothing crosses the red body or the keys: a cross bar under the lower
keyboard (on the stand's two top bars, at z -.53) sticks out 1 cm past each end, a post rises from each end of it,
leaning forward, to a second cross bar that lies along the underside of the upper keyboard, which rests on it
(sunk .5 mm, as the lower one rests on its bars). The stand's own bars, the keyboards, the keys, the player and
the hands are not moved.
Checked and left alone: the floor bars lie on the deck; the X legs' ends stay above the deck (.7 mm) and end
inside the top bars under the keyboard (their end caps reach .7 mm into its underside, out of sight); the upper
keyboard's low edge is 20 mm above the lower one's panel and knobs; the player's body is 10 mm behind the lower
keyboard; the drummer's nearest stand foot is at x .164, the left post at .193; the player's arms stay within x .25 to .35.
No random draw added, removed or moved.
Usage: fix_stagekeys.py --src IN (--check | -o OUT)"""
import argparse, os, sys
A = "[.235,.365].forEach(x=>{put('stand',rodG([x,F0+.0035,-.58],[x,F0+.0035,-.518],.0035));put('stand',rodG([x,.2355,-.575],[x,.2355,-.523],.003));put('stand',rodG([x,.2355,-.53],[x,.283,-.505],.003))});"
B = ("[.235,.365].forEach(x=>{put('stand',rodG([x,F0+.0035,-.58],[x,F0+.0035,-.518],.0035));put('stand',rodG([x,.2355,-.575],[x,.2355,-.523],.003))});"
     "/* [stagekeys] the upper tier stands on two posts outside the lower keyboard's ends (4 mm clear of them), not through its front: a cross bar on the stand's top bars, a post at each end of it, a cross bar under the upper keyboard */"
     "put('stand',rodG([.19,.2355,-.53],[.41,.2355,-.53],.003));put('stand',rodG([.19,.2827,-.5141],[.41,.2827,-.5141],.003));[.193,.407].forEach(x=>put('stand',rodG([x,.2355,-.53],[x,.2827,-.5141],.003)));")
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True)
    p.add_argument('--check', action='store_true'); p.add_argument('-o')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    if t.count(A) != 1: sys.exit('anchor x%d' % t.count(A))
    if a.check: print('ok'); return
    if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('give -o outside the main folder')
    open(a.o, 'w', encoding='utf-8').write(t.replace(A, B)); print('ok')
main()
