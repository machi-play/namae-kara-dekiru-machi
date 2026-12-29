#!/usr/bin/env python3
"""[sidestep] the far end of a wall flight's landing, beside a next plot at the same level (「ここの段差が気になる」, user 510).

Before: the landing under a house door (6 cm proud of the lawn, up to the sill) ended 3 cm short of the stair notch's end (u .47).
The 3 cm left over was the notch's stone return, its top level with the lawn (1 cm under the copings); the notch's back coping ran
on 6 mm past the cell's edge over the next lawn, and the next plot's wall and coping started 6 mm into this cell (on merge49,
footlevel's coping turned the corner over the return as a 6 cm band that ran 2.7 cm onto the next lawn, past the back coping's end).
So between the landing's end and the next lawn the edge stepped in and out: landing end, coping corner, low stone, coping, lawn.
After (a cheek wall, 袖壁): where the next plot along stands at this plot's height and the flight's landing ends at a stone return
(a house's or a block of flats' landing; not a footpath's, not one that climbs back past the door), the landing runs on to the
strip's end (.5 mm short of the cell's edge), so its side is one plain stone face from the notch's back wall to the street face,
standing up from the next lawn, which meets it in one straight line. The notch's back coping stops 3 mm short of that face;
the return under the landing is only a 3 mm plate over the next plot's side, its end in the plane of the next wall's end (so no
soil shows in the 2 mm between the landing's face and that wall's back); the next plot's wall and coping end as every wall's end
does (the pieces that carried them over the return, and footlevel's / fix_wallcap.py's coping over the return, are not drawn).
The rails, the flight and every other landing are unchanged.
Stacks: --check passes on main (merge48) and on merge49 (footlevel --top a and capflicker already in); fix_wallcap.py goes
before or after it (on main). landing/fix_landing.py changes the same landing (its end near the door): whichever of the two goes
second stops at an anchor (x0); they are alternatives for that end of the landing.
usage: fix_sidestep.py --src IN -o OUT  |  --check [--src IN]   (default src: /home/user/name-town/index.html)"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'

EDITS = [
    # which end of a notch's landing runs on to the strip's end (the next plot level with this one)
    ("endFace=(m,na,nb,tn)=>{if(!m||isW(m)||topY(m)-tn<.05)return false;const q=notchOf(m);return !(q&&q[0]===na&&q[1]===nb&&Math.abs(q[2]-tn)<.05)},",
     "endFace=(m,na,nb,tn)=>{if(!m||isW(m)||topY(m)-tn<.05)return false;const q=notchOf(m);return !(q&&q[0]===na&&q[1]===nb&&Math.abs(q[2]-tn)<.05)},\n"
     "      /* [sidestep] landEnd: the end (sg, else 0) of the strip on side a,b where the flight's landing runs on to the strip's end as a cheek wall (袖壁): its far end, where a stone return\n"
     "         meets a next plot at this plot's height (not a footpath's landing, nor one that climbs back past the door) */\n"
     "      landEnd=(c,a,b)=>{const Z=stairAt(c,a,b),n=C[c.i+a]?.[c.j+b];if(!Z?.mid||Z.zp||!n)return 0;const F=flight(c,a,b,Z),m=C[c.i+(a?0:F.sg)]?.[c.j+(a?F.sg:0)];return !F.far&&endFace(m,a,b,topY(n))&&Math.abs(topY(m)-topY(c))<.005?F.sg:0},"),
    # the return under such a landing: only out to the next wall's back, its top under the lawn's; nothing of the next wall or its coping carried over it
    ("[-1,1].forEach(sg=>{const m=C[c.i+(na?0:sg)]?.[c.j+(na?sg:0)];if(!endFace(m,na,nb,tn))return;",
     "[-1,1].forEach(sg=>{const m=C[c.i+(na?0:sg)]?.[c.j+(na?sg:0)];if(!endFace(m,na,nb,tn))return;"
     "if(landEnd(c,na,nb)===sg){/* [sidestep] the landing runs on over the return: only a 3 mm stone plate over the next plot's side is left, from the notch's back wall to the next wall's back, its end in the plane of that wall's end, so the next plot's soil never shows beside the landing's face */"
     "box(na?.165:.003,ty-.005-tn,na?.003:.165,x0+(na?na*.4125:sg*.4985),tn,z0+(na?sg*.4985:nb*.4125),'#bdb5a8');return}"),
    # the landing runs on to the strip's end there
    ("if(SR.mid){/* the landing stands a hair proud of the ground beside it; it starts right at the top step and runs to the stone return at the strip's end where there is one (else to the railed end), so no gap shows */",
     "if(SR.mid){/* the landing stands a hair proud of the ground beside it; it starts right at the top step and runs to the stone return at the strip's end where there is one (else to the railed end), so no gap shows;"
     " [sidestep] beside a next plot at this one's height it runs on over the return to the strip's end, so its side is one plain face that the next lawn meets in a straight line */"),
    ("ue=!far&&endFace(C[c.i+tx*sg]?.[c.j+tz*sg],a,b,tn)?.47*sg:uF",
     "ue=landEnd(c,a,b)?.4995*sg:!far&&endFace(C[c.i+tx*sg]?.[c.j+tz*sg],a,b,tn)?.47*sg:uF"),
    # the notch's back coping stops 3 mm short of the landing's side
    ("f0=on(-1,NB)?", "le=NB?landEnd(c,a,b):0/* [sidestep] the landing's side there: the coping stops 3 mm short of it */,f0=le===-1?-.003:on(-1,NB)?"),
    ("f1=on(1,NB)?", "f1=le===1?-.003:on(1,NB)?"),
]


def apply(t):
    for a, b in EDITS:
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, a[:80]))
        t = t.replace(a, b)
    return t


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf8').read()
    apply(t)
    if a.check:
        print('check ok')
        sys.exit()
    r = os.path.realpath(a.o) if a.o else ''
    if not r or r == '/home/user/name-town' or r.startswith('/home/user/name-town/'):
        sys.exit('refusing: give -o, never under /home/user/name-town')
    open(a.o, 'w', encoding='utf8').write(apply(t))
    print('wrote', a.o)
