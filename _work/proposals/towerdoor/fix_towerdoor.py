#!/usr/bin/env python3
"""towerdoor: the observation tower's glass door started at the paving with its glass covering the frame's foot, so it had no bottom rail
and looked sunk into the floor (user: 「展望タワーのドアの下の部分が見えないけど沈み込んでる？」). The glass and the middle stile now stand on a
dark bottom rail like a real aluminium shop door; the frame is a little taller so the glass keeps its height (its top goes behind the name board).
Usage: fix_towerdoor.py --src IN -o OUT  |  fix_towerdoor.py --check --src IN"""
import argparse, sys, os
MAIN = os.path.realpath('/home/user/name-town/index.html')
A = "B(.15,.13,.012,'#4a5058',0,by,BS+.004,{},false);B(.13,.12,.014,lit?winLit:'#6fb6e0',0,by,BS+.006,lit?emis:{roughness:.5,metalness:0},false);B(.004,.12,.016,'#4a5058',0,by,BS+.008,{},false);"
B = "B(.15,.14,.012,'#4a5058',0,by,BS+.004,{},false);B(.13,.12,.014,lit?winLit:'#6fb6e0',0,by+.012,BS+.006,lit?emis:{roughness:.5,metalness:0},false);B(.004,.12,.016,'#4a5058',0,by+.012,BS+.008,{},false);/* [towerdoor] the glass stands on the frame's bottom rail, so the door's foot shows */"
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); a = ap.parse_args()
s = open(a.src).read(); n = s.count(A)
if n != 1: sys.exit(f'anchor x{n}')
if a.check: print('check ok'); sys.exit(0)
if not a.o: sys.exit('need -o')
if os.path.realpath(a.o) == MAIN: sys.exit('refusing to write main')
open(a.o, 'w').write(s.replace(A, B)); print('wrote', a.o)
