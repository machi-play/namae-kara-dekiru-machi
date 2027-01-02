#!/usr/bin/env python3
"""[endstone] no strip of coping behind a door landing's closed end.
Body (with endrail): where ground at this plot's height or higher closes a house door's landing, the landing runs on to that ground. Behind
it the notch wall's coping still ran the whole length: from the house's corner to the landing's end a grey strip 3.4 cm wide showed between
the landing's back and the lawn, ending at the next plot with nothing carrying it on.
After, at such a closed end (endrail's condition): the coping stops 3 mm inside the plinth's corner. Past the house's corner the landing is
only as deep as from the notch wall's line (1 mm beyond its coping's face, 37.6 cm from the plot's middle: where fix_houseflush.py stands the
house's front) to its street edge, 16.5 cm; the lawn comes forward to that line (a slab of the plot's turf level with the lawn, over the
wall's top; 1 mm higher over the stone return's top, which it covers). In plan the landing's back is one straight line from the door's wall to the landing's end. In front of
the house the slab still runs back to 1 mm inside the lawn's edge (it stood 2 mm off it, behind the coping), to 2 mm inside the house's
side. Kept: beside a notch that carries on and over a lower plot (the coping runs on there, the landing as it was).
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
    ("box(tx?ll:lw+.048,H+(SR.zp?.012:.004),tz?ll:lw+.048,x0+a*(lc+.024)+tx*lm,tn,z0+b*(lc+.024)+tz*lm,'#cfc6b6')",
     "{/* [endstone] LB: a piece of the landing from u0 to u1 along the wall, its back at v0. Closed by ground no lower than this plot's beside a house (hs: 2 mm inside the house's side), the landing past the house's corner"
     " is only as deep as from the notch wall's line (1 mm beyond its coping's face) to the street edge, and the plot's turf comes forward to that line, level with the lawn (over the wall's top; 1 mm over the stone return's top at the strip's end, which it covers) */"
     "const v1=lc+lw/2+.048,LB=(u0,u1,v0)=>box(tx?Math.abs(u1-u0):v1-v0,H+(SR.zp?.012:.004),tz?Math.abs(u1-u0):v1-v0,x0+a*(v0+v1)/2+tx*(u0+u1)/2,tn,z0+b*(v0+v1)/2+tz*(u0+u1)/2,'#cfc6b6'),"
     "hs=Math.abs(ue)>.5&&c.o?.k==='b'?sg*((b?c.o.a:c.o.b)-.002):0,vb=.546-NB;"
     "if(hs){LB(uTop+.0012*sg,hs,lc-lw/2);LB(hs,ue,vb);const w1=vb+.001,G=(g0,g1,w0,h)=>box(tx?Math.abs(g1-g0):w1-w0,h,tz?Math.abs(g1-g0):w1-w0,x0+a*(w0+w1)/2+tx*(g0+g1)/2,ty-.02,z0+b*(w0+w1)/2+tz*(g0+g1)/2,capTone(c,capC(c)),GO(c));"
     "G(hs+.024*sg,.47*sg,.5-NB,.02);G(.47*sg,.5*sg,.499-NB,.021)}"
     "else LB(uTop+.0012*sg,ue,lc-lw/2)}"),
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
