#!/usr/bin/env python3
"""[merge49] lighthouse card, first line: 「岬のはしに立つ、白い石づくりの灯台。」 -> 「岬のはしに立つ、赤と白の灯台です。」 (user decision 12/24, cardaudit #1).
Text only, exact once. usage: fix_lhcard.py --check [--src IN] | [--src IN] -o OUT   (never writes under /home/user/name-town)"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
OLD, NEW = '岬のはしに立つ、白い石づくりの灯台。', '岬のはしに立つ、赤と白の灯台です。'
ap = argparse.ArgumentParser(); ap.add_argument('--src', default=MAIN); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
if t.count(OLD) != 1: sys.exit('anchor x%d' % t.count(OLD))
if a.check: print('check ok'); sys.exit(0)
if not a.o: sys.exit('-o required')
if os.path.realpath(a.o).startswith('/home/user/name-town' + os.sep): sys.exit('refusing to write under /home/user/name-town')
open(a.o, 'w', encoding='utf-8').write(t.replace(OLD, NEW)); print('wrote', a.o)
