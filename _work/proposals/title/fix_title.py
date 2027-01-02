#!/usr/bin/env python3
"""[title] The page's title (browser tab, bookmarks, link cards) becomes the service's full name,
as the opening screen already shows it: 名前からできる、世界に一つのまち. Run after icon6.
Usage: fix_title.py --src IN (--check | -o OUT)"""
import argparse, os, sys
A = '<title>名前からできるまち</title>'
B = '<title>名前からできる、世界に一つのまち</title>'
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True)
    p.add_argument('--check', action='store_true'); p.add_argument('-o')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    if t.count(A) != 1: sys.exit('anchor x%d' % t.count(A))
    if a.check: print('ok'); return
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refuse')
    open(a.o, 'w', encoding='utf-8').write(t.replace(A, B)); print('ok')
main()
