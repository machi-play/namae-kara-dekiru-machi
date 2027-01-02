#!/usr/bin/env python3
"""温泉街の裏側の窓をなくす (later_list 391): the inn's back wall is left plain, with no windows on either floor; the windows on the two ends stay.
usage: fix_onsenback.py --src IN -o OUT  |  --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
E = [("/* windows at the back and the ends too, on both floors */for(let f=0;f<2;f++){const zb=f?-.675:-.705,xs=f?.605:.655,y=.12+f*.33;for(let q=-2;q<=2;q++){add(new THREE.BoxGeometry(.16,.12,.008),wd,q*.24,y,zb+.002,{},false);add(new THREE.BoxGeometry(.14,.1,.014),lit?winLit:'#e8dcc4',q*.24,y,zb+.002,lit?emis:{},false)}/* the pane 3 mm beyond its frame both outside and inside the wall */",
      "/* windows on the ends too, on both floors (the back wall is plain) */for(let f=0;f<2;f++){const xs=f?.605:.655,y=.12+f*.33;/* the pane 3 mm beyond its frame both outside and inside the wall */")]
p = argparse.ArgumentParser(); p.add_argument('--src', default=MAIN); p.add_argument('-o'); p.add_argument('--check', action='store_true'); a = p.parse_args()
t = open(a.src, encoding='utf8').read()
for o, n in E:
    if t.count(o) != 1: sys.exit('anchor x%d' % t.count(o))
    t = t.replace(o, n)
if a.check: print('check ok'); sys.exit()
if not a.o or os.path.realpath(a.o).startswith('/home/user/name-town/'): sys.exit('refusing: give -o outside the main folder')
open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)
