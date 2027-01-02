#!/usr/bin/env python3
"""[toriicard] 鳥居のカード: 「丘の鳥居」→「鳥居」 (the torii also stands in towns without a hill). The two places in the app: the landmark's name and its card's title.
usage: fix_toriicard.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
if t.count('丘の鳥居') != 2:
    sys.exit('anchor x%d: 丘の鳥居' % t.count('丘の鳥居'))
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t.replace('丘の鳥居', '鳥居'))
