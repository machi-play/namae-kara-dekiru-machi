#!/usr/bin/env python3
"""[stadcard] the stadium's night line: no game is on (nobody is in the stadium), so at night it is the stadium after the game, its lights still on for a while
(the user's 案3), not the start of a night game.
usage: fix_stadcard.py --src IN -o OUT | --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
TOWN = '/home/user/name-town'
OLD = "['lit','照明塔に灯りがともって、いよいよナイターのはじまりです。']"
NEW = "['lit','試合のあとのスタジアム。照明が消えるまで、もう少しだけ明るいままです。']"


def apply(t):
    if t.count(OLD) != 1:
        sys.exit('anchor x%d' % t.count(OLD))
    return t.replace(OLD, NEW)


p = argparse.ArgumentParser()
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if a.check:
    apply(t)
    print('check ok')
    sys.exit()
o = os.path.realpath(a.o or '')
if not a.o or o == TOWN or o.startswith(TOWN + os.sep):
    sys.exit('refusing: give -o, never under ' + TOWN)
open(o, 'w', encoding='utf8').write(apply(t))
print('wrote', o)
