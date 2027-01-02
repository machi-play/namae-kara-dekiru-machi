#!/usr/bin/env python3
"""[wheelgift] 観覧車をタップした時の小さなごほうび (was: the cabins sway one after another). The tap picks ONE cabin (the one tapped, or the nearest
to the point when a spoke or rim is tapped) and something small happens there, so the tap feels answered without colour changes or anything flashy:
  --variant 1  people inside wave: a grown-up and a child appear softly at the window on the viewer's side of that cabin, raise an arm from the
               shoulder and wave a few times (the child a little faster), lower it and fade away; 4.1 s.
               By day (clear glass) they are real little figures in the town's own figure style, sitting on the two benches turned to the window.
               At dusk and night (the glass is opaque and lit) they are dark silhouettes on the lit end window, like shadows on a blind.
  --variant 2  a balloon goes up: one balloon in that cabin's own body colour slips out of the roof hatch, its string drawn out after it, floats
               out to the viewer's side of the wheel (round the spoke the cabin hangs from, never through it), is let go and rises about one unit
               with a slow sideways sway, its string trailing, then shrinks a little and fades; 4.9 s. It rises in the wheel's fixed frame, in the
               clear slot in front of the rims and behind the legs, so the turning wheel never passes through it.
  --variant 3  both on one tap: the people wave, and 1.5 s in the balloon leaves the hatch (the child sits on the hatch side).
Each reaction is keyed per cabin, so taps on different cabins overlap; a tap on a cabin whose people are already waving is ignored, and a cabin
lets its next balloon go only once the last one is clear of the hatch. Everything made at tap time is removed and disposed at the end; the town's
seeded draws are not touched. The only build-time change is the cabin's colour kept on its pivot.
usage: fix_wheelgift.py (--check | -o OUT) --src IN --variant N   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--variant', type=int, required=True, choices=[1, 2, 3])
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
OLD = ("    /* 観覧車: the cabins sway gently one after another round the wheel, and settle */\n"
       "    function rxWheel(wh){const G=wh.userData.gond||[];rxCh(wh,3.8,G.map((g,i)=>{const d=i*.1;return [g,'rotation','z',a=>.2*Math.sin((a-d)*5.2)*rxBump(a,d,d+.35,d+1.6,d+2.6),24]}))}")
CALL = ("if(k==='wheel'){const wh=up.find(q=>q.userData.gond);if(wh){rxWheel(wh);return {bb:rxBB([wh])}}return null}",
        "if(k==='wheel'){const wh=up.find(q=>q.userData.gond);if(wh){/* [wheelgift] the cabin tapped, or the one nearest the point */const G=wh.userData.gond;rxWheel(up.find(q=>G.includes(q))||G.map(q=>[rxWP(q).distanceTo(lp),q]).sort((a,b)=>a[0]-b[0])[0][1]);return {bb:rxBB([wh])}}return null}")
CC = ("pv.scale.setScalar(1.2);pv.userData.nosnow=1;", "pv.scale.setScalar(1.2);pv.userData.nosnow=1;/* [wheelgift] its colour: its balloon is this colour, its passengers wear another */pv.userData.cc=G[q%4];")

# people wave. Lengths are in the cabin's own frame (the pivot, scaled 1.2): the end windows are at z = +-.085, the waist (floor) at y = -.1627, the benches' seats 9.5 mm above it at x = +-.06
WAVE = r"""    /* [wheelgift] 観覧車: the people in a cabin wave from its window on the viewer's side, and are gone again (4.1 s). F is a frame in the cabin whose +z is that window.
       By day: a grown-up and a child in the town's figure style (legs, capsule body, head; arms on shoulder pivots), sitting on the benches turned to the window, drawn before the clear glass.
       At dusk and night the glass is opaque and lit, so they are flat dark silhouettes 1.2 mm in front of the end window (behind its frame, mullion and waist bar, which stand prouder);
       the arm lies .4 mm behind the body and is drawn after it, so where they overlap it fails the depth test and the shadow is not doubled. The child sits on the roof hatch's side */
    function rxWhWave(g){rxGo(g,()=>{const lit=TT.time==='夜'||TT.time==='夕方',sd=g.worldToLocal(camera.position.clone()).z<0?-1:1,F=new THREE.Group(),GS=[],MS=[],P=[],YW=-.1627;
        F.rotation.y=sd>0?0:Math.PI;g.add(F);F.updateWorldMatrix(true,false);const cam=F.worldToLocal(camera.position.clone());
        const add=(par,geo,m,x,y,z,ro)=>{const me=new THREE.Mesh(geo,m);me.position.set(x,y,z);me.renderOrder=ro;me.raycast=()=>{};GS.push(geo);par.add(me);return me};
        if(lit){const m=new THREE.MeshBasicMaterial({color:'#3a281d',transparent:true,opacity:0});MS.push(m);
          [[-sd*.047,.6,1.5,.3,.15],[sd*.047,.46,2,.42,0]].forEach(([x,sc,hz,amp,dl])=>{const p=new THREE.Group();p.position.set(x,YW,.0862);F.add(p);
            const b=new THREE.Shape();b.moveTo(-.034,-.003);b.lineTo(-.034,.09);b.absarc(-.016,.09,.018,Math.PI,Math.PI/2,true);b.lineTo(-.0155,.108);b.absarc(0,.136,.032,4.207,-1.065,true);b.lineTo(.016,.108);b.absarc(.016,.09,.018,Math.PI/2,0,true);b.lineTo(.034,-.003);
            add(p,new THREE.ShapeGeometry(b,10).scale(sc,sc,1),m,0,0,0,5);
            const h=new THREE.Shape(),r=.0095,la=.046;h.moveTo(-r,0);h.lineTo(-r,-la);h.absarc(0,-la,r,Math.PI,Math.PI*2,false);h.lineTo(r,0);h.absarc(0,0,r,0,Math.PI,false);
            const arm=new THREE.Group();arm.position.set(sd*.025*sc,.094*sc,-.0004);p.add(arm);add(arm,new THREE.ShapeGeometry(h,8).scale(sc,sc,1),m,0,0,0,6);P.push({p,arm,e:sd,hz,amp,dl})})}
        else{const mk=c=>{const m=new THREE.MeshStandardMaterial({color:c,flatShading:true,roughness:.85,transparent:true,opacity:0});MS.push(m);return m},skin=mk('#f1c9a5'),C=['#e07a5f','#3d78b0','#f2a65a','#e86f9a','#69db7c','#ffb400'].filter(c=>c!==g.userData.cc),i0=Math.floor(Math.random()*C.length);
          [[-sd*.05,.56,1.5,.3,.15,C[i0]],[sd*.05,.43,2,.42,0,C[(i0+1+Math.floor(Math.random()*(C.length-1)))%C.length]]].forEach(([x,sc,hz,amp,dl,col])=>{const p=new THREE.Group();p.position.set(x,YW+.0095,.03);p.rotation.y=Math.max(-.55,Math.min(.55,Math.atan2(cam.x-x,cam.z-.03)));F.add(p);
            const top=mk(col),lg=mk(mix(col,'#2b2e36',.55));
            [-1,1].forEach(e=>add(p,new THREE.CylinderGeometry(.011*sc,.012*sc,.05*sc,6).rotateX(Math.PI/2),lg,e*.014*sc,.012*sc,.03*sc,2));/* legs out along the bench */
            add(p,new THREE.CapsuleGeometry(.033*sc,.045*sc,3,8),top,0,.0555*sc,0,2);add(p,new THREE.SphereGeometry(.032*sc,14,10),skin,0,.1405*sc,0,2);
            [-1,1].forEach(e=>{const s=new THREE.Group();s.position.set(e*.034*sc,.094*sc,0);p.add(s);add(s,new THREE.CapsuleGeometry(.0085*sc,.034*sc,3,8),top,0,-.02*sc,0,2);add(s,new THREE.SphereGeometry(.0095*sc,8,6),skin,0,-.046*sc,0,2);
              if(e===sd){s.rotation.x=-.2;P.push({p,arm:s,e,hz,amp,dl})}else s.rotation.set(-.7,0,e*.12)/* the other hand rests on the lap */})})}
        return {t0:0,f(dt,n){const a=(n-this.t0)/1000,v=rxSm(0,.45,a)*(1-rxSm(3.5,4.1,a));MS.forEach(m=>{m.opacity=v*(lit?.86:1)});
            P.forEach(o=>{const b=a-o.dl,w=Math.sin((b-.95)*o.hz*6.2832)*rxSm(.8,1.1,b)*(1-rxSm(2.7,3,b));/* the arm comes up from the shoulder, waves, and goes down */
              o.arm.rotation.z=o.e*rxSm(.4,.95,b)*(1-rxSm(2.9,3.4,b))*(2.5+o.amp*w);o.p.rotation.z=-o.e*.05*w;o.p.scale.setScalar(.93+.07*rxSm(0,.45,a))});return a<4.1},
          end(){g.remove(F);GS.forEach(q=>q.dispose());MS.forEach(m=>m.dispose())}}},(e,n)=>{if(!e.t0)e.t0=n})}
"""

# a balloon. Lengths are in the wheel's fixed frame (the group that holds the turning wheel; 1 = 10 m); l* are in the cabin's frame (x 1.2)
BAL = r"""    /* [wheelgift] 観覧車: a balloon in the cabin's colour slips out of its roof hatch and goes up (4.9 s after `wait`). It lives in the wheel's fixed frame (the turning wheel's parent).
       0-.5 s it swells out of the hatch; .5-1.3 s, still riding with the cabin, it lifts clear of the roof and floats out along the axle to the viewer's side: it goes round the pivot on a circle
       (.072-.085 from it, clear of the cross-bar and yoke) to an angle PH at least 45 deg away from the spoke the cabin hangs from, and only then crosses the spokes' plane; from 1.3 s it is let go
       with the speed it has and eases to a slow rise with a sideways sway, in the slot z = .23 in front of the rims (to .178) and behind the legs (from .278), where the wheel never reaches it.
       The string runs from the knot to the hatch until it is drawn out to its length, then trails behind the knot. A cabin lets the next one go once the last has left it */
    const rxWhB=new WeakMap();
    function rxWhBal(g,wait){const wh=g.parent,grp=wh.parent,now=performance.now();if((rxWhB.get(g)||0)>now)return;
      rxGo({},()=>{rxWhB.set(g,now+(wait+1.4)*1000);const R=.045,S=g.scale.x,L=.11,tm=TT.time,col=new THREE.Color(g.userData.cc),sd=grp.worldToLocal(camera.position.clone()).z<0?-1:1,
          mb=new THREE.MeshStandardMaterial({color:col,emissive:col,emissiveIntensity:tm==='夜'?.5:tm==='夕方'?.22:.05,roughness:.32,transparent:true,opacity:0}),ms=new THREE.MeshStandardMaterial({color:'#fbf7ee',roughness:.9,transparent:true,opacity:0}),
          B=new THREE.Group(),/* a pear: a sphere drawn in a little toward the knot */gb=new THREE.LatheGeometry([...Array(17)].map((_,i)=>{const t=i/16,an=t*Math.PI;return new THREE.Vector2(R*Math.sin(an)*(1-.2*(1-t)**1.6),-R*1.1*Math.cos(an))}),24),gk=new THREE.ConeGeometry(.0085,.013,8).translate(0,-R*1.1-.004,0),gs=new THREE.CylinderGeometry(.0026,.0026,1,5),
          hl=new THREE.Sprite(new THREE.SpriteMaterial({map:rxGlowT(),color:'#ffffff',transparent:true,depthWrite:false,opacity:0})),sg=[0,1,2,3].map(()=>new THREE.Mesh(gs,ms)),Q=[0,1,2,3,4].map(()=>new THREE.Vector3()),
          H=new THREE.Vector3(),K=new THREE.Vector3(),V=new THREE.Vector3(),P0=new THREE.Vector3(),V0=new THREE.Vector3(),U=new THREE.Vector3(),Y=new THREE.Vector3(0,1,0),last=new THREE.Vector3(),wind=(Math.random()<.5?-1:1)*(.02+Math.random()*.02),ph0=Math.random()*6.28;
        B.add(new THREE.Mesh(gb,mb),new THREE.Mesh(gk,mb),hl);B.children.forEach(m=>{m.raycast=()=>{}});hl.scale.setScalar(R*.95);B.visible=false;grp.add(B);sg.forEach(m=>{m.raycast=()=>{};m.visible=false;grp.add(m)});
        let PH=null,cut=0,free=0,tilt=0,tl=0;
        return {t0:0,f(dt,n){const a=(n-this.t0)/1000-wait;if(a<0)return true;const c=Math.cos(wh.rotation.z),s=Math.sin(wh.rotation.z),px=g.position.x*c-g.position.y*s,py=g.position.x*s+g.position.y*c,p=B.position;
            if(PH===null){const al=Math.atan2(-py,-px);PH=Math.abs(al)<.8?al+.8:0;last.set(px+S*.066,py-S*.049,0)}
            H.set(px+S*.0655,py-S*.049,0);const u=rxSm(0,.5,a);
            if(a<1.3){const w=rxSm(0,.6,(a-.5)/.8),ph=-.08+(PH+.08)*w,rho=.072+.013*w,lx=.066+(rho*Math.cos(ph)-.066)*u,ly=-.049+(rho*Math.sin(ph)+.049)*u;
              p.set(px+S*lx,py+S*ly,sd*.23*rxSm(.35,1,(a-.5)/.8))}
            else{/* let go: from the speed it had (V0, the cabin's) it eases in .45 s to a rise of .3 a second, a slow drift and a sway; a closed form in the time since, so it does not depend on the frame rate */if(!free){free=1;P0.copy(p);V0.copy(V)}
              const tf=a-1.3,q=.45*(1-Math.exp(-tf/.45));p.set(P0.x+wind*tf+(V0.x-wind)*q+.026*(Math.sin(tf*1.9+ph0)-Math.sin(ph0))*rxSm(0,.8,tf),P0.y+.3*tf+(V0.y-.3)*q,sd*.23)}
            if(n>tl&&tl)V.copy(p).sub(last).multiplyScalar(1000/(n-tl));if(n>tl){last.copy(p);tl=n}const o=rxSm(0,.15,a)*(1-rxSm(4,4.9,a)),sc=(.2+.8*u)*(1-.14*rxSm(3.9,4.9,a));mb.opacity=ms.opacity=o;B.visible=true;B.scale.setScalar(sc);
            tilt+=((a<1.3?0:Math.max(-.3,Math.min(.3,-V.x*2.2)))-tilt)*(1-Math.exp(-dt*5));B.rotation.z=tilt;
            /* a soft highlight, up and to the left as the eye sees it, just in front of the skin */
            U.copy(grp.worldToLocal(camera.position.clone())).sub(p).normalize();K.crossVectors(Y,U).normalize();hl.position.copy(U).multiplyScalar(R*1.06).addScaledVector(Y,R*.45).addScaledVector(K,-R*.34);hl.material.opacity=o*(tm==='夜'?.3:.55);
            /* the string */
            const hk=(R*1.1+.009)*sc,seg=L/4;K.set(p.x+Math.sin(tilt)*hk,p.y-Math.cos(tilt)*hk,p.z);
            if(!cut&&(a>=1.3||K.distanceTo(H)>L))cut=1;
            if(!cut)Q.forEach((q,i)=>q.lerpVectors(K,H,i/4));else{Q[0].copy(K);for(let i=1;i<5;i++){U.copy(Q[i-1]);U.y-=seg;Q[i].lerp(U,1-Math.exp(-dt*7)).sub(Q[i-1]).setLength(seg).add(Q[i-1])}}
            sg.forEach((m,i)=>{U.copy(Q[i+1]).sub(Q[i]);const l=U.length();m.visible=l>1e-4;if(!m.visible)return;m.position.copy(Q[i]).addScaledVector(U,.5);m.quaternion.setFromUnitVectors(Y,U.divideScalar(l));m.scale.set(1,l,1)});
            return a<4.9},
          end(){grp.remove(B);sg.forEach(m=>grp.remove(m));gb.dispose();gk.dispose();gs.dispose();mb.dispose();ms.dispose();hl.material.dispose()}}},(e,n)=>{e.t0=n})}
"""
HEAD = {1: "    /* 観覧車 ([wheelgift] 1): the people in the tapped cabin wave from its window */\n" + WAVE + "    function rxWheel(g){rxWhWave(g)}",
        2: "    /* 観覧車 ([wheelgift] 2): a balloon in the tapped cabin's colour goes up from it */\n" + BAL + "    function rxWheel(g){rxWhBal(g,0)}",
        3: "    /* 観覧車 ([wheelgift] 3): the people in the tapped cabin wave from its window, and let a balloon go */\n" + WAVE + BAL + "    function rxWheel(g){rxWhWave(g);rxWhBal(g,1.5)}"}
E = [CALL, CC, (OLD, HEAD[a.variant])]
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
    t = t.replace(old, new)
if a.check:
    print('ok', a.variant); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
