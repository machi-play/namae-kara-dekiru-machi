#!/usr/bin/env python3
"""stagestep: the open-air stage's four side treads keep no snow in winter: the crew sweep them to climb up
and the speaker stacks (user: 「野外ステージの階段は雪を落として」「あと、音響の上も」). The deck, roof and the rest keep their snow as today.
Usage: fix_stagestep.py --src IN -o OUT  |  fix_stagestep.py --check --src IN"""
import argparse, sys, os
MAIN = os.path.realpath('/home/user/name-town/index.html')
E2A = "[-1,1].forEach(e=>{for(let q=0;q<3;q++){B(.18,.16,.16,'#1b1d22',e*.82,.03+q*.16,-.5);"
E2B = "[-1,1].forEach(e=>{for(let q=0;q<3;q++){B(.18,.16,.16,'#1b1d22',e*.82,.03+q*.16,-.5).userData.nosnow=1;/* [stagestep] nor on the speaker stacks: the crew keep the gear clear */"
A = "for(let q=0;q<4;q++)B(.07,.13-q*.032,.14,'#2b2e36',-.685-q*.07,.03,-.8,{},false);"
B = "for(let q=0;q<4;q++)B(.07,.13-q*.032,.14,'#2b2e36',-.685-q*.07,.03,-.8,{},false).userData.nosnow=1;/* [stagestep] swept clear of snow to be climbed */"
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); a = ap.parse_args()
s = open(a.src).read()
for x in (A, E2A):
    n = s.count(x)
    if n != 1: sys.exit(f'anchor x{n}: {x[:50]}')
if a.check: print('check ok'); sys.exit(0)
if not a.o: sys.exit('need -o')
if os.path.realpath(a.o) == MAIN: sys.exit('refusing to write main')
open(a.o, 'w').write(s.replace(A, B).replace(E2A, E2B)); print('wrote', a.o)
