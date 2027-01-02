#!/usr/bin/env python3
"""[endstone] no strip of coping behind a door landing's closed end.
Body (with endrail): where ground at this plot's height or higher closes a house door's landing, the landing runs on to that ground. Behind
it the notch wall's coping still ran the whole length: from the house's corner to the landing's end a grey strip 3.4 cm wide showed between
the landing's back and the lawn, ending at the next plot with nothing carrying it on.
After, at such a closed end (endrail's condition): the coping stops 3 mm inside the plinth's corner; the landing's back stands 1 mm inside
the lawn's edge (it stood 2 mm off it, behind the coping), so lawn and landing meet. Kept: beside a notch that carries on and over a lower
plot (the coping runs on there).
Applies on the body with endrail, notchalign and endflush. Not together with landing2/fix_landing2.py (the same two places).
usage: fix_endstone.py --src IN (--check | -o OUT)   (never writes under /home/user/name-town)"""
import argparse, os, sys

EDITS = [
    ("(cut?[[-.5-f0,cut[0]],[cut[1],.5+f1]]:[[-.5-f0,.5+f1]])",
     "(cut?[[-.5-f0,cut[0]],[cut[1],.5+f1]]:/* [endstone] hc: behind a house door's landing whose end is closed by ground no lower than this plot's, the coping stops 3 mm inside the plinth's corner (hc: its place along the wall; 0: the coping runs the whole length):"
     " no grey strip between the landing's back and the lawn from there to the landing's end */(hc=>hc>0?[[-.5-f0,hc]]:hc<0?[[hc,.5+f1]]:[[-.5-f0,.5+f1]])((Z=>{if(!NB||!Z||!Z.mid||c.o?.k!=='b')return 0;"
     "const F=flight(c,a,b,Z),m=C[c.i+(a?0:F.sg)]?.[c.j+(a?F.sg:0)];return Math.abs(F.uF)>.46&&endFace(m,a,b,tn+pvAt(n,a,b))&&topY(m)>=ty-.005?F.sg*((b?c.o.a:c.o.b)+.022):0})(stairAt(c,a,b))))"),
    ("const lw=.495-(.5-NB)-.004,lc=(.495+.5-NB)/2,",
     "const lw=.495-(.5-NB)-.001,lc=(.495+.5-NB)/2-.0015,/* [endstone] the landing's back 1 mm inside the lawn's edge (it stood 2 mm off it, behind the coping), so the two meet where no coping lies behind it */"),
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
