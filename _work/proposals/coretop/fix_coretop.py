#!/usr/bin/env python3
"""fix_coretop.py: the concrete core at the top of the tower under construction (newtown landmark).

The core column rises through the slabs and stands 0.154 above the top floor as a plain grey box.
  --variant 1  工事中らしくする: below the top floor the column stays as it was; above it the core is an RC core
               under construction: thin walls with a hollow top (a darker floor inside), a door void toward
               the slinger, starter bars (rebar) sticking up from the wall tops, plywood formwork with steel
               walers and push-pull props on the two faces clear of the crane's drop point. Merged: 4 meshes.
  --variant 2  箱をなくす: the column stops 6 mm under the top floor's upper face (no box above it).
  --variant 3  一段積み上げ中: as 2, and on the top floor the next storey is going up from the pieces the crane brings
               (its load is a half-PC floor plank, 20 x 11 cm and 1 cm thick with three lattice girders on top, '#c9c4ba'):
               six columns over the ones below, beams between their heads, and planks laid on the beams from the back.
               The front row is still open (the slinger stands there on the floor below), and in the row in progress
               one plank is missing: the crane now sets its piece into that gap (drop moved there, unturned, one piece, held 6 s).
Usage: fix_coretop.py --variant 1|2|3 [--src IN] [-o OUT] [--check]
Each anchor must occur exactly once; --check only verifies (all anchors). Never writes under /home/user/name-town.
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'
OLD = "B(.14,nf*fh+.16,.14,'#b9b4ab',bx,.2,bz);"

V1 = ("B(.14,nf*fh-.012,.14,'#b9b4ab',bx,.2,bz);"
      "/* [coretop] above the top floor the core is still being built (RC core, 先行するコア): thin walls on the column, hollow, a door void toward the slinger, "
      "starter bars standing up from the wall tops in two layers, plywood forms held by steel walers and push-pull props on the faces clear of the drop point */"
      "{const y0=.2+nf*fh-.012/* inside the top slab */,ys=y0+.018/* the slab's upper face */,H=.12,y1=y0+H,t=.018,o=.07-t/2,dw=.04,dt=ys+.075,sw=(.104-dw)/2,"
      "bg=(w,h,d,x,y,z)=>new THREE.BoxGeometry(w,h,d).translate(bx+x,y+h/2,bz+z),"
      "rd=(a,b,r)=>{const A=new THREE.Vector3(bx+a[0],a[1],bz+a[2]),E=new THREE.Vector3(bx+b[0],b[1],bz+b[2]),c=new THREE.CylinderGeometry(r,r,A.distanceTo(E),5);"
      "c.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),E.clone().sub(A).normalize()));return c.translate((A.x+E.x)/2,(A.y+E.y)/2,(A.z+E.z)/2)},"
      "M=(a,c,s=true)=>add(BGU.mergeGeometries(a,false),c,0,0,0,undefined,s)/* s: casts a shadow (the bars, finer than a texel of the sun's shadow map, cast none: as the crane's) */,rb=[],fw=[],st=[];"
      "M([bg(.14,H,t,0,y0,o),bg(.14,H,t,0,y0,-o),bg(t,H,.104,-o,y0,0),...[-1,1].map(e=>bg(t,H,sw,o,y0,e*(dw/2+sw/2))),bg(t,y1-dt,dw,o,dt,0)],'#b9b4ab');"
      "M([bg(.106,.025,.106,0,y0+.002,0)/* its underside clear of the walls' */],'#77736c');"
      "for(let q=-3;q<=3;q++)[-1,1].forEach(e=>[-1,1].forEach(l=>{const h=.044+.006*((q+e+l+6)%3),b=e*o+l*.0045;rb.push(bg(.0035,h+.01,.0035,q*.02,y1-.01,b));if(Math.abs(q)<3)rb.push(bg(.0035,h+.01,.0035,b,y1-.01,q*.02))}));M(rb,'#5e4436',false);"
      "[-1,1].forEach(e=>{const zf=e*(.07+.004);for(let k=0;k<3;k++)fw.push(bg(.048,y1+.004-ys+.006,.006,-.05+k*.05,ys-.006,zf));"
      "[.03,.085].forEach(h=>st.push(rd([-.085,ys+h,zf+e*.006],[.085,ys+h,zf+e*.006],.0028)));"
      "[-.04,.04].forEach(x=>st.push(rd([x,ys-.004,zf+e*.068],[x,ys+.085,zf+e*.009],.0026),bg(.014,.004,.014,x,ys,zf+e*.07)))});"
      "M(fw,'#d2a467');M(st,'#7d838a',false)}")

V2 = ("B(.14,nf*fh,.14,'#b9b4ab',bx,.2,bz);"
      "/* [coretop] the core stops just under the top floor's upper face (nf*fh: 6 mm below it), so nothing stands above the deck */")

V3 = V2 + ("/* [coretop] 一段積み上げ中 (after a precast frame going up: the columns of the next storey stand, the beams are on, and the tower crane sets the half-PC floor planks onto the beams one by one).\n"
      "           DK: the next floor's underside (where the slab above the top floor would be), the planks' bed and the beams' top; the crane's drop (CV.drop) is the missing plank's place */"
      "const DK=.2+nf*fh+.11;"
      "{const bg=(w,h,d,x,y,z)=>new THREE.BoxGeometry(w,h,d).translate(x,y+h/2,z),M=(a,c,s)=>add(BGU.mergeGeometries(a,false),c,0,0,0,undefined,s),fr=[],pl=[],gd=[];"
      "/* columns over the six below, from 6 mm inside the top floor to 6 mm inside the beams; the beams along z on the three column lines carry the planks, those along x 2 mm lower and stopping inside the columns (no shared faces) */"
      "[-1,0,1].forEach(a=>{[-1,1].forEach(b=>fr.push(bg(.02,fh-.026,.02,bx+a*.21,.2+(nf-1)*fh+.13,bz+b*.19)));fr.push(bg(.016,.02,.396,bx+a*.21,DK-.02,bz))});"
      "[-1,1].forEach(b=>fr.push(bg(.436,.018,.016,bx,DK-.02,bz+b*.19)));M(fr,'#c4bfb6',true);"
      "/* the planks, as the crane's (the same size, girders and colour), two bays of four rows from the back: rows 0 and 1 laid, row 2 laid but for the crane's place (the left bay), row 3 still open.\n"
      "             The girders (4 mm, finer than a texel of the sun's shadow map) cast no shadow, as the crane's thin bars */"
      "[-1,1].forEach(e=>[0,1,2].forEach(r=>{if(r===2&&e<0)return;const x=bx+e*.105,z=bz-.165+r*.11;pl.push(bg(.2,.01,.11,x,DK,z));[-.035,0,.035].forEach(w=>gd.push(bg(.14,.008,.004,x,DK+.01,z+w)))}));"
      "M(pl,'#c9c4ba',true);M(gd,'#c9c4ba',false)}")

# the crane: its piece goes into the gap (bx-.105, bz-.165+.22), lying as the others (yaw 0, as it lies in the yard), one at a time, and stays a while before it goes
V3_CRANE = [
    ('"drop":[0.315,-0.42],"dyaw":1.5707963267948966,"pile":3,"spc":1,"hold":3.7,', '"drop":[0.375,-0.365],"dyaw":0,"pile":1,"spc":1,"hold":6,'),
    ('hB=k=>SLAB+k*PS+dl-JY', 'hB=k=>DK+k*PS+dl-JY'),
    ('m.position.set(x,SLAB+i*PS,z)', 'm.position.set(x,DK+i*PS,z)'),
]
EDITS = {1: [(OLD, V1)], 2: [(OLD, V2)], 3: [(OLD, V3)] + V3_CRANE}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=[1, 2, 3], default=1)
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', dest='out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    h = open(a.src, encoding='utf8').read()
    for o, _ in EDITS[a.variant]:
        n = h.count(o)
        if n != 1:
            sys.exit(f'anchor count {n} != 1: {o}')
    if a.check:
        print('check ok: anchors found once in', a.src, 'variant', a.variant)
        return
    out = a.out or a.src
    if os.path.realpath(out).startswith('/home/user/name-town'):
        sys.exit('refusing to write under /home/user/name-town')
    for o, n in EDITS[a.variant]:
        h = h.replace(o, n)
    open(out, 'w', encoding='utf8').write(h)
    print('wrote', out, 'variant', a.variant)


if __name__ == '__main__':
    main()
