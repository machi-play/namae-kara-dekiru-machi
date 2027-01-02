#!/usr/bin/env python3
"""millwin: the windmill's small upper window no longer lights up at dusk/night (user: 「ここは光らないでいい」).
Usage: fix_millwin.py --src IN -o OUT  |  fix_millwin.py --check --src IN"""
import argparse, sys, os
MAIN = os.path.realpath('/home/user/name-town/index.html')
A = "box(.12,.14,.03,x+wx*.33,y+.72,z+wz*.33,lit?winLit:'#5f789a',lit?emis:{},RW);"
B = "box(.12,.14,.03,x+wx*.33,y+.72,z+wz*.33,'#5f789a',{},RW);/* [millwin] the small window up the tower stays dark at night: no one is up there */"
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); a = ap.parse_args()
s = open(a.src).read(); n = s.count(A)
if n != 1: sys.exit(f'anchor x{n}')
if a.check: print('check ok'); sys.exit(0)
if not a.o: sys.exit('need -o')
if os.path.realpath(a.o) == MAIN: sys.exit('refusing to write main')
open(a.o, 'w').write(s.replace(A, B)); print('wrote', a.o)
