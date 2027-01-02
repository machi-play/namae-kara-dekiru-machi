#!/usr/bin/env python3
"""[endflush] the notch wall's coping ends in line with the coping's corner at the strip's end.
Body: at the end of a stair notch beside a plot at this height with a street wall, the coping turns the corner over the stone return: a band
from 0.5 cm before the return to 2.7 cm past the plot's edge (onto the next lawn, as every coping lies 2.7 cm back on its lawn). The notch
wall's own coping, which that band starts from, ended 0.6 cm past the plot's edge: seen from above its end stood 2.1 cm short of the band's
edge, a jog in the outline of the stone top at the lawn's corner.
After: there the notch wall's coping runs on to the band's edge (2.7 cm past the plot's edge), so the two make one square corner: the ends in
one plane, the same top (they are the same height already), butted, not overlapping.
Under a door landing's closed end (the landing runs on to 1.5 mm past the plot's edge, over the corner) the coping's strip behind the landing
ended 0.45 cm past the landing's end: it now ends 0.7 mm inside the landing's end plane (not in it: two faces of different stone would
lie in one plane), so landing and strip end together.
Both ends of a notch. Applies before or after landing2/fix_landing2.py (either fill).
usage: fix_endflush.py --src IN (--check | -o OUT)   (never writes under /home/user/name-town)"""
import argparse, os, sys

EDITS = [
    ("f0=on(-1,NB)?.0025:lo(-1)?(fl(-1)?.005:-.0025):.006",
     "/* [endflush] kq: how far a notch wall's coping runs past the plot's edge at end s where a stone return stands (the next plot at full height, not carrying the notch on): under a door landing's closed end"
     " to 0.7 mm inside the landing's end; beside a plot at this height with a street wall to the edge of the coping's corner over the return (2.7 cm), so the two end in one plane; else as any wall's (6 mm) */"
     "kq=s=>{const m=C[c.i+(a?0:s)]?.[c.j+(a?s:0)],Z=stairAt(c,a,b);if(!NB||!endFace(m,a,b,tn+pvAt(n,a,b)))return .006;"
     "if(Z&&Z.mid&&topY(m)>=ty-.005&&(F=>F.sg===s&&Math.abs(F.uF)>.46)(flight(c,a,b,Z)))return .0008;return wallAt(m,a,b)&&Math.abs(topY(m)-ty)<.005?.027:.006},"
     "f0=on(-1,NB)?.0025:lo(-1)?(fl(-1)?.005:-.0025):kq(-1)"),
    ("f1=on(1,NB)?-.0025:lo(1)?(fl(1)?.005:-.0025):.006", "f1=on(1,NB)?-.0025:lo(1)?(fl(1)?.005:-.0025):kq(1)"),
]


def apply(t):
    for a, b in EDITS:
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, a[:70]))
        t = t.replace(a, b)
    return t


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--src', required=True)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = apply(open(a.src, encoding='utf8').read())
    if a.check:
        print('ok')
        sys.exit()
    if not a.o:
        sys.exit('give -o OUT')
    o = os.path.realpath(a.o)
    if o == '/home/user/name-town' or o.startswith('/home/user/name-town/'):
        sys.exit('refusing: never write under /home/user/name-town')
    open(o, 'w', encoding='utf8').write(t)
    print('wrote', o)
