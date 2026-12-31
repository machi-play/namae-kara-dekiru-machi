#!/usr/bin/env python3
"""[stationstair] 駅前広場の植えこみに、上の段へのぼる階段がかぶっている (next_week 17, picture 510: 夜駅).
What was wrong: the station square (駅前広場) always put one 4.6 m square raised bed with a tree in the middle of each half, and a bench beside it. When the ground
beside the square is a level higher, the town's flight of steps between the two levels comes down onto the square from its end, right through that bed
(the flight is 3.7 m wide on the square's middle line; with one level's drop it runs 2.2 m into the bed). Nothing told the square about the flight.
Now the square asks where the flights are (their plan, cheeks included). On a side a flight lands on, the one bed becomes two narrower ones, either side of the
flight and 30 cm clear of its cheeks, each with its tree at the end toward the walk (beyond the foot of a one-level flight), and that side's bench moves from
the foot of the steps to the front of the bed nearer the station. A side with no flight is as before. No random draw is added, removed or reordered.
usage: fix_stationstair.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
OLD = ("B(2,.035,1.04,pave,0,0,1.48,{},false);[-1,1].forEach(s=>{B(.46,.03,.46,'#cfc6b6',s*.62,.035,1.5);B(.42,.029,.42,grass,s*.62,.04,1.5,{},false);"
       "tree(s*.62,1.5,.4);benchZ(s*.31,1.5,.035)})}")
NEW = ("B(2,.035,1.04,pave,0,0,1.48,{},false);\n"
       "            /* [stationstair] no bed under a flight of steps: FL, every town flight's plan (lsR, cheeks included) in the station's frame. On a side one lands on, a narrower bed either side of it\n"
       "               (3 cm clear of the cheeks, at most .3 deep, none in a strip under .16), its tree toward the walk, and the bench at the front of the first of them instead of the flight's foot */\n"
       "            const bed=(px,pz,d)=>{B(.46,.03,d,'#cfc6b6',px,.035,pz);B(.42,.029,d-.04,grass,px,.04,pz,{},false)},FL=LSTAIR.map(f=>{const R=lsR(f),P=[[R[0],R[2]],[R[1],R[3]]].map(([u,w])=>{const dx=u-N/2-x,dz=w-N/2-z;return [dx*Math.cos(face)-dz*Math.sin(face),dx*Math.sin(face)+dz*Math.cos(face)]});\n"
       "              return [Math.min(P[0][0],P[1][0]),Math.max(P[0][0],P[1][0]),Math.min(P[0][1],P[1][1]),Math.max(P[0][1],P[1][1])]});\n"
       "            [-1,1].forEach(s=>{const F=FL.find(R=>R[0]<s*.62+.26&&R[1]>s*.62-.26&&R[2]<1.76&&R[3]>1.24);if(!F){bed(s*.62,1.5,.46);tree(s*.62,1.5,.4);benchZ(s*.31,1.5,.035);return}\n"
       "              let nb=0;[[1.04,F[2]-.03,1],[F[3]+.03,1.96,0]].forEach(([z0,z1,nr])=>{const d=Math.min(z1-z0,.3);if(d<.16)return;const zc=nr?z1-d/2:z0+d/2;bed(s*.62,zc,d);tree(s*.51,zc,.4);if(!nb++)benchZ(s*.31,zc,.035)})})}")
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
if t.count(OLD) != 1:
    sys.exit('anchor x%d: %s' % (t.count(OLD), OLD[:60]))
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.realpath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t.replace(OLD, NEW))
