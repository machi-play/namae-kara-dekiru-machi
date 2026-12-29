#!/usr/bin/env python3
"""[swingpush] ブランコを押す (next_week B24): on every swing (the 公園's and a 児童公園's) a tap is a push. Each push adds to the swing of the seat nearest the tap
(.3 rad a push, up to .9 rad), in the way it is already going; left alone it dies down slowly (over about 10 s) and stops. No sound, no bubble, no words.
Before: one tap threw the seat straight up to .85-.95 rad and it settled in about 3 s.
usage: fix_swingpush.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
EDITS = [
 ("only the seat nearest the tap swings up high and settles back; the other goes on as it was (later_list 377) */",
  "a tap pushes the seat nearest it: each push adds .3 rad to its swing, up to .9 rad, the way it is going; left alone it dies down slowly and stops. The other seat goes on as it was (later_list 377; [swingpush]) */"),
 ("S.forEach(o=>rxGo(o,()=>{const s=rxSpring(o.userData.swing===1?2.2:3,1.3);return {f:dt=>{const on=s.step(dt);rx(o,'rotation','x',on?s.x:0);return on},s,end:()=>rx(o,'rotation','x',0)}},e=>e.s.kick(o.userData.swing===1?.85:.95)));return S}",
  "S.forEach(o=>{const w=o.userData.swing===1?2.2:3;rxGo(o,()=>{const s=rxSpring(w,3.5);return {f:dt=>{const on=s.step(dt);rx(o,'rotation','x',on?s.x:0);return on},s,end:()=>rx(o,'rotation','x',0)}},e=>e.s.kick(Math.min(.9,Math.hypot(e.s.x,e.s.v/w)+.3)))});return S}"),
]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for old, new in EDITS:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
for old, new in EDITS:
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
