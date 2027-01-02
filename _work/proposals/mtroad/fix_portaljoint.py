#!/usr/bin/env python3
"""山あい: the corner between the mountain wall and a tunnel portal is closed in stone up to the underside of the portal's coping
(review: 神 5月, 「まだ空いている」: seen from the street, a slot under the slab's front corner at the wall's end, the hill's green showing through it).
What it was: the wall ends at the front of the portal's coping, which overhangs the headwall's face by 14 mm. From there to the hill's face only the wall's body ran on, and
never higher than 1 cm under the ground beside it. Where that ground is low (神: 0.79, the coping's underside 0.886) the body stopped 8 to 11 cm under the coping: in the
14 mm between the wall's end and the headwall's face one looked through over it to the hill.
Now: beside the portal the wall's body stands to 4 mm under the headwall's top (2 mm into the coping's underside), whatever the ground beside it: stone from the street to
the coping, from the wall's end to the hill's face. Beside a stone slab it is as wide as the wall's coping (to its back, 3 mm over the slope's edge), and the slab's end
piece stands on it. Behind a turf wedge's coping the body follows the turf as before.
Only the drawing changes: no random draw is touched, the layout is as it was.
Applies after fix_mtportal.py and fix_portaltop.py.
usage: fix_portaljoint.py --src IN -o OUT  |  --check --src IN
"""
import argparse, os, sys
MAIN = '/home/user/name-town'

A_YC = "ue=s*(.5+(q?e1:e0)),yc=tn+P.Hw-.012,yt=tn+P.Hw+.028,"
B_YC = "ue=s*(.5+(q?e1:e0)),yc=tn+P.Hw-.004/* [portaljoint] the body beside the portal: to 2 mm inside the coping's underside, so the corner under the coping's overhang is closed whatever the ground beside it */,yt=tn+P.Hw+.028,"
A_SEG = ("if(P.flat){seg(U[q],lo(U[q],yc),ue,lo(ue,yc),wi,wo,tn-.035,stone);seg(U[q],yt,s*.512,yt,ci,.505,yc-.008,'#bdb6aa')}"
         "else{seg(U[q],lo(U[q],yc),ub,lo(ub,yc),wi,wo,tn-.035,stone);")
B_SEG = ("if(P.flat){seg(U[q],yc,ue,yc,ci,wo,tn-.035,stone);seg(U[q],yt,s*.512,yt,ci,.505,yc,'#bdb6aa')}"
         "else{seg(U[q],yc,ub,yc,wi,wo,tn-.035,stone);")
PAIRS = [(A_YC, B_YC), (A_SEG, B_SEG)]

def patch(t):
    if '[portaljoint]' in t:
        sys.exit('already applied')
    if '[mtportal]' not in t or '[portaltop3]' not in t:
        sys.exit('refusing: apply fix_mtportal.py and fix_portaltop.py first')
    for a, b in PAIRS:
        n = t.count(a)
        if n != 1:
            sys.exit(f'anchor x{n}: {a[:90]}')
        t = t.replace(a, b)
    return t

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = patch(open(a.src, encoding='utf8').read())
    if a.check:
        print('ok: %d anchors, each exactly once' % len(PAIRS)); return
    if not a.o:
        sys.exit('-o OUT needed')
    if os.path.realpath(a.o).startswith(MAIN + os.sep):
        sys.exit('refusing to write under ' + MAIN)
    open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)

if __name__ == '__main__':
    main()
