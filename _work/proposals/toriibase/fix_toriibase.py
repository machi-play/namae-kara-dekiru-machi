#!/usr/bin/env python3
"""toriibase: the hill torii's stone base is made long enough along the gate that both pillars' black feet (根巻) stand fully on it,
with a margin like a real torii's 亀腹/台石 (user: 「鳥居の足が土台からはみ出している」). Was 0.9 along the pillars' line (pillars at ±0.45, feet r 0.09).
Usage: fix_toriibase.py --src IN -o OUT  |  fix_toriibase.py --check --src IN"""
import argparse, sys, os
MAIN = os.path.realpath('/home/user/name-town/index.html')
A = "add(new THREE.BoxGeometry(1.1,.1,.9),'#c9c2b6',0,.05,0);[-.45,.45].forEach(zz=>{add(new THREE.CylinderGeometry(.06,.07,1.08,10),red"
B = "add(new THREE.BoxGeometry(1.1,.1,1.3),'#c9c2b6',0,.05,0)/* [toriibase] long enough that both pillars' feet stand on it with room to spare */;[-.45,.45].forEach(zz=>{add(new THREE.CylinderGeometry(.06,.07,1.08,10),red"
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); a = ap.parse_args()
s = open(a.src).read(); n = s.count(A)
if n != 1: sys.exit(f'anchor x{n}')
if a.check: print('check ok'); sys.exit(0)
if not a.o: sys.exit('need -o')
if os.path.realpath(a.o) == MAIN: sys.exit('refusing to write main')
open(a.o, 'w').write(s.replace(A, B)); print('wrote', a.o)
