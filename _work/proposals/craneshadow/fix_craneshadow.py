#!/usr/bin/env python3
"""[craneshadow] the tower crane's shadow stops flickering (竣 towns: the building going up under a tower crane).

Cause (measured, work/meas.js): the sun's shadow map has texels of about 1.1-1.4 cm. Many of the crane's moving parts are thinner than
that: the A-frame legs (1.1 cm), the lattice of the jib, the sheaves and cheek plates seen edge-on, the hook block's side plates (3 mm),
the lifting beam (6-9 mm), the sling hooks and the hook, the slab's ribs. As the crane slews, luffs and hoists they land on a different
set of texels each frame, so their shadows (on the ground, the rising tower and on the crane itself) break into dashes that come and go.
The first fix (v1) gave the jib a flat plate as its shadow, but a flat plate seen nearly edge-on from the sun throws a thin line again.

Fix (the crane itself looks the same):
  * only solid parts of the crane at least 1.15 cm in every direction cast a shadow (deck, machinery house, counterweight, cab, the
    jib's foot and head blocks, the A-frame's apex); thinner parts cast none, and moving round bars and ropes take none either;
  * where the thin parts make up a solid shape, an unseen solid casts its shadow instead (writes neither colour nor depth):
    the lattice jib as a solid beam between its chords (tapering with it), the jib's head between its cheek plates, the hook block,
    the counterweight's slabs as one block, the slung piece's body, and the mast as a solid post inside its four corner posts. So the crane throws a solid mast line and a
    solid jib band that sweeps smoothly, whatever the sun's height.

usage: fix_craneshadow.py [--check] [--src IN] [-o OUT]
"""
import argparse, os

MAIN = '/home/user/name-town/index.html'

EDITS = [
    # rg: a round bar thinner than 1.2 cm knows it is a rod
    ("c.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(CQ,Bv.clone().sub(A).normalize()));return c.translate((A.x+Bv.x)/2,(A.y+Bv.y)/2,(A.z+Bv.z)/2)},",
     "c.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(CQ,Bv.clone().sub(A).normalize()));c.userData.rod=r<.006;return c.translate((A.x+Bv.x)/2,(A.y+Bv.y)/2,(A.z+Bv.z)/2)},"),
    # put: solid parts cast, thin parts not; shd: a shadow-only solid
    ("put=(gs,c,par=jib)=>{const m=new THREE.Mesh(BGU.mergeGeometries(gs,false),c.isMaterial?c:mat(c));m.castShadow=m.receiveShadow=true;par.add(m);return m},",
     "/* [craneshadow] the sun's shadow map has texels of 1.1-1.4 cm: a part thinner than that (a bar, a rope, a plate seen edge-on) lands on a different set of texels each frame\n"
     "             as the crane moves, and its shadow broke into dashes that came and went. So only solid parts at least 1.15 cm every way cast (thin ones are put in a mesh of their own\n"
     "             that casts none); on the moving crane, a mesh only of slender parts (bars, ropes) takes no shadow either. shd: an unseen solid that only casts a shadow\n"
     "             (writes neither colour nor depth), standing in for a shape the thin parts make up */\n"
     "          V3=new THREE.Vector3(),dims=q=>(q.boundingBox||q.computeBoundingBox(),q.boundingBox.getSize(V3).toArray().sort((a,b)=>a-b)),fat=q=>!q.userData.rod&&dims(q)[0]>=.0115,slim=q=>q.userData.rod||dims(q)[1]<.0115,\n"
     "          put=(gs,c,par=jib)=>{const M=c.isMaterial?c:mat(c),f=gs.filter(fat),n=gs.filter(q=>!fat(q)),mk=(a,cs)=>{const m=new THREE.Mesh(BGU.mergeGeometries(a,false),M);m.castShadow=cs;m.receiveShadow=cs||par===g||!a.every(slim);par.add(m);return m};\n"
     "            let m;if(n.length)m=mk(n,false);if(f.length)m=mk(f,true);return m},\n"
     "          SHM=new THREE.MeshBasicMaterial({colorWrite:false,depthWrite:false}),shd=(geo,par)=>{const m=new THREE.Mesh(geo,SHM);m.castShadow=true;m.raycast=()=>{};par.add(m);return m},"),
    # truss: the lattice casts through a solid beam between its chords' axes, tapering with it
    ("lg.push(rg(at(u,p),at(v,q),rl))})}put(lg,col,par)},",
     "lg.push(rg(at(u,p),at(v,q),rl))})}put(lg,col,par);\n"
     "            /* [craneshadow] the lattice's shadow: a solid beam between the chords' axes, tapering with it (a solid, so it throws a band from any side, never a thin line) */\n"
     "            {const pg=new THREE.BoxGeometry(1,1,1).translate(.5,0,0),P=pg.attributes.position;for(let k=0;k<P.count;k++){const s=P.getX(k);\n"
     "              P.setXYZ(k,x0+(x1-x0)*s,P.getY(k)*2*(C0[0][0]+(C1[0][0]-C0[0][0])*s),P.getZ(k)*2*(C0[0][1]+(C1[0][1]-C0[0][1])*s))}pg.computeVertexNormals();shd(pg,par)}},"),
    # the mast: a solid post inside its corner posts (clear of the braces on its faces)
    ("mast(.035,'#eef0f2');slew();",
     "mast(.035,'#eef0f2');slew();shd(bxg(.06,mh,.06,cx,Y+mh/2,cz),g)/* [craneshadow] the mast's shadow: a solid post inside its four corner posts */;"),
    # the counterweight: its slabs as one block (the 1.5 mm gaps between them let the low sun through in flickering threads)
    ("put([0,1,2,3].map(k=>bxg(.016,.1,.11,-.247-k*.0175,.116,0)),'#8d9299');",
     "put([0,1,2,3].map(k=>bxg(.016,.1,.11,-.247-k*.0175,.116,0)),'#8d9299');shd(bxg(.0685,.1,.11,-.27325,.116,0),jib)/* [craneshadow] the counterweight's shadow: its slabs as one block (the low sun came through the gaps between them in flickering threads) */;"),
    # the jib's head: the cheek plates and the head sheave between them as one solid
    ("shv(L,0,lj);put([pin(L,0,.026,.002)],Dk,lj);",
     "shd(bxg(.04,.02,.018,L,0,0),lj)/* [craneshadow] the head's shadow: the cheek plates and the sheave between them as one solid */;shv(L,0,lj);put([pin(L,0,.026,.002)],Dk,lj);"),
    # the hook block: its side plates and the sheave between them as one solid
    ("shv(0,.012,blk);",
     "shd(bxg(.034,.03,.018,0,.005,0),blk)/* [craneshadow] the hook block's shadow: its side plates and the sheave between them as one solid */;shv(0,.012,blk);"),
    # the slung piece: its body as one solid (its ribs and bars cast none)
    ("load=mesh(PIECE.g,lm,hang);load.position.y=-dl;",
     "load=mesh(PIECE.g,lm,hang);load.position.y=-dl;load.castShadow=false;shd(bx3(CV.L,PIECE.sb,PIECE.w,0,PIECE.sb/2,0),load)/* [craneshadow] the slung piece's shadow: its body as one solid */;"),
]


def apply(t):
    for a, b in EDITS:
        n = t.count(a)
        if n != 1:
            raise SystemExit(f'anchor found {n} times (must be 1): {a[:90]}')
        t = t.replace(a, b)
    return t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', dest='out')
    a = ap.parse_args()
    r = apply(open(a.src, encoding='utf-8').read())
    if a.check:
        print('check ok: %d edits apply exactly once to %s' % (len(EDITS), a.src))
        return
    out = a.out or (os.path.splitext(a.src)[0] + '_craneshadow.html')
    o = os.path.realpath(out)
    if o == '/home/user/name-town' or o.startswith('/home/user/name-town/'):
        raise SystemExit('refusing to write under /home/user/name-town')
    open(out, 'w', encoding='utf-8').write(r)
    print('wrote', out)


if __name__ == '__main__':
    main()
