#!/usr/bin/env python3
"""[stationmat] the station's back door (user, 12/31: "this is not needed; put the yellow blocks here").
The dark mat on the landing between the tactile blocks and the door is removed, and the run of 点状 blocks on the landing
moves into its place, up to the door: z .06-.0825 -> .084-.1065 (the door's leaves are at .114).
It is also shortened to the door's width (user: "a little long"): nine blocks x -.2325..-.0305 -> seven blocks x -.229..-.071, centred on the door (-.15, 17 cm wide).
usage: fix_stationmat.py (--check | -o OUT) --src IN"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
R = [("/* the mat between the tactile blocks and the door */sB('back door mat',.15,.003,.022,'#4a4f57',DX,FL,BZ-.0245,{roughness:.95},false)}", "}"),
     ("a yellow 「出口」 sign on it, a mat on the landing */{const DX=LBD[0],", "a yellow 「出口」 sign on it; [stationmat] no mat: the tactile blocks lie right at the door */{const DX=LBD[0],"),
     ("svRun('x',-.2325,-.0305,.06,.0825,0,()=>.07);", "svRun('x',-.22875,-.07125,.084,.1065,0,()=>.07);/* [stationmat] right at the door, where its mat was, and as wide as the door: seven blocks, centred on it (it was nine, running on 3.5 cm past the door toward the ramp) */")]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
