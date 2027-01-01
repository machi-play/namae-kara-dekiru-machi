#!/usr/bin/env python3
"""[shopmat] A shop's door mat floated: a slab .1 deep lay at the height of the building's base (.06 above the
ground), but the base reaches only .025 out from the wall, so .075 of the mat hung in the air.
  --variant 1  a stone step: a block of the base's stone on the ground under the door, from inside the base out to .1
               and half its height (.03); the mat becomes a threshold strip on the base's top (out to .022).
  --variant 2  the mat lies on the ground in front of the base (4 mm thick, from .027 to .1 out).
No random draw is involved.
Usage: fix_shopmat.py --src IN (--check | -o OUT) --variant 1|2"""
import argparse, os, sys
A = "SB(.24,.008,.1,0,.05,ty+.055,'#5a4a3e')}"
B = {1: "/* [shopmat] a stone step on the ground under the door, and the mat as a strip on the base's top */SB(.26,.03,.08,0,.06,ty,stone);SB(.16,.005,.022,0,.012,ty+.058,'#5a4a3e')}",
     2: "/* [shopmat] the mat lies on the ground in front of the base */SB(.24,.004,.073,0,.0635,ty,'#5a4a3e')}"}
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True); p.add_argument('--variant', type=int, choices=[1, 2], default=1)
    p.add_argument('--check', action='store_true'); p.add_argument('-o')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    if t.count(A) != 1: sys.exit('anchor x%d' % t.count(A))
    if a.check: print('ok'); return
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refuse')
    open(a.o, 'w', encoding='utf-8').write(t.replace(A, B[a.variant])); print('ok')
main()
