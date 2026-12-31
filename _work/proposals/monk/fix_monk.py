#!/usr/bin/env python3
"""[monk] お寺の鐘つきのお坊さん (next_week 36; pictures 529, 530): black robe, yellow kesa, prayer beads on the wrist, both hands on the bell rope.
What was wrong: the bell ringer was one of the town's plain figures (brown, no arms), and the rope was a fixed piece of the striker: at rest its end was 1.5 cm
(15 cm) from his middle, inside his body, and when the striker swung back the rope swung through him; he also leaned toward the bell while "pulling".
Now: a monk stands a little further out, facing the bell: shaved head, a black robe to the ground with wide sleeves, a white collar, a yellow kesa round the
neck with its two ends down the front, both fists on the rope (one above the other), a loop of brown beads with a yellow tassel on the lower wrist. The rope
runs from the striker's end to his upper fist and is aimed again at every step of the ring, so the fists stay on it; the piece between the fists and the short
tail under them belong to him. He leans back as he pulls. A tap on the bell works as before. No winter change: the town's plain figures have none either.
usage: fix_monk.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys

EDITS = [
    # the figure and the rope's last piece
    ("rope([.058,-.12,0],[.115,-.2,0]);\n"
     "            const rg=person(bx+.25,bz,'#8a6f5a',.8);rg.rotation.y=Math.PI;sk.userData.shumoku=1;sk.userData.ringer=rg;bg.userData.sk=sk}}",
     "\n"
     "            /* [monk] the bell ringer is a monk (after the reference pictures), facing the bell (-x): a black robe to the ground, a white collar, a yellow kesa round the neck with its two ends\n"
     "               down the front, wide sleeves, both fists on the bell rope (G1 above G2), a loop of brown beads (数珠) with a yellow tassel hanging on the lower wrist. The rope from the striker's end\n"
     "               to the upper fist is aimed again whenever the striker or the monk moves (pull, called by a tap's ring); between the fists and in the short tail under them it is his own */\n"
     "            const rg=new THREE.Group();rg.userData.person=1;rg.position.set(bx+.29,0,bz);g.add(rg);const v=(x,y,z)=>new THREE.Vector3(x,y,z),Y=v(0,1,0),EL=v(.058,-.12,0),\n"
     "              rod=(a,b,r0,r1,n=8)=>{const d=b.clone().sub(a),l=d.length();return new THREE.CylinderGeometry(r1,r0,l,n).applyQuaternion(new THREE.Quaternion().setFromUnitVectors(Y,d.divideScalar(l))).translate((a.x+b.x)/2,(a.y+b.y)/2,(a.z+b.z)/2)},\n"
     "              ball=(r,p)=>new THREE.SphereGeometry(r,10,8).translate(p.x,p.y,p.z),put=(G,c)=>{const q=new THREE.Mesh(BGU.mergeGeometries(G,false),c.isMaterial?c:mat(c));q.castShadow=true;rg.add(q)},\n"
     "              G1=v(-.048,.145,0),G2=G1.clone().addScaledVector(G1.clone().add(rg.position).sub(EL.clone().add(sk.position)).normalize(),.022),kc='#e3b341',blk=[rod(v(0,T6-.001,0),v(0,.142,0),.034,.021,12)],skn=[ball(.0256,v(0,.164,0))];\n"
     "            [[G1,1],[G2,-1]].forEach(([G,e])=>{const S=v(-.004,.128,e*.019),C=G.clone().addScaledVector(S.clone().sub(G).normalize(),.012);blk.push(rod(S,C,.0085,.0105));skn.push(rod(C,G,.0045,.0045,6),ball(.0072,G))});put(blk,'#2b2b31');put(skn,'#f1c9a5');\n"
     "            put([rod(v(0,.1405,0),v(0,.1465,0),.019,.0165,12)],'#efece4');put([new THREE.TorusGeometry(.0213,.003,6,14).rotateX(Math.PI/2).translate(0,.139,0),...[-1,1].map(e=>new THREE.BoxGeometry(.0034,.062,.0095).rotateZ(-.115).translate(-.0258,.108,0).rotateY(e*.5)),\n"
     "              /* the beads: a ring round the lower forearm, hanging 2 mm low, a larger bead at its foot and the tassel under that */...(()=>{const S=v(-.004,.128,-.019),az=S.sub(G2).normalize(),ax=v(0,1,0).cross(az).normalize(),ay=az.clone().cross(ax),M=new THREE.Matrix4().makeBasis(ax,ay,az).setPosition(G2.clone().addScaledVector(az,.0095)),\n"
     "                bd=[...Array(11)].map((_,k)=>{const u=(k+1)/12*Math.PI*2;return ball(.0021,v(-.0078*Math.sin(u),-.0018-.0078*Math.cos(u),0))});bd.push(ball(.003,v(0,-.0118,0)));put(bd.map(q=>q.applyMatrix4(M)),'#6e4630');return [new THREE.ConeGeometry(.0034,.012,6).translate(0,-.0208,0).applyMatrix4(M)]})()],kc);\n"
     "            put([rod(G1,G2,.0022,.0022,5),rod(G2,G2.clone().setY(G2.y-.03),.0022,.0022,5)],rm);const lr=rope([0,0,0],[0,1,0]);g.add(lr);\n"
     "            sk.userData.pull=()=>{const E=EL.clone().applyEuler(sk.rotation).add(sk.position),d=G1.clone().applyEuler(rg.rotation).add(rg.position).sub(E),l=d.length();lr.position.copy(E).addScaledVector(d,.5);lr.quaternion.setFromUnitVectors(Y,d.divideScalar(l));lr.scale.y=l};sk.userData.pull();\n"
     "            sk.userData.shumoku=1;sk.userData.ringer=rg;bg.userData.sk=sk}}"),
    # a tap's ring: the rope follows the striker and the monk at every step, and when it ends
    ("if(rg)rx(rg,'rotation','z',-.2*rxSm(0,.8,a)*(a<1.05?1:Math.exp(-(a-1.05)*3)));return a<4.4},",
     "if(rg)rx(rg,'rotation','z',-.2*rxSm(0,.8,a)*(a<1.05?1:Math.exp(-(a-1.05)*3)));/* [monk] */sk.userData.pull();return a<4.4},"),
    ("end(){rx(sk,'rotation','z',0);rx(bg,'rotation','z',0);if(rg)rx(rg,'rotation','z',0)}}),(e,n)=>{if(!e.t0||n-e.t0>4000){e.t0=n;e.hit=0}})}",
     "end(){rx(sk,'rotation','z',0);rx(bg,'rotation','z',0);if(rg)rx(rg,'rotation','z',0);/* [monk] */sk.userData.pull()}}),(e,n)=>{if(!e.t0||n-e.t0>4000){e.t0=n;e.hit=0}})}"),
]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for old, new in EDITS:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:70]))
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.realpath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
