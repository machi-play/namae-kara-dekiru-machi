#!/usr/bin/env python3
"""[bellstrike] お寺の鐘のつき方 (reference pictures 57, 58): a long level log on two upright hangers, a pull rope that keeps its length.
What was wrong: the striker was a short log (11 cm = 1.1 m) on a V of two ropes from one point, pitching about that point; the rope to the monk's fists grew
longer while he "pulled" (the log's end went back and up much further than his fists did), so the log seemed to drag a stretching rope.
Now: a 22 cm log with two iron bands at its striking end hangs level on two upright ropes, each in a loop round the log, from an arm beam added under the
belfry's side beam (it reaches out under the eave). The log swings level on them (a parallelogram: both hangers tilt together), 2 cm higher than before,
so the 撞座 moves up onto the bell's 中帯 (where a real bell has it) and the 縦帯 on those two sides start just under the log's reach. The pull rope runs from
a loop on the log down (25 deg off plumb) to the monk's fists; he stands on the paving 1 cm nearer, fists 0.7 cm higher. Through the whole ring the upper
fist moves exactly as the log does (his lean about the feet plus his arms turning about the shoulders, two links solved in closed form), so the rope keeps
its length and slant: pull back (lean 15.5 deg back), swing in and strike (5.6 deg forward), after-swing. Timing, strike instant, chime and bell sway are
unchanged. --variant 2: the pull rope in four coloured strands (red, yellow, white, green) instead of plain.
usage: fix_bellstrike.py (--check | -o OUT) --src IN [--variant 1|2]   (never writes inside /home/user/name-town/)"""
import argparse, os, sys

ROPE = {
    '1': ("const CG=new THREE.CylinderGeometry(.0022,.0022,1,5),CM=rm,"),
    '2': ("/* four coloured strands side by side, coloured per vertex */const CG=BGU.mergeGeometries(['#c8402a','#e3b341','#f3efe6','#3f8a4a'].map((c,k)=>{const s=new THREE.CylinderGeometry(.0015,.0015,1,5).translate(.0013*Math.cos(k*Math.PI/2),0,.0013*Math.sin(k*Math.PI/2)),q=new THREE.Color(c);\n"
          "              s.setAttribute('color',new THREE.Float32BufferAttribute([...Array(s.attributes.position.count)].flatMap(()=>[q.r,q.g,q.b]),3));return s}),false),CM=mat('#ffffff',{vertexColors:true}),"),
}
EDITS = [
    # the bell: the 撞座 up onto the 中帯, level with the log; the 縦帯 on those sides from just under the log's reach
    ("and two 撞座 (low round seats) under the 中帯, facing the striker and away from it;",
     "and two 撞座 (low round seats) on the 中帯 ([bellstrike] level with the log), facing the striker and away from it;"),
    ("band(k%2?-.118:-.0915,-.149,a);", "band(k%2?-.1075:-.0915,-.149,a);"),
    ("[1,3].forEach(k=>on(new THREE.CylinderGeometry(.004,.008,.003,12).rotateX(Math.PI/2),-.102,0,k*Math.PI/2));",
     "[1,3].forEach(k=>on(new THREE.CylinderGeometry(.004,.008,.003,12).rotateX(Math.PI/2),-.0895,.001,k*Math.PI/2));"),
    # the striker
    ("{const sk=new THREE.Group();sk.position.set(bx+.12,T6+.34,bz);g.add(sk);const wm=mat('#8a6a4a'),rm=mat('#d8c9a8'),rope=(a,b)=>{const A=new THREE.Vector3(...a),Bv=new THREE.Vector3(...b),d=Bv.clone().sub(A),m=new THREE.Mesh(new THREE.CylinderGeometry(.0022,.0022,d.length(),5),rm);m.position.copy(A).add(Bv).multiplyScalar(.5);m.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize());sk.add(m);return m};\n"
     "            const lg=new THREE.Mesh(new THREE.CylinderGeometry(.013,.013,.11,10).rotateZ(Math.PI/2),wm);lg.position.set(.003,-.12,0);lg.castShadow=true;sk.add(lg);rope([0,0,0],[-.045,-.12,0]);rope([0,0,0],[.05,-.12,0]);\n",
     "{/* [bellstrike] the striker (撞木) as at a real belfry: a long level log, two iron bands at its striking end, hung on two upright ropes (each in a loop round the log) from an arm beam under the side beam\n"
     "               that reaches out under the eave. It swings level: both hangers tilt by the same angle and the log rides their feet (swing, below). LH: a hanger's length down to the log's axis, level with the 撞座 */\n"
     "            const LH=.0905,sk=new THREE.Group();sk.position.set(bx+.097,T6+.331,bz);g.add(sk);B(.145,.02,.02,wd,bx+.1425,T6+.33,bz);\n"
     "            const wm=mat('#8a6a4a'),rm=mat('#d8c9a8'),lg=new THREE.Group(),part=(G,m,p)=>{const q=new THREE.Mesh(G,m);q.castShadow=true;p.add(q);return q},\n"
     "              hg=[0,.103].map(x=>{const h=part(new THREE.CylinderGeometry(.0022,.0022,LH,5).translate(0,-LH/2,0),rm,sk);h.position.x=x;return h});lg.position.y=-LH;sk.add(lg);\n"
     "            part(new THREE.CylinderGeometry(.015,.015,.22,12).rotateZ(Math.PI/2).translate(.0772,0,0),wm,lg);part(BGU.mergeGeometries([-.0263,-.0133].map(x=>new THREE.CylinderGeometry(.0162,.0162,.007,12).rotateZ(Math.PI/2).translate(x,0,0)),false),mat('#5b5750'),lg);\n"
     "            /* the loops round the log: the two hangers' and the pull rope's */part(BGU.mergeGeometries([0,.073,.103].map(x=>new THREE.TorusGeometry(.0168,.0022,5,14).rotateY(Math.PI/2).translate(x,0,0)),false),rm,lg);\n"),
    # the monk: arms in a group of their own, fists a little higher, the rope from the loop on the log
    ("The rope from the striker's end\n               to the upper fist is aimed again",
     "[bellstrike] The arms (with the beads) turn about the shoulders (ag, SP). The rope from its loop on the log (AL)\n               to the upper fist is aimed again"),
    ("rg.position.set(bx+.29,0,bz);g.add(rg);const v=(x,y,z)=>new THREE.Vector3(x,y,z),Y=v(0,1,0),EL=v(.058,-.12,0),",
     "rg.position.set(bx+.28,0,bz);g.add(rg);const ag=new THREE.Group();rg.add(ag);const v=(x,y,z)=>new THREE.Vector3(x,y,z),Y=v(0,1,0),AL=v(.073,-.013,0),SP=v(-.004,.128,0),"),
    ("put=(G,c)=>{const q=new THREE.Mesh(BGU.mergeGeometries(G,false),c.isMaterial?c:mat(c));q.castShadow=true;rg.add(q)},\n"
     "              G1=v(-.052,.145,0),G2=G1.clone().addScaledVector(G1.clone().add(rg.position).sub(EL.clone().add(sk.position)).normalize(),.024),kc='#e3b341',blk=[rod(v(0,T6-.001,0),v(0,.142,0),.034,.021,12)],skn=[ball(.0256,v(0,.164,0))];",
     "put=(G,c,p=rg)=>part(BGU.mergeGeometries(G,false),mat(c),p),\n"
     "              G1=v(-.06,.152,0),G2=G1.clone().addScaledVector(G1.clone().add(rg.position).sub(AL.clone().add(lg.position).add(sk.position)).normalize(),.024),kc='#e3b341',slv=[],fst=[];put([rod(v(0,T6-.001,0),v(0,.142,0),.034,.021,12)],'#2b2b31');put([ball(.0256,v(0,.164,0))],'#f1c9a5');"),
    ("blk.push(rod(S,C,.0085,.0105));skn.push(rod(C,G,.0045,.0045,6),ball(.0072,G))});put(blk,'#2b2b31');put(skn,'#f1c9a5');",
     "slv.push(rod(S,C,.0085,.0105));fst.push(rod(C,G,.0045,.0045,6),ball(.0072,G))});put(slv,'#2b2b31',ag);put(fst,'#f1c9a5',ag);"),
    (".rotateY(e*.5)),\n              /* the beads: a ring round the lower forearm, hanging 2 mm low, a larger bead at its foot and the tassel under that */...(()=>{const S=",
     ".rotateY(e*.5))],kc);\n              /* the beads: a ring round the lower forearm, hanging 2 mm low, a larger bead at its foot and the tassel under that */{const S="),
    ("put(bd.map(q=>q.applyMatrix4(M)),'#6e4630');return [new THREE.ConeGeometry(.0034,.012,6).translate(0,-.0204,0).applyMatrix4(M)]})()],kc);",
     "put(bd.map(q=>q.applyMatrix4(M)),'#6e4630',ag);put([new THREE.ConeGeometry(.0034,.012,6).translate(0,-.0204,0).applyMatrix4(M)],kc,ag)}"),
    ("put([rod(G1,G2,.0022,.0022,5),rod(G2,G2.clone().setY(G2.y-.03),.0022,.0022,5)],rm);const lr=rope([0,0,0],[0,1,0]);g.add(lr);\n"
     "            sk.userData.pull=()=>{const E=EL.clone().applyEuler(sk.rotation).add(sk.position),d=G1.clone().applyEuler(rg.rotation).add(rg.position).sub(E),l=d.length();lr.position.copy(E).addScaledVector(d,.5);lr.quaternion.setFromUnitVectors(Y,d.divideScalar(l));lr.scale.y=l};sk.userData.pull();\n",
     "/* [bellstrike] the pull rope (a unit length, laid between two points): his own piece between the fists and the short tail under them go with the arms; lr is the piece from the log down to the upper fist */\n"
     "            @ROPE@lay=(m,A,Bv)=>{const d=Bv.clone().sub(A),l=d.length();m.position.copy(A).addScaledVector(d,.5);m.quaternion.setFromUnitVectors(Y,d.divideScalar(l));m.scale.y=l};\n"
     "            lay(part(CG,CM,ag),G1,G2);lay(part(CG,CM,ag),G2,G2.clone().setY(G2.y-.03));const lr=part(CG,CM,g);\n"
     "            sk.userData.pull=()=>lay(lr,AL.clone().add(lg.position).add(sk.position),G1.clone().sub(SP).applyEuler(ag.rotation).add(SP).applyEuler(rg.rotation).add(rg.position));\n"
     "            /* [bellstrike] swing(th): the hangers tilted by th, the log at their feet, the arms turned about the shoulders; it returns the monk's lean (about his feet) with which the upper fist moves exactly as the log does,\n"
     "               so the rope keeps its length and slant. Two links, feet to shoulder (l1, at b1) and shoulder to fist (l2, at b2), solved in closed form for the fist's place (tx,ty) */\n"
     "            const l1=SP.length(),l2=G1.distanceTo(SP),b1=Math.atan2(SP.y,SP.x),b2=Math.atan2(G1.y-SP.y,G1.x-SP.x);\n"
     "            sk.userData.swing=th=>{hg.forEach(h=>{h.rotation.z=th});lg.position.set(LH*Math.sin(th),-LH*Math.cos(th),0);const tx=G1.x+lg.position.x,ty=G1.y+lg.position.y+LH,D=Math.hypot(tx,ty),a=Math.atan2(ty,tx)-Math.acos((l1*l1+D*D-l2*l2)/(2*l1*D));\n"
     "              ag.rotation.z=Math.atan2(ty-l1*Math.sin(a),tx-l1*Math.cos(a))-(a-b1)-b2;ag.position.copy(SP).sub(SP.clone().applyEuler(ag.rotation));return a-b1};sk.userData.pull();\n"),
    # a tap's ring: the same angle over time, now the hangers' tilt; the monk's lean comes from it
    ("rx(sk,'rotation','z',th);if(a>=1.05&&!this.hit)", "const ln=sk.userData.swing(th);/* [bellstrike] */if(a>=1.05&&!this.hit)"),
    ("if(rg)rx(rg,'rotation','z',-.2*rxSm(0,.8,a)*(a<1.05?1:Math.exp(-(a-1.05)*3)));/* [monk] */sk.userData.pull();return a<4.4},",
     "rx(rg,'rotation','z',ln);sk.userData.pull();return a<4.4},"),
    ("end(){rx(sk,'rotation','z',0);rx(bg,'rotation','z',0);if(rg)rx(rg,'rotation','z',0);/* [monk] */sk.userData.pull()}}),",
     "end(){sk.userData.swing(0);rx(bg,'rotation','z',0);rx(rg,'rotation','z',0);sk.userData.pull()}}),"),
]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--variant', default='1', choices=sorted(ROPE))
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for old, new in EDITS:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:70]))
    t = t.replace(old, new.replace('@ROPE@', ROPE[a.variant]))
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.realpath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
