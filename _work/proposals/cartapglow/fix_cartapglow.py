#!/usr/bin/env python3
"""Tapping a car: its lamps flash once (チカッ) as small glows on its own lenses, not as a big white veil over the road.

Before: the tap reaction (callout 10, rxLamps) sized and placed the car's four glows by the box of every mesh in the car, and that
box takes in the car's soft shadow plane (a square of at least 1.24 model units under it), so each glow was about four car lengths
across and sat at the plane's edges; added together on the grey road by day they made a white-pink haze around the car. When the
tap landed on the street next to a car (a tap within 12 px of a car counts as on it), the reaction took the street's mesh as the car,
so the glows were sized by the whole street (tens of units) and the 「車」 tag was placed by the street's box.

After: the reaction uses the car that was tapped, also when the tap landed beside it, and each glow sits on the face of one of the
model's own lenses (head lamps: the pale emissive part, facing forward; tail lamps: the part named tail, facing back), sized by that
lens. This is the same lens lookup as fix_lamptop.py, and it works with or without that fix. Trains, and cars without such lenses,
keep the reaction they had.

Usage:
  fix_cartapglow.py --src IN -o OUT
  fix_cartapglow.py --check --src IN     (verifies that the fix applies; writes nothing)
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

EDITS = [
    # a hit taken from a thing near the tap (a person or a car beside a tapped street) also says which thing it is
    ('the followed thing of a hit',
     "f=()=>fo.localToWorld(W.copy(off));f.bb=()=>new THREE.Box3().setFromObject(fo);return {k,pt:f}}",
     "f=()=>fo.localToWorld(W.copy(off));f.bb=()=>new THREE.Box3().setFromObject(fo);return {k,pt:f,fo}}"),
    # the reaction's car: the one the hit follows (a tap beside a car hits the street, not the car)
    ('the car of a tap',
     "const car=up.find(q=>q.userData.rvCar);if(car||",
     "const car=f.fo&&f.fo.userData.rvCar?f.fo:up.find(q=>q.userData.rvCar);if(car||"),
    # the car's glows on its own lenses
    ('the lamps of the tap reaction',
     "    function rxLamps(g,train){const E=rxEnds(g),s=E.w*(train?2.2:2.6),",
     "    /* a car's lamps: the face of each lens of its model (head lamps: the pale emissive part, facing forward; tail lamps: the part named tail, facing back), one per side,\n"
     "       in g's frame, with the lens's width; none for a vehicle without such parts */\n"
     "    function rxLens(g){g.updateMatrixWorld(true);const inv=g.matrixWorld.clone().invert(),gs=g.getWorldScale(new THREE.Vector3()).x,v=new THREE.Vector3(),L=[];\n"
     "      g.traverse(m=>{const t=m.isMesh&&!Array.isArray(m.material)&&m.material;if(!t)return;const nz=t.name==='tail'?-1:t.emissive&&t.emissive.getHex()===0xfff3c4?1:0;if(!nz)return;\n"
     "        const a=m.geometry.attributes.position,ms=m.getWorldScale(new THREE.Vector3()).x/gs;[-1,1].forEach(s=>{const b=new THREE.Box3();for(let i=0;i<a.count;i++){v.fromBufferAttribute(a,i);if(v.x*s>0)b.expandByPoint(v)}\n"
     "          if(!b.isEmpty())L.push({head:nz>0,p:b.getCenter(new THREE.Vector3()).setZ(nz>0?b.max.z:b.min.z).applyMatrix4(m.matrixWorld).applyMatrix4(inv),w:(b.max.x-b.min.x)*ms})})});return L}\n"
     "    function rxLamps(g,train){const LS=train?[]:rxLens(g);if(LS.length){LS.forEach(l=>rxGlow(g,l.p,l.head?'#fff4d6':'#ff8a7a',l.w*(l.head?5:3.5),a=>Math.exp(-(((a-.2)/.1)**2)),1.2));return}\n"
     "      const E=rxEnds(g),s=E.w*(train?2.2:2.6),"),
]


def apply(src):
    for name, old, new in EDITS:
        if src.count(old) != 1:
            raise SystemExit('anchor not found exactly once: %s (count %d)' % (name, src.count(old)))
        src = src.replace(old, new)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('-o')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        apply(src)
        print('ok: the fix applies to', a.src)
        return
    if not a.o:
        sys.exit('-o OUT is required (the main app is never written)')
    if os.path.realpath(a.o) == os.path.realpath(MAIN):
        sys.exit('refusing to write the main app')
    open(a.o, 'w', encoding='utf-8').write(apply(src))
    print('wrote', a.o)


if __name__ == '__main__':
    main()
