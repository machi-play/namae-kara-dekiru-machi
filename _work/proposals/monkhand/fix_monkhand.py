#!/usr/bin/env python3
"""[monkhand] the temple's monk by the bell tower (lmpeople's figure) no longer looks as if he pinched a gold stick between his hands. That stick was his kesa:
a flat gold-brown bar 7.5 cm long, laid sideways across the front of the robe at chest height, wider than the robe there, with both arms running straight
onto it and the hands (two small balls) just in front of it. It goes; the robe stays plain black.
  --variant 1  合掌と数珠: palms together before the chest (one upright shape, finger tips leaning a little forward), a loop of dark-brown prayer beads
               hanging from the hands with a larger bead and a purple tassel at its foot; the bell rope still runs to his hands and he still strikes the
               bell now and then (as before), leaning back as he pulls.
  --variant 2  ほうきではく: he sweeps beside the bell tower with a bamboo broom held in both hands (right hand at the chest, left lower down the handle,
               both round the handle), the twig head resting on the ground ahead and to his left, swept slowly from side to side; the broom turns about
               the right hand, so the head stays on the ground. With his hands on the broom nobody holds the bell rope: it hangs straight down from the
               log, the bell rings only when tapped (the monk does not lean then), and his card says what he is doing.
Stack: main -> fix_lmpeople.py -> fix_personcards.py -> this (variant 1 needs lmpeople only; variant 2 also changes personcards' monk card).
usage: fix_monkhand.py --variant 1|2 [--check] --src IN [-o OUT]"""
import sys, os, argparse, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument('--variant', type=int, choices=(1, 2), required=True)
ap.add_argument('--src', required=True)
ap.add_argument('-o', '--out', default=os.path.join(HERE, 'out.html'))
ap.add_argument('--check', action='store_true')
a = ap.parse_args()
s = open(a.src, encoding='utf-8').read()

# lmpeople's monk, from his comment to the rope's first pull
OLD_MONK = (
    "            /* a monk: shaved head, a dark robe to the ankles with wide sleeves, a gold-brown kesa across the chest from the left shoulder */\n"
    "            const rg=new THREE.Group();rg.position.set(bx+.28,0,bz);g.add(rg);const rb=mat('#3b3b42'),sk2=mat('#f1c9a5'),robe=new THREE.Mesh(new THREE.CylinderGeometry(.024,.034,.118,10),rb);robe.position.y=.087;const hd=new THREE.Mesh(SPH(.0256,10,8),sk2);hd.position.y=.164;\n"
    "            const ks=new THREE.Mesh(new THREE.BoxGeometry(.006,.012,.075),mat('#b08a3a'));ks.position.set(-.029,.118,0);ks.rotation.x=.6;robe.castShadow=hd.castShadow=ks.castShadow=true;rg.add(robe,hd,ks);rg.userData.person=1;const hand=new THREE.Object3D();hand.position.set(-.042,.118,0);rg.add(hand);\n"
    "            [-1,1].forEach(e=>{const s0=new THREE.Vector3(-.006,.13,e*.021),s1=new THREE.Vector3(-.038,.118,e*.007),am=new THREE.Mesh(new THREE.CylinderGeometry(.0075,.0085,s0.distanceTo(s1),6),rb);am.position.copy(s0).add(s1).multiplyScalar(.5);am.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),s1.clone().sub(s0).normalize());const hn=new THREE.Mesh(SPH(.0065,6,5),sk2);hn.position.set(-.042,.118,e*.007);am.castShadow=true;rg.add(am,hn)});\n"
    "            sk.userData.pull=()=>{const V=hand.getWorldPosition(new THREE.Vector3());sk.updateWorldMatrix(true,false);sk.worldToLocal(V);const d=V.clone().sub(E),l=d.length();lr.position.copy(E).add(V).multiplyScalar(.5);lr.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize());lr.scale.y=l/l0};sk.userData.pull();")

# the body both variants share: the robe and the head as before; arm(m,a,b) lays a sleeve (a unit-long cylinder, wider at the cuff) from the shoulder a to the wrist b
BODY = (
    "            const rg=new THREE.Group();rg.position.set(bx+.28,0,bz);g.add(rg);const rb=mat('#3b3b42'),sk2=mat('#f1c9a5'),robe=new THREE.Mesh(new THREE.CylinderGeometry(.024,.034,.118,10),rb);robe.position.y=.087;const hd=new THREE.Mesh(SPH(.0256,10,8),sk2);hd.position.y=.164;rg.add(robe,hd);rg.userData.person=1;\n"
    "            const Y=new THREE.Vector3(0,1,0),arm=(m,a,b)=>{m.position.copy(a).add(b).multiplyScalar(.5);m.quaternion.setFromUnitVectors(Y,b.clone().sub(a).normalize());m.scale.y=a.distanceTo(b)},sleeve=()=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.0095,.0075,1,6),rb);rg.add(m);return m};\n")

NEW_MONK = {1: (
    "            /* a monk: shaved head, a dark robe to the ankles with wide sleeves; his palms together before the chest (合掌), a loop of prayer beads (数珠) hanging from his hands,\n"
    "               which also hold the bell rope */\n"
    + BODY +
    "            [-1,1].forEach(e=>arm(sleeve(),new THREE.Vector3(-.006,.132,e*.021),new THREE.Vector3(-.039,.118,e*.006)));\n"
    "            /* the joined hands: one flat upright shape, the finger tips leaning a little forward; the beads: dark brown, round the hands' foot and down, a larger bead and a purple tassel at the bottom */\n"
    "            const hn=new THREE.Mesh(SPH(.0065,8,6).scale(.85,2,1.05),sk2);hn.position.set(-.044,.126,0);hn.rotation.z=.2;const bm=mat('#6b3f27'),bd=[];for(let k=0;k<18;k++){const u=k/18*Math.PI*2;bd.push(SPH(.0024,6,4).translate(-.047,.104+.016*Math.cos(u),.0075*Math.sin(u)))}\n"
    "            bd.push(SPH(.0032,6,5).translate(-.047,.0855,0));const ts=new THREE.Mesh(new THREE.ConeGeometry(.0032,.012,6),mat('#6a4a8c'));ts.position.set(-.047,.0765,0);rg.add(hn,new THREE.Mesh(BGU.mergeGeometries(bd,false),bm),ts);rg.traverse(m=>{if(m.isMesh)m.castShadow=true});\n"
    "            const hand=new THREE.Object3D();hand.position.set(-.046,.118,0);rg.add(hand);\n"
    "            sk.userData.pull=()=>{const V=hand.getWorldPosition(new THREE.Vector3());sk.updateWorldMatrix(true,false);sk.worldToLocal(V);const d=V.clone().sub(E),l=d.length();lr.position.copy(E).add(V).multiplyScalar(.5);lr.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize());lr.scale.y=l/l0};sk.userData.pull();"),
 2: (
    "            /* a monk sweeping beside the bell tower with a bamboo broom (竹ぼうき): shaved head, a dark robe to the ankles with wide sleeves; the right hand holds the handle at the chest (P),\n"
    "               the left further down it, the twig head (a flat fan) rests on the ground ahead and to his left, its wide side along the ground. He sweeps slowly from side to side: the broom\n"
    "               turns about the upright through P, so the head stays on the ground (its lowest point is set 1.5 mm above the paving round the monk, which lies 3 cm up in the temple's frame) */\n"
    + BODY +
    "            const P=new THREE.Vector3(-.034,.124,-.006),D=new THREE.Vector3(-.02,-.094,.105).normalize(),Xb=new THREE.Vector3(-D.z,0,D.x).normalize(),Yb=D.clone().negate(),\n"
    "              q0=new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(Xb,Yb,new THREE.Vector3().crossVectors(Xb,Yb))),hg=new THREE.ConeGeometry(.024,.05,10).translate(0,-.025,0).scale(1,1,.3);\n"
    "            let m0=0;{const v=new THREE.Vector3(),pa=hg.attributes.position;for(let k=0;k<pa.count;k++)m0=Math.min(m0,v.fromBufferAttribute(pa,k).applyQuaternion(q0).y)}const o=(.0315-P.y-m0)/D.y;hg.translate(0,-o,0);\n"
    "            const br=new THREE.Group();br.position.copy(P);br.quaternion.copy(q0);rg.add(br);const hl=new THREE.Mesh(new THREE.CylinderGeometry(.0019,.0019,o+.023,6).translate(0,(.015-o-.008)/2,0),mat('#c8b27a')),bh=new THREE.Mesh(hg,mat('#7d6a45')),\n"
    "              h1=new THREE.Mesh(SPH(.0065,6,5),sk2),h2=h1.clone();h2.position.y=-.045;br.add(hl,bh,h1,h2);arm(sleeve(),new THREE.Vector3(-.006,.132,-.021),P);const la=sleeve(),L0=new THREE.Vector3(-.006,.132,.021);rg.traverse(m=>{if(m.isMesh)m.castShadow=true});\n"
    "            const QY=new THREE.Quaternion(),V=new THREE.Vector3(),sweep=t=>{QY.setFromAxisAngle(Y,t?.3*Math.sin(t*.0024):0);br.quaternion.multiplyQuaternions(QY,q0);br.updateMatrix();arm(la,L0,V.copy(h2.position).applyMatrix4(br.matrix))};\n"
    "            sweep(0);anim.push(t=>sweep(RV||PRE?0:t));\n"
    "            /* the bell rope hangs straight down from the log's end, however the log swings */\n"
    "            sk.userData.pull=()=>{const d=Y.clone().applyQuaternion(sk.getWorldQuaternion(new THREE.Quaternion()).invert());lr.position.copy(E).addScaledVector(d,-.045);lr.quaternion.setFromUnitVectors(Y,d);lr.scale.y=.09/l0};sk.userData.pull();")}

EDITS = [(OLD_MONK, NEW_MONK[a.variant])]
if a.variant == 2:
    EDITS += [
        # lmpeople: nobody strikes the bell now and then any more; the rope is hung again each frame (a tap swings the log)
        ("and the bell ringer now and then strikes the bell. A park", "and the monk by the bell tower sweeps. A park"),
        ("if(L.bg){L.ba=-1;L.bt=8+R()*20}", ""),
        ("      const X=o=>!!(o&&o.userData.rxw&&o.userData.rxw.rotationz);let lt=0;", "      let lt=0;"),
        ("          const bg=L.bg;if(!bg)continue;const sk=bg.userData.sk,rg=sk.userData.ringer;\n"
         "          /* the bell: struck now and then (as when tapped, without its rings); a tap's own swing is left alone */\n"
         "          if(X(sk)||X(bg)||X(rg))L.ba=-1;else if(L.ba<0){if((L.bt-=dt)<=0){L.ba=0;L.bt=25+R()*25}else if(sk.rotation.z||bg.rotation.z||rg&&rg.rotation.z){sk.rotation.z=bg.rotation.z=0;if(rg)rg.rotation.z=0}}\n"
         "          else{const a=L.ba+=dt,b=Math.max(0,a-1.05),sm=THREE.MathUtils.smoothstep;sk.rotation.z=a<.8?.5*sm(a,0,.8):a<1.05?.5-.63*((a-.8)/.25)**2:-.13*Math.exp(-b*6)+.2*Math.sin(b*4.5)*Math.exp(-b*1.3);bg.rotation.z=a>1.05?-.07*Math.sin(b*6)*Math.exp(-b*1.1):0;\n"
         "            if(rg)rg.rotation.z=-.2*sm(a,0,.8)*(a<1.05?1:Math.exp(-b*3));if(a>4.4)L.ba=-1}\n"
         "          /* the bell rope from the log to the ringer's hands */if(sk.userData.pull)sk.userData.pull()}",
         "          /* the bell rope hangs from the log as a tap swings it */if(L.bg)L.bg.userData.sk.userData.pull()}"),
        # a tap on the bell: the monk, sweeping, does not lean back on the rope
        ("    function rxBell(bg){const sk=bg.userData.sk;if(!sk)return;const rg=sk.userData.ringer;", "    function rxBell(bg){const sk=bg.userData.sk;if(!sk)return;"),
        ("\n          if(rg)rx(rg,'rotation','z',-.2*rxSm(0,.8,a)*(a<1.05?1:Math.exp(-(a-1.05)*3)));return a<4.4},", "return a<4.4},"),
        ("end(){rx(sk,'rotation','z',0);rx(bg,'rotation','z',0);if(rg)rx(rg,'rotation','z',0)}", "end(){rx(sk,'rotation','z',0);rx(bg,'rotation','z',0)}"),
        # personcards: his card says what he is doing
        ("person_monk:{t:'お坊さん',l:['このお寺のお坊さんです。','ときどき鐘をつきます。']}", "person_monk:{t:'お坊さん',l:['このお寺のお坊さんです。','ほうきでお寺の庭をはいています。']}"),
    ]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        sys.exit('anchor found %d times (apply after fix_lmpeople.py%s): %s' % (n, ' and fix_personcards.py' if a.variant == 2 else '', old[:90]))
    s = s.replace(old, new)
if a.check:
    print('ok: variant %d, all %d anchors found once in %s (md5 %s)' % (a.variant, len(EDITS), a.src, hashlib.md5(open(a.src, 'rb').read()).hexdigest()))
    sys.exit(0)
out = os.path.realpath(a.out)
if out == '/home/user/name-town' or out.startswith('/home/user/name-town/'):
    sys.exit('refusing to write under /home/user/name-town')
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w', encoding='utf-8').write(s)
print('wrote', out)
