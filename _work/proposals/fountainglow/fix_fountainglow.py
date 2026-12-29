#!/usr/bin/env python3
"""fountainglow: at dusk/night the fountain's top jet and its crown of jets glow blue-white (emissive .5, caught by the bloom), so the top
sparkles too much (user: 「夜だと、噴水の上の方のきらめきが目立ちすぎる」).
 --variant 1  ひかえめ: the water glows a third as much (.5 -> .16), a faint lit-from-below look like a lit fountain at night
 --variant 2  光らない: the water does not glow at all; it shows only by the plaza's lamps, like an unlit fountain after dark
Usage: fix_fountainglow.py --variant N --src IN -o OUT  |  --check --variant N --src IN"""
import argparse, sys, os
MAIN = os.path.realpath('/home/user/name-town/index.html')
A = "emissive:lit?'#7fb8ff':'#000000',emissiveIntensity:lit?.5:0});"
V = {1: "emissive:lit?'#7fb8ff':'#000000',emissiveIntensity:lit?.16:0}/* [fountainglow] a faint glow only */);",
     2: "emissive:'#000000',emissiveIntensity:0}/* [fountainglow] the jets do not glow at night */);"}
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--variant', type=int, required=True, choices=[1,2]); a = ap.parse_args()
s = open(a.src).read(); n = s.count(A)
if n != 1: sys.exit(f'anchor x{n}')
if a.check: print('check ok'); sys.exit(0)
if not a.o: sys.exit('need -o')
if os.path.realpath(a.o) == MAIN: sys.exit('refusing to write main')
open(a.o, 'w').write(s.replace(A, V[a.variant])); print('wrote', a.o)
