#!/usr/bin/env python3
"""洗濯物は夕方・夜には取りこむ: the only washing in the town hangs on the 物干し of a house's yard (lot 'shed', the yard use of a lot
beside a house). It was out at any hour but winter; now it hangs only in the morning and by day. At dusk and at night (lit) the posts,
feet and poles stay and the poles are bare (the yard's card, 物干し, has no lines about the washing).
The washing is the last thing the yard draws from its own random stream, so skipping it changes nothing else in the town.
Applies to main (merge48, which already has 物干し案1 in it) and to the main before it, with or without 案1; every replacement keeps the file's line count.
usage: fix_laundry.py --check [--src IN] | [--src IN] -o OUT   (never writes into /home/user/name-town/)"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'
MAIN_DIR = os.path.dirname(MAIN)

R = [
    ("with a little washing out in soft colours (none in winter);",
     "with a little washing out in soft colours (none in winter; none at dusk or at night either, as it is taken in during the afternoon);"),
    ("if(!winter){const L=['#ffffff','#f6e7a8'", "if(!winter&&!lit){const L=['#ffffff','#f6e7a8'"),
]


def apply(t):
    for a, b in R:
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, a[:90]))
        t = t.replace(a, b)
    return t


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf-8').read()
    if a.check:
        u = apply(t)
        assert u.count('\n') == t.count('\n')
        print('check ok')
        return
    if not a.o:
        sys.exit('give -o OUT')
    o = os.path.realpath(a.o)
    if os.path.commonpath([o, os.path.realpath(MAIN_DIR)]) == os.path.realpath(MAIN_DIR):
        sys.exit('refusing: never write into ' + MAIN_DIR)
    open(o, 'w', encoding='utf-8').write(apply(t))
    print('wrote', o)


if __name__ == '__main__':
    main()
