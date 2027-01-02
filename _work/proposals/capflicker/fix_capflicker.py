#!/usr/bin/env python3
"""[capflicker] the end of a stair notch's back wall beside a lower plot (the short "pier" with a cap stone beside a door flight).

Where a house's door flight climbs a retaining wall in its stone notch and the next plot along the street is lower ([lookoutway],
later_list 283, lo(s)), main stops the notch's back wall (stone, w .325-.37 from the cell's middle less NOTD) and its coping
(w .298-.375, ty-.03 to ty+.01) both 2.5 mm inside the cell's edge:
  1. 「なぜかちらつき」: their two end faces lie in one plane (distance 0, same facing) where they overlap (the coping's lower 2 cm
     against the wall's top), so the stone and the darker coping take turns there as the view moves;
  2. 「ここが治っていない」: the plot's turf lip (.05 thick, its outer face 3 cm past the edge, its top 1.4 cm under the coping's)
     runs on past the wall's end, so the coping's end stands as a small box beside the lip with the lip's end showing behind it.
Fix: the wall and its coping run on to the lip's outer line, the wall 2.5 mm past it and the coping 2.5 mm past the wall (as it
overhangs the wall's face), so the wall's end lies in line with the bank's edge, the lip runs into the wall's back under the coping
and no two end faces share a plane. Only where the lower plot's ground is there for the wall's foot (not lower than the street);
otherwise the wall stops 5 mm inside the edge under its coping's 2.5 mm (fixes 1 only).

On a build that has landing/fix_wallcap.py's first edit (its 5 mm / 2.5 mm stop) that text is replaced the same way.
usage: fix_capflicker.py [--check] [--src IN] [-o OUT]   (default src: /home/user/name-town/index.html)
The anchor must match exactly once or nothing is written; never writes under /home/user/name-town."""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
OLD = ("/* [lookoutway] (later_list 283) a notch's wall beside a lower plot: its face and coping stop 2.5 mm inside the cell's edge instead of running on over that plot */"
       ",e0=on(-1,NB)?-.0025:lo(-1)?-.0025:.003,e1=on(1,NB)?.0025:lo(1)?-.0025:.003,f0=on(-1,NB)?.0025:lo(-1)?-.0025:.006,f1=on(1,NB)?-.0025:lo(1)?-.0025:.006")
WC1 = ("/* [lookoutway] (later_list 283) a notch's wall beside a lower plot: its coping stops 2.5 mm inside the cell's edge and its face 5 mm, instead of running on over that plot"
       " (the coping overhangs the wall's end as it does its face, so the two ends never lie in one plane) */"
       ",e0=on(-1,NB)?-.0025:lo(-1)?-.005:.003,e1=on(1,NB)?.0025:lo(1)?-.005:.003,f0=on(-1,NB)?.0025:lo(-1)?-.0025:.006,f1=on(1,NB)?-.0025:lo(1)?-.0025:.006")
NEW = ("/* [lookoutway] (later_list 283) a notch's wall beside a lower plot: [capflicker] it runs on to the outer line of the plot's turf lip (3 cm past the edge), the wall 2.5 mm past it"
       " and its coping 2.5 mm past the wall's end (as it overhangs the wall's face), so the lip runs into the wall's back under the coping and no two ends lie in one plane;"
       " where the lower plot is lower than the street (no ground for the wall's foot) the coping stops 2.5 mm inside the edge and the wall 5 mm */"
       ",fl=s=>topY(C[c.i+(a?0:s)][c.j+(a?s:0)])>=tn-.03,e0=on(-1,NB)?-.0025:lo(-1)?(fl(-1)?.0325:-.005):.003,e1=on(1,NB)?.0025:lo(1)?(fl(1)?.0325:-.005):.003"
       ",f0=on(-1,NB)?.0025:lo(-1)?(fl(-1)?.035:-.0025):.006,f1=on(1,NB)?-.0025:lo(1)?(fl(1)?.035:-.0025):.006")


def apply(t):
    n, w, m = t.count(OLD), t.count(WC1), t.count(NEW)
    if n + w == 1 and m == 0:
        return t.replace(OLD if n else WC1, NEW), True
    if n + w == 0 and m == 1:
        return t, False
    sys.exit('anchor: main x%d, fix_wallcap x%d, new x%d' % (n, w, m))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf8').read()
    r, ch = apply(t)
    if a.check:
        print('check ok' + ('' if ch else ' (already applied: nothing to change)'))
        sys.exit()
    if not a.o or os.path.realpath(a.o).startswith('/home/user/name-town/'):
        sys.exit('refusing: give -o, never under /home/user/name-town')
    open(a.o, 'w', encoding='utf8').write(r)
    print('wrote', a.o, '' if ch else '(already applied: unchanged)')
