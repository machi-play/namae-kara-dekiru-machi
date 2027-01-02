#!/usr/bin/env python3
"""stageinst: the open-air stage's band instruments built properly (user: 「ピアノとドラムが少し雑なので、もう少しちゃんと作って」),
and the stage roof's four posts standing on the ground (user: 「この柱が浮いている」).

  --variant 1  ドラムセットとキーボード: a full drum kit (bass drum on its side, snare on a stand, two rack toms, floor tom, hi-hat,
               crash and ride on boom stands, drum stool) with the drummer seated and playing (sticks land on the drums and cymbals),
               and a red stage keyboard on a double-tier X-stand with key strips, the keyboardist's hands on the keys.
  --variant 2  グランドピアノ: the same kit; in place of the keyboard a black grand piano (curved case, lid propped open, keys,
               music desk, lyre, bench) with the pianist seated at it.
  --pillar-only  only the roof posts (also part of both variants).

Every anchor must match exactly once. usage: fix_stageinst.py (--variant N | --pillar-only) [--check] [--src IN] [-o OUT]"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

# ---- the roof's posts: down to the ground slab, the back two set behind the side treads ----
PIL = [
 ("const tr='#c9ccd1';[[-.66,-.88],[.66,-.88],[-.66,-.36],[.66,-.36]].forEach(([px,pz])=>{B(.05,.82,.05,tr,px,.16,pz)});\n"
  "        B(1.38,.06,.06,tr,0,.98,-.36);B(1.38,.06,.06,tr,0,.98,-.88);[-.66,.66].forEach(px=>B(.06,.06,.58,tr,px,.98,-.62));",
  "/* [stageinst] the four posts stand on the ground slab beside the deck (they half overhung its edge and ended in the air at its top), the back two just behind the side treads, clear of them */\n"
  "        const tr='#c9ccd1';[[-.66,-.9],[.66,-.9],[-.66,-.36],[.66,-.36]].forEach(([px,pz])=>{B(.05,.95,.05,tr,px,.03,pz)});\n"
  "        B(1.38,.06,.06,tr,0,.98,-.36);B(1.38,.06,.06,tr,0,.98,-.9);[-.66,.66].forEach(px=>B(.06,.06,.6,tr,px,.98,-.63));"),
]

# ---- the instruments: the old block from the comment's tail to the amps ----
OLD_A = (": a drum kit (bass drum on its side with a printed head, snare, two cymbals on stands), a keyboard on an X-stand, a mic stand for the singer, amps at the back */\n"
         "        {const kick=add(")
OLD_B = "[-.5,.5].forEach(ax=>{B(.14,.12,.08,'#26282e',ax,.18,-.8);B(.11,.07,.004,'#3a3d45',ax,.2,-.758,{},false)})}"
KEEP = ("rod(-.3,.18,-.5,-.3,.33,-.5,.004,'#2b2e36');rod(-.3,.33,-.5,-.3,.35,-.54,.004,'#2b2e36');add(SPH(.012,10,8),'#9aa0a8',-.3,.355,-.545);CY(.03,.03,.006,10,'#2b2e36',-.3,.18,-.5);\n"
        "          [-.5,.5].forEach(ax=>{B(.14,.12,.08,'#26282e',ax,.18,-.8);B(.11,.07,.004,'#3a3d45',ax,.2,-.758,{},false)})")

KIT = r"""
        {/* [stageinst] sized to the band (a person is .2 tall, so 1 cm of a real kit is about .0012 here; the parts are drawn about a fifth larger so they read from the crowd).
            The band made above are, in order, the singer, the drummer and the keys player. Every fixed part is gathered by finish into one mesh per finish */
          const V3=THREE.Vector3,F0=.18/* the deck's top */,[,dr,kp]=g.children.filter(o=>o.userData.person),KM=new Map(),
            FIN={shell:['#c41e3a',{roughness:.35,metalness:.25,flatShading:false}],head:['#f3efe4',{flatShading:false}],chrome:['#d2d6dc',{roughness:.25,metalness:.75,flatShading:false}],
              stand:['#b9bec6',{roughness:.3,metalness:.7,flatShading:false},false],gold:['#d8ad45',{roughness:.3,metalness:.6,flatShading:false}],black:['#1d1e24',{}],
              red:['#c8202f',{roughness:.4}],piano:['#121216',{roughness:.2,metalness:.15}],wood:['#c99a5b',{}]},
            put=(k,geo)=>{if(!KM.has(k))KM.set(k,[]);KM.get(k).push(geo.index?geo.toNonIndexed():geo)},
            rodG=(a,b,r,n=6)=>{const A=new V3(...a),Bv=new V3(...b),d=Bv.clone().sub(A);return new THREE.CylinderGeometry(r,r,d.length(),n).applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new V3(0,1,0),d.normalize())).translate((A.x+Bv.x)/2,(A.y+Bv.y)/2,(A.z+Bv.z)/2)},
            mk=(x,y,z,rx=0,rz=0)=>new THREE.Matrix4().compose(new V3(x,y,z),new THREE.Quaternion().setFromEuler(new THREE.Euler(rx,0,rz)),new V3(1,1,1)),
            /* a drum on its axis (local y): two heads, the shell between them and a hoop at each end */
            drum=(r,h,M,sk='shell')=>{put('head',new THREE.CylinderGeometry(r*.985,r*.985,h,16).applyMatrix4(M));put(sk,new THREE.CylinderGeometry(r,r,h*.84,16,1,true).applyMatrix4(M));
              [-1,1].forEach(e=>put('chrome',new THREE.TorusGeometry(r*1.004,.0016,4,16).rotateX(Math.PI/2).translate(0,e*h*.46,0).applyMatrix4(M)))},
            /* a cymbal: a thin cone with its bell, centre at the origin */
            cym=r=>BGU.mergeGeometries([new THREE.CylinderGeometry(r*.22,r,.0035,18),new THREE.CylinderGeometry(r*.07,r*.22,.004,10).translate(0,.0037,0)].map(q=>q.toNonIndexed())),
            /* a stand: a centre tube on three splayed legs whose feet rest on the deck */
            tri=(x,z,y1,a0=0,s=.026)=>{put('stand',rodG([x,F0+.02,z],[x,y1,z],.0022));for(let i=0;i<3;i++){const a=a0+i*2.094;put('stand',rodG([x+s*Math.cos(a),F0+.0015,z+s*Math.sin(a)],[x,F0+.03,z],.0018))}},
            /* where a stick lands: a point on a drum's or cymbal's top (local x, y, z) carried by its matrix */
            on=(M,x,y,z)=>new V3(x,y,z).applyMatrix4(M),
            /* a player sat on a seat whose top is at y (marked seated, as the town's sitters are), the figure's legs bent: thighs forward on the seat, shins down to the feet's heights fy ([right, left]) */
            sit=(p,y,fy)=>{p.userData.sit=1/* kept on its seat when the town sets its people on the ground */;p.position.y=y-.051;p.children.slice(0,2).forEach((l,i)=>{const L=y-fy[i]+.012;l.geometry.dispose();l.geometry=new THREE.CylinderGeometry(.012,.012,.055,6).rotateX(Math.PI/2);l.position.set((i?1:-1)*.014,.063,.022);
              const s=new THREE.Mesh(new THREE.CylinderGeometry(.011,.012,L,6),l.material);s.position.set((i?1:-1)*.014,.063-L/2,.048);s.castShadow=true;p.add(s)})},
            /* two arms for a player (e: 1 left, -1 right): shoulder (yaw, then pitch), elbow, wrist; a drummer's hand holds a stick, whose tip is what is aimed */
            arm=(p,e,stick)=>{const S=new THREE.Group();S.rotation.order='YXZ';S.position.set(e*.037,.15,0);p.add(S);const m=p.children[2].material,M=(geo,mm,y,q)=>{const o=new THREE.Mesh(geo,mm);o.position.y=y;o.castShadow=true;q.add(o)};
              M(new THREE.CapsuleGeometry(.0085,.0315,3,8),m,-.02,S);const El=new THREE.Group();El.position.y=-.04;S.add(El);M(new THREE.CapsuleGeometry(.0078,.0275,3,8),m,-.018,El);
              const W=new THREE.Group();W.position.y=-.036;El.add(W);M(SPH(.0095,10,8),mat('#f1c9a5'),0,W);let T=W;
              if(stick){M(new THREE.CylinderGeometry(.0017,.0022,.056,6),mat('#e9d3a2',{flatShading:false}),-.018,W);T=new THREE.Object3D();T.position.y=-.046;W.add(T)}return {S,El,W,T}},
            pose=(R,q)=>{R.S.rotation.y=q[0];R.S.rotation.x=q[1];R.El.rotation.x=q[2];R.W.rotation.x=q[3]},
            tip=R=>{const v=new V3();for(let n=R.T;n!==g;n=n.parent){n.updateMatrix();v.applyMatrix4(n.matrix)}return v},
            /* the arm's angles that bring its tip to tg, for the first wrist angle of ws that reaches it (a few hundred tries, once, at build) */
            solve=(R,tg,ws)=>{let best=null;ws.forEach(w=>{let q=[0,-1,-1.2,w];const f=c=>c[2]>0||c[2]<-2.6||c[1]<-2.8||c[1]>.5?1e9:(pose(R,c),tip(R).distanceToSquared(tg));let v=f(q);
                for(let st=.3;st>3e-4;st/=2)for(let ok=1,it=0;ok&&it<60;it++){ok=0;for(let i=0;i<3;i++)for(const s of [-st,st]){const c=q.slice();c[i]+=s;const u=f(c);if(u<v){v=u;q=c;ok=1}}}
                if(!best||v<best[1]-1e-7)best=[q,v]});return best[0]},
            ease=u=>u*u*(3-2*u),lerp4=(a,b,u)=>a.map((x,i)=>x+(b[i]-x)*u),
            /* the stroke under way at slot s of a 16-slot loop: [this hit, the next, how far between, slots between] */
            seg=(hs,s)=>{const n=hs.length;let k=n-1;for(let i=0;i<n;i++)if(hs[i][0]<=s)k=i;let s0=hs[k][0],s1=k+1<n?hs[k+1][0]:hs[0][0]+16;if(s<s0){s0-=16;s1-=16}return [hs[k][1],hs[(k+1)%n][1],(s-s0)/(s1-s0),s1-s0]},
            /* a stick lifts between two hits and comes down exactly on the next */
            hit=(R,hs,s)=>{const [a,b,u,n]=seg(hs,s),L=Math.sin(Math.PI*u)*Math.min(.7,.3*n),q=lerp4(a,b,ease(u));q[3]-=L;q[2]-=L*.4;pose(R,q)},
            /* a keys player's hand: P, its places on the keys ([pressed, lifted] poses), the next one every per slots, pressed on the slot */
            keys=(R,P,s,per)=>{const k=Math.floor(s/per),u=s/per-k,a=P[k%P.length],b=P[(k+1)%P.length],e=ease(u);pose(R,lerp4(lerp4(a[0],b[0],e),lerp4(a[1],b[1],e),Math.sin(Math.PI*u)))},
            hand=(R,x,y,z)=>[solve(R,new V3(x,y,z),[0]),solve(R,new V3(x,y+.009,z),[0])],
            /* the keys of a keyboard, white with grey joints and the black keys at the far end, drawn once per size; the near edge is the texture's top */
            ktx=n=>{const c=document.createElement('canvas');c.width=512;c.height=64;const x=c.getContext('2d'),w=512/n;x.fillStyle='#f7f5ef';x.fillRect(0,0,512,64);x.fillStyle='#8f8f8f';
              for(let i=1;i<n;i++)x.fillRect(i*w-1,0,2,64);x.fillStyle='#16161a';for(let i=0;i<n-1;i++)if([0,1,3,4,5].includes(i%7))x.fillRect((i+1)*w-w*.3,24,w*.6,40);
              const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return new THREE.MeshStandardMaterial({map:t,roughness:.45})},
            kplane=(m,w,d,M)=>add(new THREE.PlaneGeometry(w,d).rotateX(-Math.PI/2).applyMatrix4(M),m,0,0,0,{},false);
          /* the drum stool and the drummer on it, the right foot on the bass drum's pedal */
          put('black',new THREE.CylinderGeometry(.025,.025,.012,14).translate(0,.234,-.722));tri(0,-.722,.228,.5,.028);
          dr.position.z=-.72;sit(dr,.24,[F0+.004,F0]);
          /* bass drum on its side, front head plain; spurs to the deck; the pedal under the right foot, its beater swinging onto the batter head */
          const KD=mk(0,.2243,-.615,Math.PI/2);drum(.042,.05,KD);[-1,1].forEach(e=>put('stand',rodG([e*.036,.21,-.6],[e*.066,F0+.0016,-.572],.0022)));
          put('black',new THREE.BoxGeometry(.016,.004,.042).translate(-.014,F0+.002,-.671));put('stand',rodG([-.014,F0,-.648],[-.014,.205,-.648],.0022));
          const bt=new THREE.Group();bt.position.set(-.014,.205,-.648);g.add(bt);[[new THREE.CylinderGeometry(.0014,.0014,.028,5).translate(0,.014,0),'#9aa0a8'],[SPH(.005,10,8).translate(0,.028,0),'#f3efe4']].forEach(([q,c])=>bt.add(new THREE.Mesh(q,mat(c))));
          /* two rack toms on a holder on the bass drum, tilted to the drummer; the floor tom on three legs at the right; the snare on its stand between the knees */
          const T1=mk(.032,.32,-.624,-.35),T2=mk(-.033,.322,-.622,-.35),FT=mk(-.088,.252,-.665),SN=mk(.058,.282,-.665);
          drum(.025,.03,T1);drum(.027,.032,T2);drum(.033,.045,FT);drum(.029,.02,SN,'chrome');
          put('chrome',rodG([0,.265,-.615],[0,.302,-.618],.0026));[-1,1].forEach(e=>put('chrome',rodG([0,.302,-.618],[e*.012,.306,-.62],.002)));
          for(let i=0;i<3;i++){const a=1+i*2.094;put('stand',rodG([-.088+.035*Math.cos(a),.245,-.665+.035*Math.sin(a)],[-.088+.05*Math.cos(a),F0+.0016,-.665+.05*Math.sin(a)],.0018))}
          tri(.058,-.665,.272,.52);put('stand',new THREE.TorusGeometry(.018,.0015,4,12).rotateX(Math.PI/2).translate(.058,.271,-.665));
          /* hi-hat at the left: two cymbals face to face on their stand, the pedal toward the drummer */
          tri(.118,-.68,.33,.3);put('gold',cym(.028).rotateX(Math.PI).translate(.118,.314,-.68));const HH=mk(.118,.3215,-.68);put('gold',cym(.028).applyMatrix4(HH));put('black',new THREE.BoxGeometry(.012,.003,.03).translate(.118,F0+.0015,-.705));
          /* ride at the right on a boom stand; crash at the left on its own boom (its own mesh: it sways when struck) */
          const RD=mk(-.118,.35,-.605,-.2,-.15);tri(-.15,-.575,.315,.9);put('stand',rodG([-.15,.315,-.575],[-.118,.346,-.605],.002));put('gold',cym(.04).applyMatrix4(RD));
          tri(.138,-.578,.33,0);put('stand',rodG([.138,.33,-.578],[.105,.368,-.6],.002));const cr=add(cym(.034),FIN.gold[0],.105,.372,-.6,FIN.gold[1]);cr.rotation.set(-.25,0,.15);cr.updateMatrix();
          /* the drummer's hands: right on the ride, the second rack tom and the floor tom; left on the crash, the snare, the hi-hat and the first rack tom */
          const RA=arm(dr,-1,1),LA=arm(dr,1,1),WS=[-.9,-.6,-1.2,-.3],
            P={ride:solve(RA,on(RD,.028,.0018,-.01),WS),t2:solve(RA,on(T2,-.004,.018,-.004),WS),ft:solve(RA,on(FT,.008,.0245,-.006),WS),
              crash:solve(LA,on(cr.matrix,-.012,.0018,-.02),WS),sn:solve(LA,on(SN,-.006,.0122,-.006),WS),hh:solve(LA,on(HH,-.012,.0022,-.01),WS),t1:solve(LA,on(T1,.004,.017,-.004),WS)},
            RH=[0,1,2,3,4,5,6,7,8,9,10,11].map(k=>[k,P.ride]).concat([[12,P.t2],[14,P.ft]]),LH=[[0,P.crash],[2,P.sn],[4,P.hh],[6,P.sn],[8,P.hh],[10,P.sn],[13,P.t1],[15,P.sn]],KK=[[0],[3],[8],[11]];
"""

KB = r"""
          /* the keys: a red stage keyboard on a double-tier X-stand (the lower one played, a black one above it, tilted to the player); the player stands at it, hands on the lower keys */
          const KT=ktx(36);put('red',new THREE.BoxGeometry(.2,.016,.056).translate(.3,.246,-.549));kplane(KT,.19,.024,mk(.3,.2555,-.564));
          put('black',new THREE.BoxGeometry(.19,.003,.028).translate(.3,.2555,-.536));for(let i=0;i<5;i++)put('chrome',new THREE.CylinderGeometry(.0022,.0022,.003,8).translate(.22+i*.012,.2585,-.534));put('black',new THREE.BoxGeometry(.028,.003,.012).translate(.36,.2585,-.534));
          const UP=mk(.3,.292,-.512,-.22);put('black',new THREE.BoxGeometry(.2,.014,.05).applyMatrix4(UP));kplane(KT,.19,.02,new THREE.Matrix4().makeTranslation(0,.0072,-.014).premultiply(UP));
          [.235,.365].forEach(x=>{put('stand',rodG([x,F0+.0035,-.58],[x,F0+.0035,-.518],.0035));put('stand',rodG([x,.2355,-.575],[x,.2355,-.523],.003));put('stand',rodG([x,.2355,-.53],[x,.283,-.505],.003))});
          put('stand',rodG([.235,F0+.004,-.549],[.365,.2355,-.549],.0035));put('stand',rodG([.365,F0+.004,-.549],[.235,.2355,-.549],.0035));put('black',SPH(.005,10,8).translate(.3,.208,-.549));
          const KL=arm(kp,1),KR=arm(kp,-1),PL=[hand(KL,.33,.2662,-.567),hand(KL,.345,.2662,-.567)],PR=[hand(KR,.255,.2662,-.567),hand(KR,.27,.2662,-.567)];
"""

PIANO = r"""
          /* the keys: a black grand piano at stage left, its keyboard toward the middle and its lid propped open toward the crowd; the pianist sits on a bench at it */
          {const X0=.255,Z0=-.65,Y0=.27,RH=.045,sh=new THREE.Shape();sh.moveTo(0,0);sh.lineTo(0,.18);sh.lineTo(.05,.18);sh.bezierCurveTo(.11,.18,.12,.09,.19,.07);sh.quadraticCurveTo(.255,.055,.25,0);sh.lineTo(0,0);
            const P0=sh.getPoints(10).filter((p,i,a)=>!i||p.distanceTo(a[i-1])>1e-6);if(P0[P0.length-1].distanceTo(P0[0])<1e-6)P0.pop();const sg=THREE.ShapeUtils.isClockWise(P0)?1:-1,
              /* the outline moved inward by d (the rim's inside, the soundboard, the iron frame) */
              off=d=>P0.map((p,i)=>{const a=P0[(i+P0.length-1)%P0.length],b=P0[(i+1)%P0.length],n=new THREE.Vector2(p.y-a.y,a.x-p.x).normalize().add(new THREE.Vector2(b.y-p.y,p.x-b.x).normalize()).normalize();return p.clone().addScaledVector(n,d*sg)}),
              flat=(pts,y)=>new THREE.ShapeGeometry(new THREE.Shape(pts.map(p=>new THREE.Vector2(p.x,-p.y)))).rotateX(-Math.PI/2).translate(X0,y,Z0),
              rim=new THREE.Shape(P0);rim.holes.push(new THREE.Path(off(.007)));
            put('piano',new THREE.ExtrudeGeometry(rim,{depth:RH,bevelEnabled:false,curveSegments:10}).rotateX(Math.PI/2).translate(X0,Y0+RH,Z0));put('piano',new THREE.ShapeGeometry(new THREE.Shape(P0)).rotateX(Math.PI/2).translate(X0,Y0,Z0));
            put('wood',flat(off(.007),Y0+RH-.022));put('gold',flat(off(.03),Y0+RH-.018));
            /* the lid, hinged along the straight side, and the stick that props it */
            put('piano',new THREE.ExtrudeGeometry(new THREE.Shape(P0),{depth:.003,bevelEnabled:false,curveSegments:10}).rotateX(Math.PI/2).translate(0,.003,0).applyMatrix4(mk(X0,Y0+RH,Z0,-.42)));
            put('piano',rodG([X0+.087,Y0+RH,Z0+.1615],[X0+.087,Y0+RH+.0625,Z0+.14],.0018));
            /* keyboard: key bed, the keys, a cheek at each end; the music desk on the front rail */
            put('piano',new THREE.BoxGeometry(.03,.018,.18).translate(X0-.015,Y0+.009,Z0+.09));kplane(ktx(52),.156,.028,mk(X0-.015,Y0+.0195,Z0+.09).multiply(new THREE.Matrix4().makeRotationY(Math.PI/2)));
            [.006,.174].forEach(w=>put('piano',new THREE.BoxGeometry(.03,.009,.012).translate(X0-.015,Y0+.0225,Z0+w)));
            put('piano',new THREE.BoxGeometry(.003,.032,.085).translate(0,.016,0).applyMatrix4(mk(X0+.0035,Y0+RH,Z0+.09,0,-.3)));
            /* three legs on brass casters, the pedal lyre under the keyboard */
            [[.025,.02],[.025,.16],[.21,.035]].forEach(([u,w])=>{put('piano',new THREE.CylinderGeometry(.007,.0055,Y0-F0-.004,8).translate(X0+u,(Y0+F0+.004)/2,Z0+w));put('gold',SPH(.004,10,8).translate(X0+u,F0+.004,Z0+w))});
            [.08,.1].forEach(w=>put('piano',rodG([X0+.03,Y0,Z0+w],[X0+.03,.19,Z0+w],.002)));put('piano',new THREE.BoxGeometry(.012,.01,.03).translate(X0+.03,.188,Z0+.09));
            [.08,.09,.1].forEach(w=>put('gold',new THREE.BoxGeometry(.012,.003,.005).translate(X0+.018,.187,Z0+w)));
            /* the bench */
            put('piano',new THREE.BoxGeometry(.048,.008,.1).translate(.175,.231,-.56));[[-1,-1],[-1,1],[1,-1],[1,1]].forEach(([a,b])=>put('piano',new THREE.BoxGeometry(.005,.051,.005).translate(.175+a*.019,F0+.0255,-.56+b*.044)))}
          kp.position.set(.18,0,-.56);kp.rotation.y=Math.PI/2;sit(kp,.235,[F0,F0]);
          const KL=arm(kp,1),KR=arm(kp,-1),PL=[hand(KL,.236,.3005,-.605),hand(KL,.236,.3005,-.59)],PR=[hand(KR,.236,.3005,-.53),hand(KR,.236,.3005,-.515)];
"""

TAIL = r"""
          KM.forEach((gs,k)=>add(BGU.mergeGeometries(gs),FIN[k][0],0,0,0,FIN[k][1],FIN[k][2]!==false));
          /* the band plays on the crowd's beat (they jump once every sin(t*.012) turn): sixteen eighth-note slots, the kick on 1, 4, 9 and 12, the crash swaying after it is struck */
          const E8=Math.PI/.012;anim.push(t=>{const s=(t/E8)%16;hit(RA,RH,s);hit(LA,LH,s);bt.rotation.x=.09-.6*Math.sin(Math.PI*seg(KK,s)[2]);
            const tt=s*E8/1000;cr.rotation.z=.15+.1*Math.exp(-tt*2.5)*Math.sin(tt*15);keys(KL,PL,s,4);keys(KR,PR,s,2)})}
          """


def build(src, variant):
    s = src
    for a, b in PIL:
        if s.count(a) != 1:
            sys.exit('anchor x%d: %s' % (s.count(a), a[:70]))
        s = s.replace(a, b)
    if variant:
        i, j = s.count(OLD_A), s.count(OLD_B)
        if i != 1 or j != 1:
            sys.exit('instrument anchors x%d x%d' % (i, j))
        a = s.index(OLD_A); b = s.index(OLD_B) + len(OLD_B)
        if KEEP not in s[a:b]:
            sys.exit('mic stand / amps not found in the old block')
        head = (": a full drum kit with the drummer seated and playing, " + ("a stage keyboard on a double-tier stand" if variant == 1 else "a grand piano with the pianist at it")
                + ", a mic stand for the singer, amps at the back */")
        s = s[:a] + head + KIT + (KB if variant == 1 else PIANO) + TAIL + KEEP + ';' + s[b:]
    return s


ap = argparse.ArgumentParser()
ap.add_argument('--variant', type=int, choices=[1, 2])
ap.add_argument('--pillar-only', action='store_true')
ap.add_argument('--src', default=MAIN)
ap.add_argument('-o')
ap.add_argument('--check', action='store_true')
a = ap.parse_args()
src = open(a.src, encoding='utf-8').read()
if a.check:
    for v in (0, 1, 2):
        build(src, v)
    print('check ok: --pillar-only, --variant 1, --variant 2 all apply to', a.src)
    sys.exit(0)
if bool(a.variant) == a.pillar_only:
    sys.exit('give --variant N or --pillar-only')
if not a.o:
    sys.exit('need -o OUT')
out = os.path.realpath(a.o)
if out.startswith(os.path.realpath('/home/user/name-town') + os.sep):
    sys.exit('refusing to write under /home/user/name-town')
open(out, 'w', encoding='utf-8').write(build(src, a.variant or 0))
print('wrote', out)
