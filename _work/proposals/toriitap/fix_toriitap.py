#!/usr/bin/env python3
"""[toriitap] a tap on the torii.
  --variant 1: small gates rise one after another from the near side to the far, a 千本鳥居 through the big one, stand, and sink again in the same order (4.4 s)
  --variant 2: a little fox comes out from beside a pillar, trots under the gate, bows to the viewer, and goes back (4.6 s)
Everything belongs to the reaction and is gone after it. With reduced motion there is none, as for the other taps.
  python3 fix_toriitap.py --variant N --src IN.html -o OUT.html   |   --check
"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--variant', type=int, default=1, choices=[1, 2]); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); t = open(a.src, encoding='utf8').read()
def r(x, y):
    global t
    if t.count(x) != 1: sys.exit('anchor x%d: %s' % (t.count(x), x[:80]))
    t = t.replace(x, y)
GATES = r"""    /* 鳥居 [toriitap]: small gates rise one after another, from the viewer's side through the big one to the far side (千本鳥居), stand a while, and sink again in the same order.
       In the gate's own frame the way through is along x, the stone base (top .1) reaches to .55; the gates beyond it stand on the ground, all the same height at the top */
    function rxTorii(g){rxGo(g,()=>{const X=[];for(let k=0;k<19;k++){const x=-1.035+k*.115;if(Math.abs(Math.abs(x)-.55)>.03)X.push(x)}const s=g.worldToLocal(camera.position.clone()).x<0?1:-1;X.sort((p,q)=>s*(p-q));
        const M=(c,ps)=>{const m=new THREE.InstancedMesh(BGU.mergeGeometries(ps),new THREE.MeshStandardMaterial({color:c,roughness:.7,flatShading:true}),X.length);m.castShadow=m.receiveShadow=true;m.frustumCulled=false;m.userData.nosnow=1;m.raycast=()=>{};g.add(m);return m},
          C=(r0,h,y,z)=>new THREE.CylinderGeometry(r0,r0*1.12,h,8).translate(0,y+h/2,z),B=(w,h,d,y)=>new THREE.BoxGeometry(w,h,d).translate(0,y+h/2,0),
          ms=[M('#e2412f',[C(.02,.56,0,-.2),C(.02,.56,0,.2),B(.026,.03,.47,.44),B(.036,.03,.54,.54)]),M('#2a2a2a',[C(.027,.04,0,-.2),C(.027,.04,0,.2),B(.046,.024,.58,.568)])],m4=new THREE.Matrix4();
        return {t0:0,f(dt,n){const a=(n-this.t0)/1000;X.forEach((x,i)=>{const u=a-i*.06,up=Math.min(1,u/.34),dn=Math.min(1,Math.max(0,(u-2.9)/.3)),k=u<=0?0:(1+2.2*(up-1)**3+1.2*(up-1)**2)*(1-dn*dn),on=Math.abs(x)<.55;
              m4.makeScale(Math.min(1,k*2),Math.max(1e-4,k*(on?1:1.169)),Math.min(1,k*2)).setPosition(x,on?.1:0,0);ms.forEach(m=>m.setMatrixAt(i,m4))});ms.forEach(m=>{m.instanceMatrix.needsUpdate=true});return a<4.35},
          end(){ms.forEach(m=>{g.remove(m);m.geometry.dispose();m.material.dispose();m.dispose()})}}},(e,n)=>{if(!e.t0)e.t0=n})}
"""
FOX = r"""    /* 鳥居 [toriitap]: a little fox comes out from beside a pillar, trots to the middle under the gate, turns to the viewer and bows, then trots back. In the gate's own frame the pillars
       stand at z -.45 and .45, and the stone base's top is at .1. The fox is built facing +x: F the whole, bd what bows (about the hind feet), hd the head, tl the tail, lg the legs: each a hip (its thigh well inside the body)
       with a knee, .078 from hip to sole. It trots by diagonal pairs, its steps as long as the way it covers, so no foot slides; the foot that swings forward is lifted by its knee */
    function rxTorii(g){rxGo(g,()=>{const MT=c=>new THREE.MeshStandardMaterial({color:c,roughness:.8}),or=MT('#e58a3c'),wh=MT('#fff6ea'),dk=MT('#3a2a24'),ms=[or,wh,dk],F=new THREE.Group(),bd=new THREE.Group(),hd=new THREE.Group(),tl=new THREE.Group(),gs=[],
          A=(p,ge,m,x,y,z)=>{const o=new THREE.Mesh(ge,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;o.userData.nosnow=1;o.raycast=()=>{};p.add(o);gs.push(ge);return o},E=(a,b,c)=>new THREE.SphereGeometry(1,16,12).scale(a,b,c),K=(r,h,n=12)=>new THREE.ConeGeometry(r,h,n);
        g.add(F);F.add(bd);bd.position.set(-.05,.02,0);A(bd,E(.072,.042,.038),or,.05,.065,0);A(bd,E(.034,.04,.03),wh,.103,.063,0);
        hd.position.set(.112,.118,0);bd.add(hd);A(hd,E(.041,.036,.042),or,0,0,0);A(hd,E(.026,.02,.034),wh,.021,-.014,0);A(hd,K(.02,.05),or,.05,-.008,0).rotation.z=-Math.PI/2;A(hd,E(.007,.006,.007),dk,.075,-.007,0);
        [-1,1].forEach(s=>{A(hd,K(.017,.046,8),or,-.008,.047,s*.024).rotation.x=s*.18;A(hd,K(.009,.03,8),dk,.0035,.044,s*.0245).rotation.x=s*.18;A(hd,E(.0055,.0075,.0045),dk,.033,.008,s*.021)});
        tl.position.set(-.015,.075,0);bd.add(tl);A(tl,E(.062,.026,.026),or,-.052,.022,0).rotation.z=-.45;A(tl,E(.026,.019,.019),wh,-.102,.046,0).rotation.z=-.45;
        const lg=[[0,-1],[0,1],[1,-1],[1,1]].map(([f,s])=>{const l=new THREE.Group(),kn=new THREE.Group(),c=f?dk:or;l.position.set(f?.1:.005,.058,s*.02);kn.position.y=-.038;bd.add(l);l.add(kn);l.userData.kn=kn;
            A(l,f?E(.017,.026,.013):E(.023,.029,.014),or,0,-.003,0);A(l,new THREE.CylinderGeometry(.0115,.0095,.036,10),or,0,-.02,0);A(kn,E(.0112,.0105,.0112),c,0,0,0);A(kn,new THREE.CylinderGeometry(.0095,.008,.032,10),c,0,-.016,0);A(kn,E(.0135,.007,.0105),c,.004,-.033,0);return l});
        const e=g.worldToLocal(camera.position.clone()),yv=Math.atan2(-e.z,e.x),sd=new THREE.Vector3(1,0,0).applyQuaternion(camera.quaternion).transformDirection(g.matrixWorld.clone().invert()).z>0?-1:1,Z0=sd*.31,yi=sd*Math.PI/2,yo=-yi,tn=(a,b,u)=>{let d=b-a;d-=Math.PI*2*Math.round(d/Math.PI/2);return a+d*u};
        return {t0:0,f(dt,n){const a=(n-this.t0)/1000,s=rxSm(0,.28,a)*(1-rxSm(4.3,4.58,a)),go=rxSm(.25,1.15,a),bk=rxSm(3.4,4.3,a),ph=4*Math.PI*(go+bk),w=Math.min(1,8*go*(1-go)+8*bk*(1-bk)),sw=.38*w*Math.sin(ph);
            F.visible=s>.01;F.scale.setScalar(Math.max(.01,s)*1.35);F.position.set(0,.1-.078*F.scale.y*(1-Math.cos(sw)),Z0*(1-go)+Z0*bk);
            F.rotation.y=a<2.9?tn(yi,yv,rxSm(1.1,1.45,a)):tn(yv,yo,rxSm(3.05,3.4,a));
            const bw=rxBump(a,1.6,1.95,2.3,2.7),be=.34*bw;bd.rotation.z=-be;hd.rotation.z=-.45*bw+w*.05*Math.sin(ph*2);
            /* the bow: the forelegs reach forward along the ground as the chest comes down, the hind feet stay where they stand */
            const hx=(x)=>x*Math.cos(be)+.058*Math.sin(be),hy=(x)=>.02+.058*Math.cos(be)-x*Math.sin(be),T=[-Math.atan2(hx(.005)-.005,hy(.005)),Math.acos(Math.min(1,hy(.1)/.078))];
            lg.forEach((l,i)=>{const d=i===0||i===3?1:-1;l.rotation.z=d*sw+T[i>1?1:0]+be;l.userData.kn.rotation.z=-.95*w*Math.max(0,d*Math.cos(ph))});
            tl.rotation.y=.35*Math.sin(a*(a>2.6&&a<3.1?24:6));tl.rotation.z=-.25*bw;return a<4.6},
          end(){g.remove(F);gs.forEach(x=>x.dispose());ms.forEach(m=>m.dispose())}}},(e,n)=>{if(!e.t0)e.t0=n})}
"""
r("    /* the landmark part a tap is on, if it reacts: {n, bb} */\n", (GATES if a.variant == 1 else FOX) + "    /* the landmark part a tap is on, if it reacts: {n, bb} */\n")
r("      if(k==='clock'){const F=[];world.traverse(", "      if(k==='torii'){rxTorii(top);return {bb:rxBox(top,.72)}}\n      if(k==='clock'){const F=[];world.traverse(")
if a.check: print('ok')
else:
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refused')
    open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)
