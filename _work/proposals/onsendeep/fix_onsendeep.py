#!/usr/bin/env python3
"""[onsendeep] the two people in the onsen's open-air bath sit in it up to the shoulders (露天風呂では肩まで浸かる), instead of sitting on the water.
The hot water's top is at .076 (the ground, the bath's floor, at .03): each bather is lowered so only the head and the top of the shoulders show; their body is
cut short (the same width, the same shoulders) so it keeps 6 mm above the bath's floor; the folded legs stay hidden. Under the milky water nothing of them is seen.
  --variant 1 : 肩まで浸かる (shoulder-deep).
  --variant 2 : the same, and one of the two has a folded towel (手ぬぐい) on the head.
Built on top of fix_parasolsteam.py --only parasol,steam (it does not touch the same text, so either order works); the footbath's bathers are unchanged.
usage: fix_onsendeep.py --variant 1|2 [--src IN] -o OUT  |  --check [--src IN]
Every anchor must occur exactly once. --check verifies both variants on --src and writes nothing."""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

A = "p.children.forEach(m=>{if(m.geometry.type==='CylinderGeometry')m.visible=false})});"
DEEP = ("/* up to the shoulders in the hot water (top .076): only the head and the top of the shoulders show; the body, cut short, sits 6 mm over the bath's floor (.03), the folded legs hidden */"
        "p.position.y=-.004;p.children.forEach(m=>{const t=m.geometry.type;if(t==='CylinderGeometry')m.visible=false;"
        "else if(t==='CapsuleGeometry'){m.geometry.dispose();m.geometry=new THREE.CapsuleGeometry(.0264,.0012,3,8);m.position.y=.067}})")
TOWEL = (";/* a folded towel (手ぬぐい) on one bather's head */"
         "if(e>0){const tw=new THREE.Mesh(new THREE.BoxGeometry(.03,.007,.022),mat('#f4f1ea'));tw.position.set(0,.1445,0);tw.rotation.y=.3;tw.castShadow=true;p.add(tw)}")
V = {1: DEEP + '});', 2: DEEP + TOWEL + '});'}


def apply(h, v):
    n = h.count(A)
    if n != 1:
        sys.exit(f'anchor x{n}: {A[:80]!r}')
    return h.replace(A, V[v])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=sorted(V))
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    src = open(a.src, encoding='utf8').read()
    if a.check:
        for v in V:
            apply(src, v)
        print('check ok: variants', ', '.join(map(str, V)))
        return
    if not a.variant or not a.out:
        sys.exit('--variant and -o OUT are required')
    out = os.path.realpath(a.out)
    if out == '/home/user/name-town' or out.startswith('/home/user/name-town/'):
        sys.exit('refusing to write under /home/user/name-town')
    open(out, 'w', encoding='utf8').write(apply(src, a.variant))
    print('wrote', out, 'variant', a.variant)


if __name__ == '__main__':
    main()
