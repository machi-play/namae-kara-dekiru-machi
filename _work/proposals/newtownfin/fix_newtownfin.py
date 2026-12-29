#!/usr/bin/env python3
"""newtownfin: the finished towers' white vertical fins ran exactly to the roof, so each fin's top face lay in the roof's plane and flickered
along the roof edge (user: 「ここがちらつく」). The fins now stop 3 mm under the roof edge, so no face shares the roof's plane.
Usage: fix_newtownfin.py --src IN -o OUT  |  fix_newtownfin.py --check --src IN"""
import argparse, sys, os
MAIN = os.path.realpath('/home/user/name-town/index.html')
A = "for(let q=0;q<=6;q++){B(.016,h,.02,col,px-w/2+q*w/6,.2,pz+d/2+.006,{},false);B(.02,h,.016,col,px+w/2+.006,.2,pz-d/2+q*d/6,{},false)}"
B = "for(let q=0;q<=6;q++){B(.016,h-.003,.02,col,px-w/2+q*w/6,.2,pz+d/2+.006,{},false);B(.02,h-.003,.016,col,px+w/2+.006,.2,pz-d/2+q*d/6,{},false)}/* [newtownfin] the fins stop just under the roof edge: no top face in the roof's plane */"
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); a = ap.parse_args()
s = open(a.src).read(); n = s.count(A)
if n != 1: sys.exit(f'anchor x{n}')
if a.check: print('check ok'); sys.exit(0)
if not a.o: sys.exit('need -o')
if os.path.realpath(a.o) == MAIN: sys.exit('refusing to write main')
open(a.o, 'w').write(s.replace(A, B)); print('wrote', a.o)
