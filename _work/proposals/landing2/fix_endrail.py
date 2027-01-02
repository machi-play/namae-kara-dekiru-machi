#!/usr/bin/env python3
"""[endrail] a door landing whose end is closed by high ground runs on to that ground; no railing across that end.
Body: the landing outside a house door (and an apartment's) stops 3 cm short of the strip's end where a stone return stands there (the next
plot at full height, not carrying the notch on): from above a grey band (the return's top, the coping's corner over it) lies 5 to 6 cm below
the landing's top, between the landing and the next ground. The rail turns back to the wall at the landing's far end wherever that end is.
After, where the end is closed (cl: the landing runs to the strip's end, and the ground beside it is a stone return's, no lower than this
plot's own: a level neighbour, a higher block, the mountain's foot):
  - the landing itself runs on 3.15 cm, to 1.5 mm past the plot's edge (into the next block, as walls run on), over the return and the
    coping's corner: its top, colour and street face carry on to the high ground, no grey piece, no gap;
  - the coping's corner over the return stops at the plot's edge (under the landing; it ran 6 mm on, onto the next plot);
  - the rail toward the street runs on to a post 1.2 cm short of the landing's new end (3.45 cm further); no rail across the end, no post
    at the wall.
Unchanged: an end over a drop (a lower plot, the next plot's notch carrying on, a flight that climbs back past the door and ends mid-strip).
Applies before or after landing2/fix_landing2.py (either fill) and fix_notchalign.py: with landing2 a door's landing ends at the house's
corner, not at the strip's end, so it and its turned-back rail stay as they are there.
usage: fix_endrail.py --src IN (--check | -o OUT)   (never writes under /home/user/name-town)"""
import argparse, os, sys

EDITS = [
    ("?.47*sg:uF,ll=",
     "?(topY(C[c.i+tx*sg][c.j+tz*sg])>=ty-.005?.5015/* [endrail] closed by ground no lower than this plot's: the landing runs on over the stone return to 1.5 mm past the plot's edge, up to that ground */:.47)*sg:uF,ll="),
    ("K=(d0,d1,u0,u1)=>box(na?d1-d0:u1-u0,.04+2*ce,na?u1-u0:d1-d0,x0+(na?na*(d0+d1)/2:sg*(u0+u1)/2),ty-.03-ce,z0+(na?sg*(u0+u1)/2:nb*(d0+d1)/2),'#9d958a');",
     "kl=(Z=>!!Z&&!!Z.mid&&(Z=flight(c,na,nb,Z)).sg===sg&&Math.abs(Z.uF)>.46)(stairAt(c,na,nb))/* [endrail] a door landing runs on over this corner: the coping stops at the plot's edge, under it */,"
     "K=(d0,d1,u0,U1)=>{const u1=kl?Math.min(U1,.5):U1;box(na?d1-d0:u1-u0,.04+2*ce,na?u1-u0:d1-d0,x0+(na?na*(d0+d1)/2:sg*(u0+u1)/2),ty-.03-ce,z0+(na?sg*(u0+u1)/2:nb*(d0+d1)/2),'#9d958a')};"),
    ("pts=[P(uA,wR),P(uB,wR),P(uB,wI)];rl(pts[0],pts[1]);rl(pts[1],pts[2]);",
     "eM=C[c.i+tx*sg]?.[c.j+tz*sg],/* [endrail] cl: the landing's end is closed: it runs to the strip's end (uF there), against ground at full height (a stone return) no lower than this plot's."
     " The rail toward the street runs on with the landing to its end post; no rail across that end, no post at the wall */cl=Math.abs(uF)>.46&&endFace(eM,a,b,tn)&&topY(eM)>=ty-.005,"
     "pts=[P(uA,wR),P(cl?.4895*sg:uB,wR)].concat(cl?[]:[P(uB,wI)]);rl(pts[0],pts[1]);if(!cl)rl(pts[1],pts[2]);"),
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
