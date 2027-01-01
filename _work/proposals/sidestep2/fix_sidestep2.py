#!/usr/bin/env python3
"""[sidestep2] 玄関の段の横: the far end of a wall flight's landing, beside a next plot at the same level (「ここの段差が気になる」, picture 510).
sidestep/fix_sidestep.py re-anchored on the current body (its first anchor was gone); the change itself is the same.

Body: the landing under a house door (6 cm proud of the lawn, up to the sill) ends 3 cm short of the stair notch's end (u .47). The 3 cm
left over is the notch's stone return, lower than the landing, with the copings turning the corner over it; so between the landing's end
and the next lawn the edge steps in and out: landing end, coping corner, low stone, coping, lawn.
After (a cheek wall, 袖壁): where the next plot along stands at this plot's height and the flight's landing ends at a stone return (a house's
or a block of flats' landing; not a footpath's, not one that climbs back past the door), the landing runs on to the strip's end (.5 mm
short of the cell's edge), so its side is one plain stone face from the notch's back wall to the street face, standing up from the next
lawn, which meets it in one straight line. The notch's back coping stops 3 mm inside the house's plinth's corner (the lawn meets the landing's back, which stands 1 mm inside the lawn's edge); the return under the landing is only a
3 mm plate over the next plot's side, its end in the plane of the next wall's end; the pieces that carried the next wall and the copings
over the return are not drawn there. The rails, the flight and every other landing are unchanged.
Also (both alternatives carry the same three edits; the body's, at either end of any house's notch):
  - a deep house's plinth (its face up to 2 cm beyond the notch wall's coping, 2.5 cm beyond the wall) hung over the notch beside the flight's
    foot: the coping's face now stands 4 mm beyond any plinth that reaches it (copeOut) and the wall's face follows 5 mm behind the coping's;
  - the coping's corner at a notch's end beside a plot at this height: the piece beside the next block's coping ended 2.1 cm beyond the
    set-back wall's coping's end (a jog on the next lawn); both now end in one plane, 6 mm into the next block.
An alternative to landing2/fix_landing2.py for the same end of the landing: whichever goes second stops at an anchor.
usage: fix_sidestep2.py --src IN (--check | -o OUT)   (never writes under /home/user/name-town)"""
import argparse, os, sys

EDITS = [
    # which end of a notch's landing runs on to the strip's end (the next plot level with this one)
    ("endFace=(m,na,nb,tn)=>{if(!m||isW(m)||topY(m)-tn<.05)return false;const q=notchOf(m);return !(q&&q[0]===na&&q[1]===nb&&Math.abs(q[2]-tn)<.05)};",
     "endFace=(m,na,nb,tn)=>{if(!m||isW(m)||topY(m)-tn<.05)return false;const q=notchOf(m);return !(q&&q[0]===na&&q[1]===nb&&Math.abs(q[2]-tn)<.05)},\n"
     "      /* [sidestep2] landEnd: the end (sg, else 0) of the strip on side a,b where the flight's landing runs on to the strip's end as a cheek wall (袖壁): its far end, where a stone return\n"
     "         meets a next plot at this plot's height (not a footpath's landing, nor one that climbs back past the door) */\n"
     "      landEnd=(c,a,b)=>{const Z=stairAt(c,a,b),n=C[c.i+a]?.[c.j+b];if(!Z?.mid||Z.zp||!n)return 0;const F=flight(c,a,b,Z),m=C[c.i+(a?0:F.sg)]?.[c.j+(a?F.sg:0)];return !F.far&&endFace(m,a,b,topY(n)+pvAt(n,a,b))&&Math.abs(topY(m)-topY(c))<.005?F.sg:0};"),
    # the return under such a landing: only out to the next wall's back; nothing of the next wall or the copings carried over it
    ("[-1,1].forEach(sg=>{const m=C[c.i+(na?0:sg)]?.[c.j+(na?sg:0)];if(!endFace(m,na,nb,tn))return;",
     "[-1,1].forEach(sg=>{const m=C[c.i+(na?0:sg)]?.[c.j+(na?sg:0)];if(!endFace(m,na,nb,tn))return;"
     "if(landEnd(c,na,nb)===sg){/* [sidestep2] the landing runs on over the return: only a 3 mm stone plate over the next plot's side is left, from the notch's back wall to the next wall's back, its end in the plane of that wall's end, so the next plot's soil never shows beside the landing's face */"
     "box(na?.165:.003,ty-.005-tn,na?.003:.165,x0+(na?na*.4125:sg*.4985),tn,z0+(na?sg*.4985:nb*.4125),'#bdb5a8');return}"),
    # the landing runs on to the strip's end there
    ("ue=!far&&endFace(C[c.i+tx*sg]?.[c.j+tz*sg],a,b,tn)?.47*sg:uF",
     "ue=landEnd(c,a,b)?.4995*sg/* [sidestep2] beside a next plot at this one's height it runs on over the return to the strip's end: its side is one plain face that the next lawn meets in a straight line */:!far&&endFace(C[c.i+tx*sg]?.[c.j+tz*sg],a,b,tn)?.47*sg:uF"),
    # the notch's back coping stops 3 mm short of the landing's side
    ("f0=on(-1,NB)?", "le=NB?landEnd(c,a,b):0,/* [sidestep2] toward the landing's side the coping stops 3 mm inside the corner of the house's plinth (no grey strip on the lawn behind the landing; 3 mm short of the landing's side where no house stands) */lp=le&&c.o?.k==='b'?(b?c.o.a:c.o.b)-.478:-.003,f0=le===-1?lp:on(-1,NB)?"),
    ("f1=on(1,NB)?", "f1=le===1?lp:on(1,NB)?"),
    # the notch's wall and coping carry the whole of the house's plinth
    ("if(Math.abs(co-ph)<.004)co=ph+.004}return co}",
     "if(ph>co-.004)/* [sidestep2] a plinth that stands further out than the coping (a deep house) is carried too: the coping's face 4 mm beyond it, so no corner of the house hangs over the notch */co=ph+.004}return co}"),
    ("{const wi=.495,wo=.54,ce=b?.005:0,ci=.468,on=",
     "{const co=copeOut(c,a,b,NB),wi=.495,wo=Math.max(.54,co-.005)/* [sidestep2] the wall's face follows its coping out, so the plinth stands on solid stone */,ce=b?.005:0,ci=.468,on="),
    ("cs=(f1-f0)/2;const co=copeOut(c,a,b,NB);RVT=1;", "cs=(f1-f0)/2;RVT=1;"),
    # the coping's corner at a notch's end: one straight end
    ("K(k0,.468,.494,.527)}else",
     "K(k0,.468,.494,.506)/* [sidestep2] the piece beside the next block's coping ends in the plane of the set-back wall's coping's end (6 mm into the next block), not 2 cm further on: the corner has one straight end */}else"),
    # the landing's back edge meets the lawn
    ("const lw=.495-(.5-NB)-.004,lc=(.495+.5-NB)/2,",
     "const lw=.495-(.5-NB)-.001,lc=(.495+.5-NB)/2-.0015,/* [sidestep2] the landing's back 1 mm inside the lawn's edge (it stood 2 mm off it, behind the coping), so the two meet where no coping lies behind it */"),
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
