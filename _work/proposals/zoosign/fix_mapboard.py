#!/usr/bin/env python3
"""Zoo guide map (the board by the way in): the map was a made-up sketch (a thin centred cross, two ponds, the red dot at the gate's middle) on a 1.68:1 plate.
It is now drawn from the zoo as built: the walks, the four enclosures, every pool and the round bed record themselves (ZM) as they are made and the map
is painted from that list, with the red dot on the walk in front of the board, where its reader stands (the board faces that walk, 19 cm from its edge). The site is square, so the board is square too (.2 x .2, plate .18 x .18);
its frame is .022 thick so the posts (r .009) stay 2 mm inside it (they were level with the plate's face).
--variant 1 (default): up on the map is the way the reader faces (west: the gate is at the left edge, the zoo spreads to the right)
--variant 2: the gate at the bottom, as the zoo lies before someone coming in through the gate
usage: fix_mapboard.py --check [--src IN] [--variant N] | --src IN -o OUT [--variant N]"""
import argparse, pathlib, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', default='/home/user/namae-kara-dekiru-machi/index.html'); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--variant', type=int, choices=[1, 2], default=1)
a = ap.parse_args()
MAP, RAD, NOTE = {1: ("[8+(ZS-b)*k,8+(a+ZS)*k]", "rz*k,rx*k", "up is the way the reader faces (west), so the gate is at the left"),
                  2: ("[8+(a+ZS)*k,8+(b+ZS)*k]", "rx*k,rz*k", "the gate at the bottom, as the zoo lies before someone coming in")}[a.variant]
EDITS = [
    ("B(2.92,.03,2.92,grass,0,0,0,{},false);lawnRing(x,y,z,face,S,1.46,.03);",
     "/* ZS the site's half width; ZM what the guide map shows, noted as it is built: the walks and enclosures [x0,z0,x1,z1], the pools [x,z,rx,rz], the round bed [x,z,r] */const ZS=1.46,ZM={w:[],p:[],l:[],b:[0,-.03,.185]};"
     "B(2*ZS,.03,2*ZS,grass,0,0,0,{},false);lawnRing(x,y,z,face,S,ZS,.03);"),
    [("B(.84,.006,2.5,pave,0,.03,-.07,{},false);B(2.5,.007,.66,pave,0,.03,-.03,{},false);B(.62,.006,%s,pave,0,.03,%s,{},false);" % v,
      "[[.84,.006,2.5,-.07],[2.5,.007,.66,-.03],[.62,.006,%s,%s]].forEach(([w,t,d,pz])=>{B(w,t,d,pave,0,.03,pz,{},false);ZM.w.push([-w/2,pz-d/2,w/2,pz+d/2])});" % v)
     for v in [('.4', '1.25'), ('.412', '1.256')]],  # before / after fix_zoogate.py
    ("const pen=(x0,z0,x1,z1,fc)=>{B(", "const pen=(x0,z0,x1,z1,fc)=>{ZM.p.push([x0,z0,x1,z1]);B("),
    ("const pool=(px,pz,rx,rz,col)=>{add(", "const pool=(px,pz,rx,rz,col)=>{ZM.l.push([px,pz,rx,rz]);add("),
    ("{const fx=0,fz=-.03;add(new THREE.CylinderGeometry(.18,.185,.05,36)", "{const [fx,fz,fr]=ZM.b;add(new THREE.CylinderGeometry(.18,fr,.05,36)"),
    ("{/* the guide map by the way in */const mx=-.5,mz=1.2,mt=tex(192,128,(x,w,h)=>{x.fillStyle='#fdf8ea';x.fillRect(0,0,w,h);x.fillStyle='#bfe0a0';x.fillRect(10,10,w-20,h-20);x.fillStyle='#8fd0e8';x.beginPath();x.ellipse(60,48,22,14,0,0,7);x.fill();x.beginPath();x.ellipse(140,86,26,16,0,0,7);x.fill();x.fillStyle='#e9dcc2';x.fillRect(w/2-8,10,16,h-20);x.fillRect(10,h/2-8,w-20,16);x.fillStyle='#e0533c';x.beginPath();x.arc(w/2,h-22,6,0,7);x.fill()});",
     "{/* the guide map by the way in, painted from the zoo as built (ZM): lawn, walks, the enclosures with their walls, the pools, the round bed, and a red dot where its reader stands; "
     + NOTE + ". Printed colours, the same in every season */const mx=-.5,mz=1.2,mt=tex(192,192,(x,w,h)=>{const k=(w-16)/(2*ZS),M=(a,b)=>" + MAP
     + ",R=([x0,z0,x1,z1],i=0)=>{const [a,b]=M(x0+i,z0+i),[c,d]=M(x1-i,z1-i);x.fillRect(Math.min(a,c),Math.min(b,d),Math.abs(c-a),Math.abs(d-b))},O=(px,pz,rx,rz,c)=>{const [a,b]=M(px,pz);x.fillStyle=c;x.beginPath();x.ellipse(a,b," + RAD + ",0,0,7);x.fill()};"
     "x.fillStyle='#fdf8ea';x.fillRect(0,0,w,h);x.fillStyle='#bfe0a0';R([-ZS,-ZS,ZS,ZS]);x.fillStyle='#efe6d2';ZM.w.forEach(r=>R(r));x.fillStyle='#b9975c';ZM.p.forEach(r=>R(r));x.fillStyle='#f1e2b4';ZM.p.forEach(r=>R(r,.045));"
     "ZM.l.forEach(([px,pz,rx,rz])=>O(px,pz,rx,rz,'#5fb0d8'));{const [bx,bz,br]=ZM.b;O(bx,bz,br,br,'#6fb24e')}{/* the reader stands on the walk the board faces (+x of it): the dot lies wholly on that walk, its ring .11 in from the walk's near edge */const D=.11,dx=Math.min(...ZM.w.filter(([x0,z0,x1,z1])=>x0>mx&&z0+D<=mz&&mz<=z1-D).map(r=>r[0]))+D;O(dx,mz,.1,.1,'#ffffff');O(dx,mz,.075,.075,'#e0533c')}});"),
    ("p.position.set(e*.1,.14,0);h.add(p)});const fb=new THREE.Mesh(new THREE.BoxGeometry(.24,.15,.016),mat('#8a6a4a'));fb.position.set(0,.2,0);h.add(fb);const mm=new THREE.Mesh(new THREE.PlaneGeometry(.21,.125),new THREE.MeshStandardMaterial({map:mt,roughness:.8}));mm.position.set(0,.2,.009);h.add(mm)}",
     "p.position.set(e*.085,.14,0);h.add(p)});const fb=new THREE.Mesh(new THREE.BoxGeometry(.2,.2,.022),mat('#8a6a4a'));fb.position.set(0,.225,0);h.add(fb);const mm=new THREE.Mesh(new THREE.PlaneGeometry(.18,.18),new THREE.MeshStandardMaterial({map:mt,roughness:.8}));mm.position.set(0,.225,.0115);h.add(mm)}"),
]
t = pathlib.Path(a.src).read_text(encoding='utf8')
for e in EDITS:  # an edit is (old, new), or a list of them of which exactly one fits (the line as it is with or without the sister fix)
    alt = [e] if isinstance(e, tuple) else e; n = sum(t.count(old) for old, new in alt)
    if n != 1:
        sys.exit('anchor x%d: %s' % (n, alt[0][0][:70]))
    for old, new in alt:
        t = t.replace(old, new)
if a.check:
    print('ok: %d anchors, each exactly once' % len(EDITS)); sys.exit(0)
if not a.o:
    sys.exit('-o OUT needed')
o = pathlib.Path(a.o).resolve()
if str(o).startswith('/home/user/name-town'):
    sys.exit('refusing to write under /home/user/name-town')
o.write_text(t, encoding='utf8'); print('wrote', o)
