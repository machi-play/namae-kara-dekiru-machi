#!/usr/bin/env python3
"""[parkbench] 児童公園: the bench comes down with the rest of its park instead of standing there from the start.

While a town is built up, the body leaves every bench that stands on the ground where it is from the first moment (the reveal's rule: "a bench standing on
the ground is there from the start, as the ground is, and never drops on its own"). In the 児童公園 that reads wrong: the empty soil ground shows one bench,
and then the fence, the swings and the slide come down round it. With this patch the park's own bench is marked (userData.rvFall) and the reveal's rule
skips a bench so marked, so it is one more piece of the park: it comes down like the swings and the slide (the same drop, squash and hop, started by the
same rule, its distance from the town's middle). Other benches (streets, plazas, landmarks) are left as they are. Nothing random is drawn.
Each anchor must be found exactly once, or the script stops and names it.
usage: fix_parkbench.py --check --src IN  |  fix_parkbench.py --src IN -o OUT   (OUT never under /home/user/name-town)"""
import argparse, os, sys
MAIN = '/home/user/name-town'
EDITS = [
    # the lot drawer's bench hands back its group
    ("[-1,1].forEach(e=>{M(.012,.042,.04,'#4a4f57',e*.07,0,0);M(.012,.05,.008,'#4a4f57',e*.07,.054,-.026)})};\n  if(u.k==='pk'){",
     "[-1,1].forEach(e=>{M(.012,.042,.04,'#4a4f57',e*.07,0,0);M(.012,.05,.008,'#4a4f57',e*.07,.054,-.026)});/* [parkbench] */return b};\n  if(u.k==='pk'){"),
    # the 児童公園's bench is marked
    ("Bx(.24,.006,.1,-.27,g,.32,'#c9c4b6',false);bench(-.27,.32,Math.PI,g+.006)",
     "Bx(.24,.006,.1,-.27,g,.32,'#c9c4b6',false);/* [parkbench] this bench comes down with the park (the reveal leaves other benches standing from the start) */bench(-.27,.32,Math.PI,g+.006).userData.rvFall=1"),
    # the reveal: a marked bench is not one of those that stay
    ("sat=o=>!!o.userData.bench&&bx.setFromObject(o).min.y<=gRange(bx)[1]+.07,", "sat=o=>!!o.userData.bench&&/* [parkbench] */!o.userData.rvFall&&bx.setFromObject(o).min.y<=gRange(bx)[1]+.07,"),
]
def apply(t):
    if '[parkbench]' in t:
        sys.exit('[parkbench] is already in the source')
    for a, b in EDITS:
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %r' % (n, a[:90]))
        t = t.replace(a, b)
    return t
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True); p.add_argument('-o'); p.add_argument('--check', action='store_true')
    a = p.parse_args(); t = open(a.src, encoding='utf8').read()
    if a.check:
        apply(t); print('ok'); sys.exit()
    if not a.o:
        sys.exit('give -o OUT')
    o = os.path.realpath(a.o)
    if o == MAIN or o.startswith(MAIN + '/'):
        sys.exit('refusing: never write under /home/user/name-town')
    open(a.o, 'w', encoding='utf8').write(apply(t)); print('wrote', a.o)
