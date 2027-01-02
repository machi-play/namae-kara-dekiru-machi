#!/usr/bin/env python3
"""[notchalign] a door flight's street face in the line of the retaining walls.
Body: the flight of steps and the landing outside a house door (and an apartment's) show their street face 0.7 cm inside the plot's edge,
while every retaining wall beside them (the next plot's, the mountain foot's, the stone return at the strip's end) stands 4 cm beyond that
edge: a 4.7 cm jog at the joint, the wall's end face and a bit of its coping showing.
The wall cannot be set back to the flight's face: it stands in front of the plot's own earth face (the plot's edge), which would then come
through it, on every plot along the street. So the flight comes out to the walls instead: steps and landing 4.8 cm wider toward the street
(their face 1 mm proud of the walls' face, on the paving as the walls are), the handrail and its posts moved out with it. One plane from the flight to
the next wall.
Applies before or after fix_endrail.py and after landing2/fix_landing2.py (either fill; there the fill blocks in the wall's line then stand
flush with the landing, the set-back block between two flights stays 5 cm behind it).
usage: fix_notchalign.py --src IN (--check | -o OUT)   (never writes under /home/user/name-town)"""
import argparse, os, sys

EDITS = [
    ("box(tx?st+.002:.13+(SR.mid?.023:0),(k+1)*H/ns+.01+(LU&&k===ns-1?.004:0),tz?st+.002:.13+(SR.mid?.023:0),ox+tx*u+(SR.mid?a*.0115:0),tn-.01,oz+tz*u+(SR.mid?b*.0115:0),'#cfc6b6')",
     "box(tx?st+.002:.13+(SR.mid?.071:0),(k+1)*H/ns+.01+(LU&&k===ns-1?.004:0),tz?st+.002:.13+(SR.mid?.071:0),ox+tx*u+(SR.mid?a*.0355:0),tn-.01,oz+tz*u+(SR.mid?b*.0355:0),'#cfc6b6')"
     "/* [notchalign] a door flight reaches out to the retaining walls' face (4 cm beyond the plot's edge; 1 mm proud of it, so where the landing runs on over a wall's end the two faces do not lie in one plane), so flight, landing and the next wall read as one face to the street */"),
    ("box(tx?ll:lw,H+(SR.zp?.012:.004),tz?ll:lw,x0+a*lc+tx*lm,tn,z0+b*lc+tz*lm,'#cfc6b6');",
     "box(tx?ll:lw+.048,H+(SR.zp?.012:.004),tz?ll:lw+.048,x0+a*(lc+.024)+tx*lm,tn,z0+b*(lc+.024)+tz*lm,'#cfc6b6')/* [notchalign] the landing too: 4.8 cm wider toward the street */;"),
    ("wR=.48,wI=.5-NB+.012,", "wR=.527/* [notchalign] the rail moves out with the landing's edge */,wI=.5-NB+.012,"),
    ("hx=x0+a*.48,hz=z0+b*.48", "hx=x0+a*(SR.mid?.527:.48),hz=z0+b*(SR.mid?.527:.48)"),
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
