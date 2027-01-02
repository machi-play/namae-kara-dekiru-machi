#!/usr/bin/env python3
"""fix_rackshade.py - stadium floodlights: no hard dark crescents on the upper lamps at dusk and night.

Cause: each tower's glow is one big camera-facing sprite (0.75 wide) set just in front of the rack.
Its flat face cuts through the tilted rack, so the parts of the rack and lamp hoods that stick out
in front of it (the top row, a little of the second) are not brightened by the glow, while the rest
is: hard-edged dark crescents that look like a wrong shadow. (The rack parts do not receive
shadow-map shadows at all.)

Fix: just before the sprite is drawn, move it toward the eye so that its face lies in front of the
whole rack; every lamp then gets the same glow. Seen from behind (the lamps facing away) it stays
where it is, hidden by the rack as before.

  --variant 1  the glow as now (0.75), drawn in front of the rack            (recommended)
  --variant 2  the same, the glow a little smaller (0.6) so the rack reads at dusk

Usage: python3 fix_rackshade.py [--check] [--variant N] [--src index.html] [-o out.html]
Never writes to /home/user/name-town/.
"""
import argparse, pathlib, sys

OLD = "if(lit){const sp=new THREE.Sprite(glowMat);sp.scale.setScalar(.75);sp.position.set(px+dx*.11,HT-.02,pz+dz*.11);g.add(sp)}});"


def new(scale):
    return ("if(lit){/* the lamps' glow: a flat sprite facing the eye; just before it is drawn it is moved toward the eye so that its face lies in front of the whole rack "
            "(cutting through the rack would leave the upper lamps unlit, as hard dark crescents); seen from behind (the lamps facing away) it stays, hidden by the rack */"
            "const sp=new THREE.Sprite(glowMat),G0=new THREE.Vector3(px+dx*.11,HT-.02,pz+dz*.11),NV=new THREE.Vector3(dx*Math.cos(.42),-Math.sin(.42),dz*Math.cos(.42)),E=new THREE.Vector3();"
            f"sp.scale.setScalar({scale});sp.position.copy(G0);g.add(sp);"
            "sp.onBeforeRender=(r,s,cam)=>{g.worldToLocal(E.setFromMatrixPosition(cam.matrixWorld)).sub(G0).normalize();"
            "sp.position.copy(G0).addScaledVector(E,.16*THREE.MathUtils.smoothstep(E.dot(NV),-.15,.2));sp.updateMatrixWorld()}}});")


VARIANTS = {1: [(OLD, new('.75'))], 2: [(OLD, new('.6'))]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--variant', type=int, default=1, choices=sorted(VARIANTS))
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    h = pathlib.Path(a.src).read_text()
    for old, nw in VARIANTS[a.variant]:
        n = h.count(old)
        if n != 1:
            sys.exit(f'anchor x{n}: {old[:80]}')
        if not a.check:
            h = h.replace(old, nw)
    if a.check:
        print(f'ok: variant {a.variant} anchors found exactly once')
        return
    if not a.out:
        sys.exit('give -o OUT')
    out = pathlib.Path(a.out).resolve()
    if str(out).startswith('/home/user/name-town'):
        sys.exit('refusing to write under /home/user/name-town')
    out.write_text(h)
    print('wrote', out, 'variant', a.variant)


main()
