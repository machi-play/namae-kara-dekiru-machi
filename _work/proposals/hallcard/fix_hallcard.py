#!/usr/bin/env python3
"""The city hall's card, second sentence (the user's choice): nobody rests by the fountain.
  python3 fix_hallcard.py --src IN.html -o OUT.html   |   --check
"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); t = open(a.src, encoding='utf8').read()
x = '前庭の噴水のまわりでは、待ち合わせの人がひと休みしています。'
if t.count(x) != 1: sys.exit('anchor x%d' % t.count(x))
t = t.replace(x, '前庭の噴水は、待ち合わせの目じるしになっています。')
if a.check: print('ok')
else:
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refused')
    open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)
