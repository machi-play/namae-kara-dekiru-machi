#!/usr/bin/env python3
"""[houseflush] a house above its own door flight stands with its front in the notch wall's line.
Body: a house stands in the middle of its plot, its front wall 30 to 37 cm from the middle, a plinth 2.5 cm out all round. Where its door
opens onto a landing at the top of its own flight (the stair notch: wall face 37 cm from the middle, coping to 37.5), the plinth and the
coping's edge made a ledge in front of the house wall along the flight and the landing (house wall to coping edge: 0.5 to 7.5 cm).
After, for such a house (not a block of flats, which is a model as wide as its plot): it moves toward the street until its front wall stands
1 mm beyond the coping's edge (37.6 cm from the middle; it moves 0.6 to 7.6 cm, its back garden gains as much); the plinth does not stand
out on that side (its face is the wall's). House wall, plinth and coping read as one face down to the steps; nothing lies in front of the
wall. Everything drawn with the house moves with it (door, windows, roof, lamp, letterbox, chimney, the place people come out). The landing
and the flight keep their street edge, so the landing is as deep as the flight is wide: 16.5 cm from the house wall to its edge (it was
17.1 to 24.1 cm, by the house's depth); its slab still runs back to the lawn's edge, inside the house's base. The coping is no longer
nudged out for such a house's plinth.
Applies on the body with endrail, notchalign and endflush; before or after fix_endstone.py and fix_bandend.py.
usage: fix_houseflush.py --src IN (--check | -o OUT)   (never writes under /home/user/name-town)"""
import argparse, os, sys

EDITS = [
    ("function building(o,c,x0,ty,z0){{/* a flight of steps right at the front door",
     "function building(o,c,x0,ty,z0){/* [houseflush] HF: the door's side of a house whose door opens onto the landing of its own flight: the house stands forward, its front wall 1 mm beyond the notch wall's coping (.376 from the plot's middle) */"
     "const HF=!o.apt&&landDoor(c)?doorOf(c):null;if(HF){const s=.376-(HF[0]?o.a:o.b);x0+=HF[0]*s;z0+=HF[1]*s}{/* a flight of steps right at the front door"),
    ("box(w+.05,.06,d+.05,x0,ty,z0,stone);",
     "box(w+.05-(HF?Math.abs(HF[0])*.025:0),.06,d+.05-(HF?Math.abs(HF[1])*.025:0),x0-(HF?HF[0]*.0125:0),ty,z0-(HF?HF[1]*.0125:0),stone)/* [houseflush] no plinth standing out on the flight's side */;"),
    ("if(Math.abs(co-ph)<.004)co=ph+.004}return co}",
     "if(Math.abs(co-ph)<.004&&!(!o.apt&&landDoor(c)&&dr[0]===a&&dr[1]===b)/* [houseflush] such a house's front stands 1 mm beyond the coping */)co=ph+.004}return co}"),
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
