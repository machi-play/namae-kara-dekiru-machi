#!/usr/bin/env python3
"""山あい: the top of a road tunnel's portal in the mountain is all stone too, no strip of turf
(review: 神 5月, the strip behind the headwall's coping in a lighter green than the hill, a seam along its back and an end over the next plot; 「トンネルの上を白くするみたいなのはどうなったの？」).
What it was: [portaltop2] made the portal's top one stone slab (the coping as deep as the headwall, no turf wedge) where the hill's top is level with it, but not where the hill
belongs to the mountain's field ([tunneltop]). There the 7 cm turf wedge stayed: it has the plain lawn colour of its cell, the mountain's field its own facet colours, so it read
as a strip of another green, with a line where the field meets it and its end standing at the headwall's end.
Now: a hill of the mountain's field gets the same stone slab: the coping runs back into the hill's face and the wedge is left out. The field comes down to the face at the
height it had (1.4 cm under the slab's top over a hill two steps up; over a higher hill it stands over the slab, its cut faced in the wall's stone as before).
A railway portal keeps its wedge, as in [portaltop2]. No random draw is touched, the layout is as it was.
Applies after fix_mtportal.py (beside such a portal the mountain wall's body stays under the slab).
usage: fix_portaltop.py --src IN -o OUT  |  --check --src IN
"""
import argparse, os, sys
MAIN = '/home/user/name-town'

A_FLAT = "flat=dh>=Hc&&dh<Hc+.03&&!MSET.has(n)&&!n.wet&&!notchOf(n)&&!(n.o?.k==='lm'&&LFL[n.o.ref.lm]),"
B_FLAT = "flat=/* [portaltop3] or the hill is the mountain's field's */TOPC.has(n)||dh>=Hc&&dh<Hc+.03&&!MSET.has(n)&&!n.wet&&!notchOf(n)&&!(n.o?.k==='lm'&&LFL[n.o.ref.lm]),"
PAIRS = [(A_FLAT, B_FLAT)]

def patch(t):
    if '[portaltop3]' in t:
        sys.exit('already applied')
    if '[mtportal]' not in t:
        sys.exit('refusing: apply fix_mtportal.py first')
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
