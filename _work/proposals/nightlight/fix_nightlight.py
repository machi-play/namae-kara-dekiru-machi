#!/usr/bin/env python3
"""[nightlight] the night town a little brighter (the user: 「夜の街自体もう少し明るくする案」). Only the night's own light changes: the sky light's
strength and its ground colour, the moon's strength, and the exposure. Lamps, windows, glows and the sky are untouched.
  --variant 1  a little:  sky light .85 -> 1.05, ground #2a3a5a -> #34466c, moon 1.9 -> 2.05
  --variant 2  more:      sky light 1.25, ground #3d5180, moon 2.2, exposure 1.0 -> 1.04
  --variant 3  most:      sky light 1.45, ground #475d92, moon 2.35, exposure 1.08
usage: fix_nightlight.py (--check | -o OUT) --src IN [--variant N]   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--variant', type=int, choices=[1, 2, 3], default=1)
a = ap.parse_args()
hi, gnd, si, ex = {1: ('1.05', '#34466c', '2.05', '1.0'), 2: ('1.25', '#3d5180', '2.2', '1.04'), 3: ('1.45', '#475d92', '2.35', '1.08')}[a.variant]
EDITS = [("'夜':{gnd:'#2a3a5a',sk:'#8aa4ec',hi:.85,sun:'#a9bcff',si:1.9,", "'夜':/* [nightlight] brighter */{gnd:'%s',sk:'#8aa4ec',hi:%s,sun:'#a9bcff',si:%s," % (gnd, hi, si)),
         ("renderer.toneMappingExposure=night?1.0:T.time==='夕方'?1.1:1.18;", "renderer.toneMappingExposure=night?%s:T.time==='夕方'?1.1:1.18;" % ex)]
t = open(a.src, encoding='utf-8').read()
for old, new in EDITS:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
for old, new in EDITS:
    if old != new:
        t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
