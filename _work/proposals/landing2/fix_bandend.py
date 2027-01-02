#!/usr/bin/env python3
"""[bandend] the next plot's coping stops at a door landing's closed end.
Body (with endrail and notchalign): a door landing closed by a plot at its own height runs on to 1.5 mm past the plot's edge, its street
face 1 mm proud of the walls' face. The next plot's street wall's coping ran 6 mm on into this plot, and the coping's corner over the stone
return lay under the landing with its face 4 mm beyond the landing's: together a band of coping 4 cm long showed on the landing's street
face beside the joint.
After: under a door landing's closed end the coping's corner is left out (all of it but that face was inside the landing), and the next
plot's coping ends in the landing's end plane (1.5 mm inside its own plot), butting it: the band stops at the joint.
Applies on the body with endrail, notchalign and endflush; before or after fix_endstone.py and fix_houseflush.py.
usage: fix_bandend.py --src IN (--check | -o OUT)   (never writes under /home/user/name-town)"""
import argparse, os, sys

EDITS = [
    ("/* [endrail] a door landing runs on over this corner: the coping stops at the plot's edge, under it */,K=(d0,d1,u0,U1)=>{const u1=kl?Math.min(U1,.5):U1;box(",
     "/* [endrail] [bandend] a door landing runs on over this corner: no coping's corner there (it lay inside the landing, but its street face stood 4 mm beyond the landing's) */,K=(d0,d1,u0,u1)=>{if(!kl)box("),
    ("if(!NB||!endFace(m,a,b,tn+pvAt(n,a,b)))return .006;",
     "if(!NB){/* [bandend] a street wall beside the closed end of the next plot's door landing (which runs on to 1.5 mm past that plot's edge) at this height: its coping ends in the landing's end plane, not 6 mm on across the landing's face */"
     "const Y=m&&stairAt(m,a,b),q=Y&&C[m.i+a]?.[m.j+b];return Y&&Y.mid&&q&&Math.abs(topY(m)-ty)<.005&&endFace(c,a,b,topY(q)+pvAt(q,a,b))&&(F=>F.sg===-s&&Math.abs(F.uF)>.46)(flight(m,a,b,Y))?-.0015:.006}"
     "if(!endFace(m,a,b,tn+pvAt(n,a,b)))return .006;"),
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
