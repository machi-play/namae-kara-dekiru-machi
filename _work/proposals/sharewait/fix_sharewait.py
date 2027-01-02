#!/usr/bin/env python3
"""The 「まちを送る」 button looks faint until the town stands. It was already disabled while the town is being made, but looked the same as an active one.
usage: fix_sharewait.py --src IN (--check | -o OUT)"""
import argparse, os, sys
A = '#keep:disabled~#s6b{opacity:.45;pointer-events:none}'
B = '#s6b:disabled/* [sharewait] until the town stands */{opacity:.45;cursor:default}' + A
p = argparse.ArgumentParser()
p.add_argument('--src', required=True); p.add_argument('-o'); p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if t.count(A) != 1 or '[sharewait]' in t:
    sys.exit('anchor x%d or already applied' % t.count(A))
if a.check:
    print('ok'); sys.exit(0)
if not a.o or os.path.realpath(a.o).startswith('/home/user/name-town'):
    sys.exit('need -o outside /home/user/name-town')
open(a.o, 'w', encoding='utf8').write(t.replace(A, B)); print('wrote', a.o)
