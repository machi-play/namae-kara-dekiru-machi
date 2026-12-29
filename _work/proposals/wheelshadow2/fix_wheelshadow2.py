#!/usr/bin/env python3
"""[wheelshadow2] the Ferris wheel's gondola shadows stop flickering (観覧車の影がちらつく: ゴンドラの影).

Cause (measured, work/meas2.js): after [wheelshadow] (the spokes cast no shadow) the flicker left on the ground is the gondolas'.
A gondola casts through its detailed parts: the coloured lower body, the roof band, and around the clear glass a lattice of thin strips
(end frames, mullions and waist bars 6-11 mm, the yoke, the benches and the 3 mm grab rail seen through the glass). The strips are finer
than a texel of the sun's shadow map (1.1 cm), so as the gondola rides round they land on a different set of texels each frame and their
shadow lines break into dashes that come and go; the parts' own shadows crawl over the gondola as well.

Fix: the gondolas look the same. Their detailed parts and the cross-bar each hangs from (2.6 cm, as thin as the spokes) no longer cast; each gondola casts through an unseen smooth shape instead
(writes neither colour nor depth, as the crane's jib plate in [craneshadow]): the gondola's own rounded outline, set 4 mm inside the shell
so the shell is never shadowed by it.
  --variant 1  なめらかな影: the whole outline, one solid rounded shadow per gondola
  --variant 2  太い部分だけ影: the coloured lower body and the roof only, so the glass band shows as a light gap in the shadow

usage: fix_wheelshadow2.py [--variant 1|2] [--check] [--src IN] [-o OUT]
"""
import argparse, os

MAIN = '/home/user/name-town/index.html'
VARIANTS = (1, 2)

A_SHM = "CAB=new Map(),cabin=cc=>{"
A_L = "const L=[...parts].map(([m,a2])=>[BGU.mergeGeometries(a2),m]);CAB.set(cc,L);return L};"
A_BAR = "const bar=new THREE.Mesh(new THREE.CylinderGeometry(.013,.013,.32,8).rotateX(Math.PI/2),steel);bar.position.set(ca*Rp,sa*Rp,0);wh.add(bar);"
A_PUT = "cabin(G[q%4]).forEach(([g,m])=>{const me=new THREE.Mesh(g,m);if(m.transparent)me.renderOrder=m===gIn?3:4;else{me.castShadow=true;me.receiveShadow=true}pv.add(me)});"

SHAPE = {
    1: "ps(SUPER(a-.004,b-.004,n,cy))",
    2: "{const I=SUPER(a-.004,b-.004,n,cy);ps(clipY(I,yw,false));ps(clipY(I,roofY+.004,true))}",
}
NOTE = {
    1: "the gondola's rounded outline",
    2: "the coloured lower body and the roof (the glass band between them lets the sun through)",
}


def edits(v):
    return [
        (A_SHM, "CAB=new Map(),/* [wheelshadow2] SHM: a shadow-only part (writes neither colour nor depth) */SHM=new THREE.MeshBasicMaterial({colorWrite:false,depthWrite:false}),cabin=cc=>{"),
        (A_L, "/* [wheelshadow2] the gondola's shadow: its thin strips (end frames, mullions, waist bars, yoke, benches, rail) are finer than a texel of the sun's shadow map and broke into"
              " flickering dashes as it rode round, so it casts through an unseen smooth shape 4 mm inside the shell: " + NOTE[v] + " */\n"
              "            {const ps=pts=>P(new THREE.ExtrudeGeometry(shp(pts),{depth:D-.008,bevelEnabled:false,curveSegments:1}).translate(0,0,-(D-.008)/2),SHM);" + SHAPE[v] + "}\n"
              "            " + A_L),
        (A_BAR, A_BAR[:-len("wh.add(bar);")] + "bar.userData.noCast=1;/* [wheelshadow2] nor does the cross-bar a gondola hangs from (2.6 cm, as thin as a spoke) */wh.add(bar);"),
        (A_PUT, "cabin(G[q%4]).forEach(([g,m])=>{const me=new THREE.Mesh(g,m);if(m===SHM)me.raycast=()=>{};else if(m.transparent)me.renderOrder=m===gIn?3:4;else{me.userData.noCast=1;me.receiveShadow=true}pv.add(me)});"),
    ]


def apply(t, v):
    for a, b in edits(v):
        n = t.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (must be 1): %s' % (n, a[:90]))
        t = t.replace(a, b)
    return t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS, default=1)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', dest='out')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    for v in VARIANTS:
        apply(t, v)
    if a.check:
        print('check ok: %d edits apply exactly once to %s (variants %s)' % (len(edits(1)), a.src, ', '.join(map(str, VARIANTS))))
        return
    out = a.out or (os.path.splitext(a.src)[0] + '_wheelshadow2_v%d.html' % a.variant)
    o = os.path.realpath(out)
    if o == '/home/user/name-town' or o.startswith('/home/user/name-town/'):
        raise SystemExit('refusing to write under /home/user/name-town')
    open(out, 'w', encoding='utf-8').write(apply(t, a.variant))
    print('wrote', out, 'variant', a.variant)


if __name__ == '__main__':
    main()
