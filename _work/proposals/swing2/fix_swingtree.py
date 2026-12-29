#!/usr/bin/env python3
"""[swingtree] 公園: the swing set and the cherry trees overlap (QA item 2, later_list 354 「ブランコの枠が桜の木の冠を貫く」).

Now: the A-frame swing set stands on the back-right sand at x .36 (legs at x .12 and .60, top bar x .10-.62 at height .52); one tree stands on the same
sand at (.61, -.22), its crown (radius .19, from .2 to .58 up) round the bar's right end and leg, and the tree at (-.02, -.72) has its trunk .11 from the left legs.
A real park keeps a clear safety area round a swing, with no branches over it.

Fix (one variant): the swing set moves .06 to the right on its sand (x .42: legs at .18 and .66, the bar .16-.68, still on the sand and .12 inside the hedge);
the tree off the sand goes to the lawn strip in front of it, at (.55, -.04) on the lawn's height: its crown stays .16 clear of the nearest leg, 3 cm clear of
the lamp's globe at (.74, .14) and 5 cm clear of the bench on the paving, its trunk clear of the sand's edge (-.10) and the paving (x .45); the back tree's trunk is now .22 from the left legs and its crown .10
clear of the bar's end. Fixed numbers only: nothing is drawn from the town's random stream (a winter tree's shape is still chosen from its own place).

  python3 fix_swingtree.py --check [--src FILE]
  python3 fix_swingtree.py --variant 1 --src IN -o OUT      (OUT may not be inside /home/user/name-town/)
Composes with fix_swing2.py and with fix_callout.py (any order).
"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
R = [
    ('{const wx=.36,wz=-.5,H=.52,hw=.24;',
     '{/* [swingtree] .06 further along its sand toward the hedge, clear of the trees on either side (a swing keeps a clear area round it) */const wx=.42,wz=-.5,H=.52,hw=.24;'),
    ('ptree(-.7,.66,.46);ptree(-.02,-.72,.46);ptree(.61,-.22,.45,GS);ptree(.7,.66,.46,GS);',
     'ptree(-.7,.66,.46);ptree(-.02,-.72,.46);/* [swingtree] on the lawn in front of the swings\' sand, not over the swing set */ptree(.55,-.04,.45);ptree(.7,.66,.46,GS);'),
]


def apply(t):
    for a, b in R:
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %r' % (n, a[:70]))
        t = t.replace(a, b)
    return t


p = argparse.ArgumentParser()
p.add_argument('--variant', type=int, choices=[1])
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf-8').read()
if a.check:
    apply(t)
    print('check ok:', a.src)
    sys.exit()
if not a.variant:
    sys.exit('give --variant 1')
if not a.o:
    sys.exit('refusing: give -o OUT')
if os.path.realpath(a.o).startswith('/home/user/name-town/'):
    sys.exit('refusing: never write inside /home/user/name-town/')
open(a.o, 'w', encoding='utf-8').write(apply(t))
print('wrote', a.o, 'variant', a.variant)
