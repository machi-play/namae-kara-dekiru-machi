#!/usr/bin/env python3
"""「まちを送る」: a night sky whose only feature is the Big Dipper also gets the moon.

  python3 fix_dippermoon.py --src IN --check     verify that every anchor occurs exactly once (prints ok)
  python3 fix_dippermoon.py --src IN -o OUT      write the patched app

A night with the Dipper, the comet or 満天の星 has no clouds in the picture (in a snow town they covered the stars).
After fix_sharesky.py the moon is left out when the sky draws another feature and the name does not bring the moon, so 斗 alone
has the seven stars and nothing else. Here the Dipper no longer counts as such a feature: a Dipper town has the moon unless the
sky also has 満天の星 (fx stars: the Milky Way and the shooting star), the comet or the fireworks. The moon is the picture's usual
one (the town's own phase, cut as the app cuts it), at its usual place beside the Dipper: on the left, at (104, 306). The Dipper
does not move.

IN must already have fix_sharesky.py. fix_sharefire.py may come before or after this script.
Every anchor must occur exactly once in IN. It refuses to write under /home/user/name-town.
"""
import argparse, os, sys

FORBIDDEN = '/home/user/name-town'

A_COND = "&&!cv.has('comet')&&!dip),"
A_NOTE = "no comet, no Dipper) */moon="


def rep(t, a, b):
    if t.count(a) != 1:
        sys.exit('anchor occurs %d times: %s' % (t.count(a), a[:70]))
    return t.replace(a, b)


def patch(t):
    t = rep(t, A_COND, "&&!cv.has('comet')),")
    t = rep(t, "cls=fx.has('nocloud')?[]:", "cls=fx.has('nocloud')||/* [dippermoon] clouds would cover the Dipper, the comet, the shooting star */T.time==='夜'&&(cv.has('dipper')||cv.has('comet')||fx.has('stars'))?[]:")
    return rep(t, A_NOTE, "no comet; [dippermoon] the Dipper alone keeps the moon) */moon=")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--check', action='store_true')
    g.add_argument('-o')
    a = ap.parse_args()
    t = patch(open(a.src, encoding='utf-8').read())
    if a.check:
        print('ok')
        return
    if os.path.realpath(a.o).startswith(FORBIDDEN):
        sys.exit('refusing to write under ' + FORBIDDEN)
    open(a.o, 'w', encoding='utf-8').write(t)
    print('wrote', a.o)


main()
