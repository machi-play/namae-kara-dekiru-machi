#!/usr/bin/env python3
"""Follow-up to fix_sunk.py (later_list 278, items 5 and 6).
  商店街 A-frame sign: it stood outside the lane (x -.38, z .9), cutting into the end shop's goods display in every town tested (60 of 60).
    It moves into the lane, on the lane's paving (feet on the paving plane at .036, not on the ground slab under it), clear of every goods
    display, shop plinth and the walkers' track (|x| <= .154). Variants:
      --variant 1  in front of the last shop on its side, just inside the lane (x -.215, z .75)
      --variant 2  at the arcade's entrance, just inside the lane by the end shop (x -.195, z .9)
  公園 flower box (--park): the middle box (x .155, 3x2) straddled the tile edge at x .09 and sank 1.2 cm on the tile side; the lawn strip
    between the tiles (x <= .09) and the sand (x >= .27) is .18 wide, so it turns 2x3 (same six flowers) at x .18, wholly on the lawn.
usage: fix_sunk2.py --src IN -o OUT [--variant 1|2] [--park]  |  --check --src IN"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
SIGN_A = "{/* an A-frame board by the front */const h=new THREE.Group();h.position.set(-.38,.03,.9);h.rotation.y=.3;g.add(h);"
SIGN_B = {
 1: "{/* an A-frame board in the lane, before the last shop on its side: clear of its goods and the walkers; its feet on the lane's paving (.036) */const h=new THREE.Group();h.position.set(-.215,.0372,.75);h.rotation.y=.3;g.add(h);",
 2: "{/* an A-frame board at the arcade's way in, just inside the lane by the end shop: clear of its goods and the walkers; its feet on the lane's paving (.036) */const h=new THREE.Group();h.position.set(-.195,.0372,.9);h.rotation.y=.3;g.add(h);",
}
PARK_A = "fbox(.155,.52,3,2)"
PARK_B = "fbox(.18,.52,2,3)/* wholly on the lawn strip between the tiles and the sand */"
def rep(t, a, b):
    n = t.count(a)
    if n != 1: sys.exit('anchor x%d: %s' % (n, a[:80]))
    return t.replace(a, b)
def apply(t, v, park):
    t = rep(t, SIGN_A, SIGN_B[v])
    if park: t = rep(t, PARK_A, PARK_B)
    return t
p = argparse.ArgumentParser(); p.add_argument('--src', default=MAIN); p.add_argument('-o'); p.add_argument('--check', action='store_true')
p.add_argument('--variant', type=int, default=1, choices=[1, 2]); p.add_argument('--park', action='store_true')
a = p.parse_args(); t = open(a.src, encoding='utf8').read()
if a.check:
    for v in (1, 2): apply(t, v, True)
    print('check ok (sign variants 1 and 2, park box; each anchor exactly once)'); sys.exit()
if not a.o: sys.exit('refusing: give -o OUT')
o = os.path.realpath(a.o)
if any(o.startswith(d) for d in ('/home/user/name-town/', '/home/user/namae-kara-dekiru-machi/')): sys.exit('refusing: never write the main app')
open(a.o, 'w', encoding='utf8').write(apply(t, a.variant, a.park)); print('wrote', a.o)
