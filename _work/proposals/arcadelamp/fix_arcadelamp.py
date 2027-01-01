#!/usr/bin/env python3
"""[arcadelamp] The shopping arcade's two lamps by its way in stood .935 from the plot's middle, so
their flared foot (radius .032) ran 7 mm past the plot's edge (.96) into the next plot and the
street's pavement, where its buried faces showed as black and white triangles. Now they stand at
.925, the whole foot inside the plot (3 mm to spare).
Usage: fix_arcadelamp.py --src IN (--check | -o OUT)"""
import argparse, os, sys
A = "[[-.935,.935],[.935,.935]].forEach(([px,pz])=>lamp(px,pz));"
B = "[[-.925,.925],[.925,.925]].forEach(([px,pz])=>lamp(px,pz));/* [arcadelamp] the foot (r .032) wholly inside the plot (.96) */"
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True)
    p.add_argument('--check', action='store_true'); p.add_argument('-o')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    if t.count(A) != 1: sys.exit('anchor x%d' % t.count(A))
    if a.check: print('ok'); return
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refuse')
    open(a.o, 'w', encoding='utf-8').write(t.replace(A, B)); print('ok')
main()
