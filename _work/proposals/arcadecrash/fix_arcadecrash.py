#!/usr/bin/env python3
"""arcadecrash: every daytime shopping arcade (商店街) crashed while it was built:
   TypeError: Cannot destructure property 'gnd' of 'o' as it is null   (in mat, called from agFront)

Cause: [groundlook] changed the shared material cache mat(c,o={}) to pull its own key out of the options,
`const {gnd:gk,...oo}=o`. The default `o={}` only covers undefined, and destructuring null throws. Before that change
mat passed o straight to Object.assign, which ignores null, and the app relies on that: the arcade's helpers pass
null for "no options" (agFront's floor strip `lit?{emissive..}:null` on every shopfront by day, the corner shops'
planter, the name-board lamp, the bookshop shelves ...). The fix restores mat's old contract (null = no options)
at the one place that broke it; the cache key is left as it was, so no material is shared or split differently.

usage: python3 fix_arcadecrash.py --src SRC -o DST      apply (DST must not be the main app)
       python3 fix_arcadecrash.py --src SRC --check     only verify the anchor occurs exactly once (nothing written)
"""
import argparse, os, sys

MAIN = os.path.realpath('/home/user/name-town/index.html')
REPS = [
    ("const {gnd:gk,...oo}=o;m=new THREE.MeshStandardMaterial(",
     "const {gnd:gk,...oo}=o||{};m=new THREE.MeshStandardMaterial("),
]

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', dest='dst')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    if not a.check and not a.dst:
        sys.exit('give -o DST (or --check)')
    if a.dst and os.path.realpath(a.dst) == MAIN:
        sys.exit('refusing to write the main app ' + MAIN)
    t = open(a.src, encoding='utf-8').read()
    bad = [(o[:60], t.count(o)) for o, _ in REPS if t.count(o) != 1]
    if bad:
        sys.exit('anchor count != 1: %r' % bad)
    if a.check:
        print('check ok: %d anchor(s), each exactly once' % len(REPS))
        return
    for o, n in REPS:
        t = t.replace(o, n, 1)
    open(a.dst, 'w', encoding='utf-8').write(t)
    print('wrote', a.dst)

if __name__ == '__main__':
    main()
