#!/usr/bin/env python3
"""「まちを送る」: no green tag that repeats a character's tag.

  python3 fix_sharedupchip.py --src IN --check     verify that the anchor occurs exactly once (prints ok)
  python3 fix_sharedupchip.py --src IN -o OUT      write the patched app

The picture's card fills a row of fewer than three tags with green ones (s6More: the town's landmarks and sky/land features
from the app's collection, the symbol, the town's flower). A green one was left out only when a character's tag had exactly the
same wording, so 斗「北斗七星の夜空」 stood beside a green 「北斗七星」, and 烈「夏祭りの花火」 beside 「花火」. Now it is left out when a
character's tag on the same card CONTAINS its wording, and the symbol does not take the free place (it stands in the card's own
「シンボル」 row, so 病院 would be there twice instead); another feature or the town's flower may.
Only the share picture's tag row changes; the app's own cards and labels are untouched.

Independent of the other share scripts (its anchor is in s6More, which they do not touch); any order.
The anchor must occur exactly once in IN. It refuses to write under /home/user/name-town.
"""
import argparse, os, sys

FORBIDDEN = '/home/user/name-town'

A_SAME = ".filter(x=>x&&!S.ks.some(q=>q.lab===x));"
B_SAME = ("].filter(x=>x),/* [sharedupchip] not what a character's tag already says */m=n.filter(x=>!S.ks.some(q=>q.lab.includes(x)));")
A_LIST = "...n.filter(x=>!sym.includes(x)),...n.filter(x=>sym.includes(x)),"
B_LIST = "...m.filter(x=>!sym.includes(x)),.../* nor the symbol in its place */(m.length<n.length?[]:m.filter(x=>sym.includes(x))),"


def rep(t, a, b):
    if t.count(a) != 1:
        sys.exit('anchor occurs %d times: %s' % (t.count(a), a[:70]))
    return t.replace(a, b)


def patch(t):
    return rep(rep(t, ']' + A_SAME, B_SAME), A_LIST, B_LIST)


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
