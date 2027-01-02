#!/usr/bin/env python3
"""Rename the snow element's label: 雪のふる冬 -> 雪がふる日 (as on the OG image)."""
import argparse, os, sys
OLD, NEW, N = '雪のふる冬', '雪がふる日', 4
p = argparse.ArgumentParser()
p.add_argument('--src', default=os.path.join(os.path.dirname(__file__), '../../../index.html'))
p.add_argument('-o'); p.add_argument('--check', action='store_true')
a = p.parse_args()
s = open(a.src, encoding='utf8').read()
if s.count(OLD) != N or NEW in s:
    sys.exit('anchor count %d (want %d), new present: %s' % (s.count(OLD), N, NEW in s))
if a.check:
    print('ok'); sys.exit(0)
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('need -o outside /home/user/name-town')
open(a.o, 'w', encoding='utf8').write(s.replace(OLD, NEW))
print('ok')
