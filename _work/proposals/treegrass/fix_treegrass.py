#!/usr/bin/env python3
"""fix_treegrass.py - later 98 (issues/253_tree_gap_grass.png): no hole in a tree's crown at the island's edge, and no grass tuft under a tree's crown.

Usage:
  python3 fix_treegrass.py --check --src /home/user/name-town/index.html   (only verifies: every anchor exactly once; writes nothing)
  python3 fix_treegrass.py --src IN.html -o OUT.html                        (writes OUT; refuses to write the main app)

Cause of the image: the light piece inside the crown is not a tuft but a HOLE. The island is drawn with clipping planes at its edge
(N/2); a plot tree near the edge is pulled in by .27*s, which is enough for the 'oak' crown (.25*s) but not for the round 'fat'
crown (.31*s). Its outer cap (up to 2.6 cm) was clipped off, so one looks into the crown (back faces are not drawn) and sees the
ground and the trunk behind it. 195 crowns in 84 of the 160 gate towns; 6 landmark trees (school, hall) likewise, up to 5.6 cm.
Tufts really under a crown exist only in the orchards and the zoo (242 in 14 towns); none under a plot tree.

No random draw is added, removed or reordered (every tuft still draws its position; it is just not drawn).
  R1 reg(): each model also records R, its widest reach from its axis (as the winter templates already do).
  R2 tree(): a plot tree near the island's edge steps in by its own crown's reach (the model it is drawn with).
  R3 underCrown(L,x,z): one shared test "is (x,z) under one of these crowns" next to cone().
  R4-R7 orchards: the fruit trees and the nashi trellis note their crowns; the plot's tufts under them are not drawn.
  R8 apple orchard: the alley's tufts under an apple tree's crown are not drawn.
  R9 zoo: no tuft under the acacia's crown.
  R10 landmark trees (treeM): one reaching past the island's edge is drawn a little smaller about its foot, so it ends .02 inside.
"""
import sys, os, hashlib

MAIN = os.path.realpath('/home/user/name-town/index.html')

REPL = [
 ('R1 model reach',
  "const sc=new THREE.Group();parts.forEach(p=>sc.add(new THREE.Mesh(p.g,p.m)));MODELS[k]={parts,size:box.getSize(new THREE.Vector3()),scene:sc,off:new THREE.Matrix4()}};",
  "const sc=new THREE.Group();parts.forEach(p=>sc.add(new THREE.Mesh(p.g,p.m)));/* R: the model's widest reach from its axis (a tree's crown) */let R=0;parts.forEach(p=>{const a=p.g.attributes.position;for(let i=0;i<a.count;i++)R=Math.max(R,Math.hypot(a.getX(i),a.getZ(i)))});MODELS[k]={parts,size:box.getSize(new THREE.Vector3()),scene:sc,off:new THREE.Matrix4(),R}};"),
 ('R2 tree clamp',
  "function tree(t,x,y,z,sd){/* the whole crown stays on the island: a tree near the edge steps in, so the island's edge never cuts a hole in it */{const lim=T.lay.N/2-.27*Math.max(t.s,.92)-.02;x=Math.max(-lim,Math.min(lim,x));z=Math.max(-lim,Math.min(lim,z))}",
  "function tree(t,x,y,z,sd){/* the whole crown stays on the island: a tree near the edge steps in by its own crown's reach (the model it is drawn with; the round 'fat' crown reaches .31*s), so the island's edge never cuts a hole in it */{const s=Math.max(t.s,.92),k=t.con?(sd%2?'pineA':'pineB'):winter?'':sd%3?'oak':'fat',M=MODELS[k],lim=T.lay.N/2-Math.max(.27*s,M&&M.R?M.R*(t.con?.66:.74)*s/M.size.y:0)-.02;x=Math.max(-lim,Math.min(lim,x));z=Math.max(-lim,Math.min(lim,z))}"),
 ('R3 shared under-crown test',
  "const cone=(r,h,s,x,y,z,c,o,ry=0)=>put(TR(new THREE.ConeGeometry(r,h,s),x,y+h/2,z,ry),c,o);",
  "const cone=(r,h,s,x,y,z,c,o,ry=0)=>put(TR(new THREE.ConeGeometry(r,h,s),x,y+h/2,z,ry),c,o);/* no grass tuft under a tree's crown (the ground may show through its gaps, but nothing grows there): is (x,z) under one of the crowns L ([x,z,radius]) */const underCrown=(L,x,z)=>L.some(([cx,cz,r])=>Math.hypot(x-cx,z-cz)<r);"),
 ('R4 orchard crowns list',
  "*/const q=rng(o.sd),mo=T.mon||{春:4,夏:7,秋:10,冬:1}[T.season],K=o.fk,",
  "*/const q=rng(o.sd),UC=[]/* the plot's crowns */,mo=T.mon||{春:4,夏:7,秋:10,冬:1}[T.season],K=o.fk,"),
 ('R5 nashi canopy',
  "if(cov)box(.88,.016,.88,x0,top-.016,z0,",
  "if(cov)UC.push([x0,z0,.7]);if(cov)box(.88,.016,.88,x0,top-.016,z0,"),
 ('R6 fruit tree crowns',
  "S.pts.forEach(([u,v])=>{const px=x0-.5+u,pz=z0-.5+v;cyl(",
  "S.pts.forEach(([u,v])=>{const px=x0-.5+u,pz=z0-.5+v;UC.push([px,pz,S.r]);cyl("),
 ('R7 orchard tufts',
  "for(let k=0;k<6;k++)cone(.025,.06,4,x0-.4+q()*.8,ty,z0-.4+q()*.8,'#6aa04a')}",
  "for(let k=0;k<6;k++){const tx=x0-.4+q()*.8,tz=z0-.4+q()*.8;if(!underCrown(UC,tx,tz))cone(.025,.06,4,tx,ty,tz,'#6aa04a')}}"),
 ('R8 apple alley tufts',
  "{const [x,z]=P(.05+q()*.9,.36+q()*.28);cone(.02,.045,4,x,GY,z,'#6aa04a')}",
  "{const [x,z]=P(.05+q()*.9,.36+q()*.28);/* an apple tree's crown reaches R1+.085 from its trunk */if(!underCrown(CLs.map(([cx,cz])=>[cx,cz,.215]),x,z))cone(.02,.045,4,x,GY,z,'#6aa04a')}"),
 ('R9 zoo acacia',
  "const tuft=(px,pz,s=1)=>{if(winter)return;",
  "const tuft=(px,pz,s=1)=>{if(winter||underCrown([[.66,-1.02,.26]]/* the acacia */,px,pz))return;"),
 ('R10 landmark trees at the edge',
  "yield;flush(world);flushI(world);",
  "yield;/* a landmark's tree (treeM) reaching past the island's edge would be cut open by its clipping planes: it is drawn a little smaller about its foot (the middle of its lowest 3 cm), ending .02 inside */{world.updateMatrixWorld(true);const Wm=world.matrixWorld,Wi=Wm.clone().invert(),L=T.lay.N/2-.02,v=new THREE.Vector3();world.traverse(o=>{if(!o.userData.tree)return;const b=new THREE.Box3().setFromObject(o).applyMatrix4(Wi);if(b.max.x<=L&&b.max.z<=L&&b.min.x>=-L&&b.min.z>=-L)return;let fx=0,fz=0,n=0,k=1;o.traverse(m=>{if(!m.isMesh)return;const a=m.geometry.attributes.position;for(let i=0;i<a.count;i++){v.fromBufferAttribute(a,i).applyMatrix4(m.matrixWorld).applyMatrix4(Wi);if(v.y<b.min.y+.03){fx+=v.x;fz+=v.z;n++}}});if(!n)return;fx/=n;fz/=n;[[b.max.x-fx,L-fx],[fx-b.min.x,L+fx],[b.max.z-fz,L-fz],[fz-b.min.z,L+fz]].forEach(([r,room])=>{if(r>room&&room>0)k=Math.min(k,room/r)});if(k<1){const p=o.getWorldPosition(new THREE.Vector3()).applyMatrix4(Wi),q=new THREE.Vector3(fx+(p.x-fx)*k,p.y,fz+(p.z-fz)*k).applyMatrix4(Wm);o.scale.multiplyScalar(k);o.position.copy(o.parent.worldToLocal(q))}})}flush(world);flushI(world);"),
]

def main(a):
    check = '--check' in a
    def opt(n):
        if n in a:
            i = a.index(n)
            if i + 1 < len(a): return a[i + 1]
        return None
    src, out = opt('--src'), opt('-o')
    if not src: sys.exit('give --src FILE')
    if not check and not out: sys.exit('give -o OUT (or --check)')
    h = open(src, encoding='utf-8').read()
    bad = 0
    for name, old, new in REPL:
        n = h.count(old)
        if n != 1: print(f'{name}: anchor found {n} times (must be exactly 1)'); bad += 1
    if bad: sys.exit('Every replacement must match exactly once; nothing written.')
    print('src md5', hashlib.md5(h.encode()).hexdigest())
    if check:
        print(f'ok: all {len(REPL)} anchors exact-once in {src}'); return
    if os.path.realpath(out) == MAIN: sys.exit('refusing to write the main app')
    for name, old, new in REPL: h = h.replace(old, new, 1)
    open(out, 'w', encoding='utf-8').write(h)
    print('wrote', out, hashlib.md5(h.encode()).hexdigest())

if __name__ == '__main__':
    main(sys.argv[1:])
