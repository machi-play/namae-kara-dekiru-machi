#!/usr/bin/env python3
"""[endrail] no railing across a door landing's end where that end is closed.
Body: the landing outside a house door (and an apartment's) is railed toward the street, and at its far end the rail turns back to the wall
(a post at the corner, a short rail across the landing's end, a post at the wall), wherever that end is.
After: where the landing runs to the strip's end and the ground beside it stands at full height there (a stone return: the next plot does not
carry the notch on) at least as high as the house's own ground, the end is closed (the landing's top is only its 6 cm sill step above that
ground, or stands against a higher wall): the short rail across the end and its post at the wall are left out; the rail toward the street ends
at its corner post as before. Kept: an end over a drop (a lower plot, the next plot's notch carrying on, a flight that climbs back past the
door and ends mid-strip).
Applies before or after landing2/fix_landing2.py (either fill) and fix_notchalign.py: with landing2 a door's landing ends at the house's
corner, not at the strip's end, so its turned-back rail stays.
usage: fix_endrail.py --src IN (--check | -o OUT)   (never writes under /home/user/name-town)"""
import argparse, os, sys

EDITS = [
    ("pts=[P(uA,wR),P(uB,wR),P(uB,wI)];rl(pts[0],pts[1]);rl(pts[1],pts[2]);",
     "eM=C[c.i+tx*sg]?.[c.j+tz*sg],/* [endrail] cl: the landing's end is closed: it runs to the strip's end (uF there), against ground at full height (a stone return) no lower than this plot's."
     " No rail across that end, no post at the wall */cl=Math.abs(uF)>.46&&endFace(eM,a,b,tn)&&topY(eM)>=ty-.005,"
     "pts=[P(uA,wR),P(uB,wR)].concat(cl?[]:[P(uB,wI)]);rl(pts[0],pts[1]);if(!cl)rl(pts[1],pts[2]);"),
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
