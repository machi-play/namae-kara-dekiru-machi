#!/usr/bin/env python3
"""見晴らし公園わきの舗装の縁の小さな段 (later_list 396)「がたつかせない」
In 案2 (fix_lookoutway.py v2) the park's gravel path in 丘のまち is one plot long and turns inside it: one run from the gate,
then a short stub (.33 long, .36 wide) to the top of the flight down. The footpath drawing (ZPATH, shared with the zoo's path)
took a run's long axis from its shape (sx>sz). A stub shorter than it is wide was turned a quarter turn, so its sides were
handled as its ends: they were cut back 2.5 mm short of the flight's cheeks (to x .1475 instead of .18).
The next run ends at .18, so the outer edge had a 3 cm jog at the turn.

Fix: each run keeps the way it runs (along x or z), and the drawing uses that. Its sides stay at the path's full width,
in line with the run before the turn. Its far end now stops 2.5 mm short of the flight's cheeks, as every run's end does.
Only runs shorter than the path's width change: a turn on the path's last plot. That is the lookout's v2 path, and in main
the zoo's path where it turns on its last plot. Nothing else moves.
Bases: main, fix_lookoutway.py v1 and v2. On main and v1 it only touches the zoo's path.
usage: fix_lookoutedge.py --src IN -o OUT  |  --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
R = [("run=([a,b],p0,p1)=>{if(p1-p0<.002)return;const m=(p0+p1)/2,r=[a?p1-p0:w,a?w:p1-p0,x0+a*m,ty,z0+b*m],",
      "run=([a,b],p0,p1)=>{if(p1-p0<.002)return;const m=(p0+p1)/2,r=[a?p1-p0:w,a?w:p1-p0,x0+a*m,ty,z0+b*m,a?1:0/* [lookoutedge] the way it runs */],"),
     ("RS.forEach(([sx,sz,X,y,Z],k)=>{const lx=sx>sz,",
      "RS.forEach(([sx,sz,X,y,Z,dx],k)=>{const lx=dx===undefined?sx>sz:dx===1/* [lookoutedge] (later_list 396) along the way it runs, even where it is shorter than wide */,")]


def apply(t):
    for old, new in R:
        n = t.count(old)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, old[:80]))
        t = t.replace(old, new)
    return t


p = argparse.ArgumentParser()
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if a.check:
    apply(t)
    print('check ok')
    sys.exit()
if not a.o or os.path.realpath(a.o).startswith('/home/user/name-town/'):
    sys.exit('refusing: give -o, outside /home/user/name-town/')
open(a.o, 'w', encoding='utf8').write(apply(t))
print('wrote', a.o)
