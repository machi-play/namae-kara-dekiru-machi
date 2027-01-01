#!/usr/bin/env python3
"""[swinghigh] The park's card said the swing sways even when nobody is there. With fix_swinghigh.py the landmark
park's swing hangs still at night, so the sentence now speaks of the daytime only.
Usage: fix_swingcard.py --src IN (--check | -o OUT)"""
import argparse, os, sys
A = "'だれもいないときでも、ブランコはゆらゆらとゆれています。'"
B = "'昼のあいだは、だれもいないときでも、ブランコがゆらゆらとゆれています。'"
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True)
    p.add_argument('--check', action='store_true'); p.add_argument('-o')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    if t.count(A) != 1: sys.exit('anchor x%d' % t.count(A))
    if a.check: print('ok'); return
    if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('give -o outside the main folder')
    open(a.o, 'w', encoding='utf-8').write(t.replace(A, B)); print('ok')
main()
