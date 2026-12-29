#!/usr/bin/env python3
"""[guidepin] in the first guide, a landmark's card points at the landmark itself, whatever the size of the page.

A landmark's stop pointed its card at the highest corner of the landmark's outline as seen from the stop's view. That outline counts a moving part
as the whole ball it sweeps (a windmill's sails, a wheel), so for a windmill the highest corner was in the air: over the tower, where a sail's tip
only passes now and then. The windmill's tower and cap are built into the town's shared meshes and are not in the outline at all. Which corner came
out highest hung on the view the stop chose, and that view hangs on the stage's size (the card's height, the buttons it keeps off), so on some
pages the pointer was near the windmill and on others well above it.
Now the card points at the landmark's highest point that stays put, as seen from the stop's view: of its parts that have not moved since
「できました」, and of the first such roof under each of 5 x 5 points of its plot (rays that pass through the sails), so a windmill's card points at
the top of its cap and a wheel's at its stand. The outline (for the view the stop chooses) and the views are as before.
  --variant 1  the top that stays put (like a map app's pin on a building's roof).

usage: fix_guidepin.py --variant 1 --src IN.html -o OUT.html
       fix_guidepin.py --check --src IN.html          (only verifies that every anchor occurs exactly once)
Every anchor must occur exactly once in the source."""
import argparse, os, sys

MAIN_DIR = os.path.realpath('/home/user/name-town')

VARIANTS = {1: 'the top that stays put'}

EDITS = [
    ('comment',
     """       anywhere leaves the view as it is, over the island. Its card points at its top */""",
     """       anywhere leaves the view as it is, over the island. Its card points at its top that stays put (a windmill's cap, not the air its sails sweep) */"""),
    ('pivot',
     """    let pose0=new Map();const D=[];for(let i=-2;i<=2;i++)for(let j=-2;j<=2;j++)for(let k=-2;k<=2;k++)if(i||j||k)D.push(new THREE.Vector3(i,j,k));
    const lmPts=c=>{""",
     """    let pose0=new Map();const D=[];for(let i=-2;i<=2;i++)for(let j=-2;j<=2;j++)for(let k=-2;k<=2;k++)if(i||j||k)D.push(new THREE.Vector3(i,j,k));
    const pivot=o=>{let pv=null;for(let q=o;q&&q!==world;q=q.parent){const m=pose0.get(q);if(!m||q.matrix.elements.some((v,i)=>Math.abs(v-m[i])>1e-6))pv=q}return pv};
    const lmPts=c=>{"""),
    ('lmPts',
     """        if(!(l.x>x0&&l.x<x0+S&&l.z>z0&&l.z<z0+S&&y>c.e*.3+.06))return;let pv=null;for(let q=o;q&&q!==world;q=q.parent){const m=pose0.get(q);if(!m||q.matrix.elements.some((v,i)=>Math.abs(v-m[i])>1e-6))pv=q}
        const a=o.geometry.attributes.position,""",
     """        if(!(l.x>x0&&l.x<x0+S&&l.z>z0&&l.z<z0+S&&y>c.e*.3+.06))return;const pv=pivot(o),a=o.geometry.attributes.position,"""),
    ('still',
     """      mv.forEach((V,pv)=>{const ct=pv.getWorldPosition(new THREE.Vector3());""",
     """      const st=P.slice();mv.forEach((V,pv)=>{const ct=pv.getWorldPosition(new THREE.Vector3());"""),
    ('outline',
     """for(const d of D){let m=-1e9,q=null;for(const p of P){const v=d.dot(p);if(v>m){m=v;q=p}}out.add(q)}return [...out]};""",
     """for(const d of D){let m=-1e9,q=null;for(const p of P){const v=d.dot(p);if(v>m){m=v;q=p}}out.add(q)}
      /* its parts that stay put, and the first such roof under each of 5 × 5 points of its plot (a part built into the town's shared meshes, as a windmill's tower and cap, is found only so) */
      for(let a=.2;a<S;a+=(S-.4)/4)for(let e=.2;e<S;e+=(S-.4)/4){ray.set(world.localToWorld(V.set(x0+a,60,z0+e)),DN);ray.far=200;ray.camera=camera;
        const h=ray.intersectObject(world,true).find(i=>solid(i.object)&&!pivot(i.object));if(h)st.push(h.point.clone())}
      const B=[...out];B.st=st;return B};"""),
    ('lmAt',
     """      if(!best)return null;/* the card's point: the landmark's top as seen from there */rectOf(B,best.P);let A=B[0],ay=-1e9;for(const p of B){""",
     """      if(!best)return null;/* the card's point: the landmark's top that stays put, as seen from there */rectOf(B,best.P);let A=null,ay=-1e9;for(const p of B.st){"""),
]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--variant', type=int, choices=sorted(VARIANTS))
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', dest='out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    h = open(a.src, encoding='utf-8').read()
    for name, old, _ in EDITS:
        n = h.count(old)
        if n != 1:
            sys.exit('anchor %s: found %d times' % (name, n))
    if a.check:
        print('ok: every anchor occurs exactly once')
        return
    if a.variant is None:
        sys.exit('--variant is required')
    if not a.out:
        sys.exit('-o OUT is required')
    out = os.path.realpath(a.out)
    if out == MAIN_DIR or out.startswith(MAIN_DIR + os.sep):
        sys.exit('refusing to write inside ' + MAIN_DIR)
    for name, old, new in EDITS:
        h = h.replace(old, new)
    open(out, 'w', encoding='utf-8').write(h)
    print('wrote %s (variant %d: %s)' % (out, a.variant, VARIANTS[a.variant]))


if __name__ == '__main__':
    main()
