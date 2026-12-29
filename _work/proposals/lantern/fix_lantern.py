#!/usr/bin/env python3
"""[lantern] 灯台のガラスの中を見せる (12/29: 「灯台のガラスの中をみせる案」, the user's sheet of six lighthouses; and 「タップしても光っているように見えない」).
Before: the lantern was one solid pale-blue drum under the red roof, the gallery had posts but no rail, and a tap by day laid a faint additive glow inside the roof
(it could not be seen against the daylight, and only a tap on the roof itself found the place).
Now the lantern room (灯室) is glazed: a low dark base wall, eight dark glazing bars, clear glass all round, a dark head ring under the roof, and inside it the lamp:
a tall barrel lens (フレネルレンズ) with brass bands on a pedestal, pale gold by day and lit warm at dusk and at night. The gallery has a top rail and a knee rail;
the roof has a ball finial. A tap anywhere on the lighthouse makes the lens itself flash twice, with a warm glow drawn over everything (by day and by night; at night the beam sweeps as before).
  --variant 1  灯室だけ: the glazed lantern room, the lens, the rails and the finial
  --variant 2  灯室＋塔の窓: variant 1, and two small square windows up the tower on the door's side (the stair's windows), lit at night
  --variant 3  シンプル (12/29, after the user's own picture): no see-through glass; the lantern is one softly glowing drum with dark bars, the gallery with rails,
               a wider roof with a small spike, and two plain blue windows on the tower. A tap makes the drum flash twice.
               Its colours are given: --frame (bars, rings, rails, posts, gallery floor, spike), --roof, --lens (the glass by day)
usage: fix_lantern.py --variant 1|2|3 (--check | [--src IN] -o OUT)   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
OLD_L = "        cyl(.18,.18,.3,10,x,gy+.06,z,lit?winLit:'#bfe6f5',lit?emis:{roughness:.2});\n"
NEW_L = r"""        /* [lantern] the lantern room (灯室): a low dark base wall, eight glazing bars, clear glass all round and a dark head ring under the roof; inside, the lamp: a barrel lens
           (フレネルレンズ) with brass bands on a pedestal, pale gold by day, lit warm at dusk and at night. Meshes of their own that keep no snow (they stand under the roof) */
        /* one group for the whole top of the lighthouse (the lantern room and, below, its roof), so that it comes down and bounces in one piece with the tower when the town is made:
           each mesh of its own would drop by itself, and the roof alone, starting 2.6 above the ground, was at the very limit of what the reveal leaves standing in the sky */
        const LG=new THREE.Group();LG.userData.nosnow=1;world.add(LG);{
          const LM=(geo,c,o,cast=true)=>{const m=new THREE.Mesh(geo,mat(c,o));m.castShadow=cast;m.receiveShadow=true;m.userData.nosnow=1;LG.add(m);return m},dk='#353c47',ly=gy+.06,TAU=Math.PI*2;
          LM(TR(new THREE.CylinderGeometry(.19,.19,.05,16),x,ly+.025,z),dk);LM(TR(new THREE.CylinderGeometry(.195,.195,.02,16),x,ly+.29,z),dk);
          for(let q=0;q<8;q++){const a=q/8*TAU;LM(TR(new THREE.BoxGeometry(.012,.23,.012),x+Math.cos(a)*.183,ly+.165,z+Math.sin(a)*.183,-a),dk)}
          LM(TR(new THREE.CylinderGeometry(.18,.18,.23,24,1,true),x,ly+.165,z),'#e6f6fb',{transparent:true,opacity:.2,roughness:.08,metalness:.1,depthWrite:false,side:THREE.DoubleSide},false);
          LM(TR(new THREE.CylinderGeometry(.03,.05,.05,10),x,ly+.075,z),dk);[.12,.185,.25].forEach(h=>LM(TR(new THREE.CylinderGeometry(.079,.079,.006,16),x,ly+h,z),'#c9a650',{metalness:.5,roughness:.35}));
          /* the lens has a material of its own: a tap makes it flash (rxLens) */
          const lz=new THREE.Mesh(new THREE.SphereGeometry(.076,16,12).scale(1,1.2,1),new THREE.MeshStandardMaterial({color:'#ffe9a8',emissive:'#ffc23d',emissiveIntensity:lit?1.7:.3,roughness:.3}));
          lz.position.set(x,ly+.185,z);lz.castShadow=true;lz.userData.nosnow=1;lz.userData.lhLens=lz.material.emissiveIntensity;LG.add(lz);
          /* the gallery's rails on its posts, and the roof's ball finial */
          [.2,.13].forEach((h,i)=>LM(TR(new THREE.TorusGeometry(.3,i?.005:.007,5,24).rotateX(Math.PI/2),x,gy+h,z),dk));LM(TR(new THREE.SphereGeometry(.028,10,8),x,gy+.36+.265,z),'#e04848')}
"""
NEW_L3 = r"""        /* [lantern] 案3 シンプル (after the user's picture): the lantern is one drum of glass by day (lit warm gold at dusk and at night) with six dark glazing bars and a dark ring at its foot and head,
           a dark gallery with a top rail and a knee rail on its posts, a wide red cone roof with a small dark spike. One group for the whole top (the roof too, below),
           so that it comes down and bounces in one piece with the tower when the town is made */
        const LG=new THREE.Group();LG.userData.nosnow=1;world.add(LG);{
          const LM=(geo,c,o)=>{const m=new THREE.Mesh(geo,mat(c,o));m.castShadow=m.receiveShadow=true;m.userData.nosnow=1;LG.add(m);return m},dk='__FRAME__',ly=gy+.06,TAU=Math.PI*2;
          /* the gallery floor, a mesh of its own in the town (not in the group, so that snow lies on it in winter as before): while the lamp is lit (dusk and night) it takes no shadow from the low sun
             or the moon. The lamp stands right over it and, were it a real light, would wash that shadow out (「明かりがすぐ近くから出てるのに、ここに影ができるのはおかしい」); by day it is shaded like everything else */
          {const fl=new THREE.Mesh(TR(new THREE.CylinderGeometry(.32,.3,.06,16),x,gy+.03,z),mat(dk));fl.castShadow=true;fl.receiveShadow=!lit;world.add(fl)}
          /* the drum has a material of its own: a tap makes it flash (rxLens) */
          /* by day the lamp is out and the drum is glass (ガラス風): on each of its six panes the sky's reflection is painted, lighter toward the top, a little deeper toward the foot, with two slanting glints;
             lit warm gold at dusk and at night */
          const glass=()=>{const c=document.createElement('canvas');c.width=64;c.height=128;const g=c.getContext('2d'),k=new THREE.Color('__LENS__'),mx=(a,t)=>'#'+k.clone().lerp(new THREE.Color(a),t).getHexString(),gr=g.createLinearGradient(0,0,0,128);
            gr.addColorStop(0,mx('#ffffff',.3));gr.addColorStop(.4,'__LENS__');gr.addColorStop(1,mx('#2f7fb0',.38));g.fillStyle=gr;g.fillRect(0,0,64,128);g.fillStyle='#ffffff';
            [[6,18,.42],[30,6,.24]].forEach(([u,w,a])=>{g.globalAlpha=a;g.beginPath();g.moveTo(u+14,8);g.lineTo(u+14+w,8);g.lineTo(u+w-4,92);g.lineTo(u-4,92);g.closePath();g.fill()});
            const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=THREE.RepeatWrapping;t.repeat.set(6,1);return t};
          const lz=new THREE.Mesh(new THREE.CylinderGeometry(.18,.18,.3,12),new THREE.MeshStandardMaterial(lit?{color:'#fbf3c4',emissive:'#ffd24d',emissiveIntensity:1.5,roughness:.4}:{map:glass(),emissive:'#ffd24d',emissiveIntensity:0,roughness:.1,metalness:.05}));
          lz.position.set(x,ly+.15,z);lz.castShadow=lz.receiveShadow=true;lz.userData.nosnow=1;lz.userData.lhLens=lz.material.emissiveIntensity;LG.add(lz);
          for(let q=0;q<6;q++){const a=(q+.5)/6*TAU;LM(TR(new THREE.BoxGeometry(.014,.3,.014),x+Math.cos(a)*.182,ly+.15,z+Math.sin(a)*.182,-a),dk)}
          [.012,.288].forEach(h=>LM(TR(new THREE.CylinderGeometry(.19,.19,.024,12),x,ly+h,z),dk));
          [.2,.13].forEach((h,i)=>LM(TR(new THREE.TorusGeometry(.3,i?.005:.007,5,24).rotateX(Math.PI/2),x,gy+h,z),dk));LM(TR(new THREE.CylinderGeometry(.004,.008,.09,6),x,gy+.36+.26+.035,z),dk);
          /* the lamp's light on the gallery (「明かりがすぐ近くから出てるのに、ここに影ができるのはおかしい」): the lamp is a glowing surface, not a light the renderer reckons with, so at dusk and at night the deck beside it
             stayed as dark as the sun's shadow left it. Now a pool of warm light lies on the deck round the drum (drawn over the deck, added to it), painted from what a real light there gives (光の焼きこみ, 12/29: a test build with one point light
             at the lamp, .15 above the deck, was photographed beside this one): the deck is lit all the way to the rail, by h/(r^2+h^2)^1.5: full against the glass (r .19), .55 of it half way out, .32 at the rail (r .32).
             The rails and posts catch too little of it to show, so they are left as they are */
          if(lit){const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d'),gr=g.createRadialGradient(64,64,37,64,64,64);gr.addColorStop(0,'rgba(255,214,130,.9)');gr.addColorStop(.5,'rgba(255,208,122,.5)');gr.addColorStop(1,'rgba(255,202,114,.29)');
            g.fillStyle=gr;g.fillRect(0,0,128,128);const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;
            const pm=new THREE.Mesh(new THREE.RingGeometry(.19,.32,32).rotateX(-Math.PI/2),new THREE.MeshBasicMaterial({map:tx,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,fog:false}));pm.position.set(x,gy+.0615,z);pm.userData.nosnow=1;pm.renderOrder=2;LG.add(pm)}}
"""
NEW_W3 = r"""        /* [lantern] 案3: two small square blue windows up the tower on the door's side, no frames (lit at night) */
        {const fx=Math.round(Math.sin(face)),fz=Math.round(Math.cos(face)),ry=Math.atan2(fx,fz);[.72,1.38].forEach(t=>{const r=.34-.12*t/H;box(.062,.068,.02,x+fx*(r-.004),y+.14+t,z+fz*(r-.004),lit?winLit:'#2f6fae',lit?emis:{roughness:.3},ry)})}
"""
OLD_R3 = "{const m=new THREE.Mesh(TR(new THREE.ConeGeometry(.24,.26,10),x,gy+.36+.13,z),mat('#e04848'));"
NEW_R3 = "{const m=new THREE.Mesh(TR(new THREE.ConeGeometry(.275,.26,12),x,gy+.36+.13,z),mat('__ROOF__'));"
# 案3: the gallery's posts take the frame's colour; the gallery floor is made with the lantern (NEW_L3): a mesh of its own
NEW_G3 = "const gy=y+.14+H;for(let q=0;q<10;q++){const a=q/10*Math.PI*2;cyl(.008,.008,.14,4,x+Math.cos(a)*.3,gy+.06,z+Math.sin(a)*.3,'__FRAME__')}"
OLD_G3 = "const gy=y+.14+H;cyl(.32,.3,.06,16,x,gy,z,'#353c47');for(let q=0;q<10;q++){const a=q/10*Math.PI*2;cyl(.008,.008,.14,4,x+Math.cos(a)*.3,gy+.06,z+Math.sin(a)*.3,'#353c47')}"
NEW_W = r"""        /* [lantern] 案2: the stair's windows, two small square ones up the tower on the door's side (white frames, panes lit at night) */
        {const fx=Math.round(Math.sin(face)),fz=Math.round(Math.cos(face)),ry=Math.atan2(fx,fz);[.72,1.38].forEach(t=>{const r=.34-.12*t/H;
          box(.075,.085,.02,x+fx*(r-.004),y+.14+t,z+fz*(r-.004),'#f3f0ea',{},ry);box(.052,.062,.02,x+fx*(r+.001),y+.14+t+.0115,z+fz*(r+.001),lit?winLit:'#5d7f9c',lit?emis:{roughness:.25},ry)})}
"""
OLD_R = "m.castShadow=m.receiveShadow=true;m.userData.nosnow=1;world.add(m)}/* the halo is kept: the sky's stars fade behind it"
NEW_R = "m.castShadow=m.receiveShadow=true;m.userData.nosnow=1;LG.add(m)}/* the halo is kept: the sky's stars fade behind it"
OLD_T = ("      if(k==='light'){const pv=rxNear(o=>!!o.userData.lbeam,lp,1.2);if(pv){if(lp.y>rxWP(pv).y-.45){rxLight(pv);return {bb:rxBox(pv,.22)}}return null}\n"
         "        /* by day there is no beam: the lamp blinks on twice, softly, as if being tried out */\n"
         "        if(!top){top=i.object;while(top.parent&&top.parent!==world)top=top.parent;if(top.parent!==world)return null}\n"
         "        let hm=null,hy=-1e9;top.traverse(m=>{if(!m.isMesh)return;const b=new THREE.Box3().setFromObject(m);if(b.max.y>hy){hy=b.max.y;hm=b}});const lb=hm||new THREE.Box3().setFromObject(top),wl=top.parent.worldToLocal(lb.getCenter(rxV())),ly=top.parent.worldToLocal(rxV(0,lb.max.y,0).add(lb.getCenter(rxV()).setY(0))).y;\n"
         "        const pd=top.userData.rxPv||(top.userData.rxPv=(()=>{const g=new THREE.Group();g.position.set(wl.x,ly-.1,wl.z);top.parent.add(g);return g})());\n"
         "        if(lp.y>rxWP(pd).y-.45){rxLightDay(pd);return {bb:rxBox(pd,.22)}}return null}\n")
NEW_T = ("      if(k==='light'){/* [lantern] a tap anywhere on the lighthouse: its lens flashes twice (by day and by night); at night the beam sweeps round as well */\n"
         "        const lz=rxNear(o=>o.userData.lhLens!==undefined,lp,1.2),pv=rxNear(o=>!!o.userData.lbeam,lp,1.2);if(!lz)return null;rxLens(lz);if(pv)rxLight(pv);return {bb:rxBox(lz,.3)}}\n")
OLD_D0 = "    function rxLightDay(pd){"
OLD_D1 = "        end(){sp.visible=false}}),(e,n)=>{if(!e.t0||n-e.t0>2000)e.t0=n})}\n"
NEW_D = ("    /* [lantern] 灯台のレンズ: the lens itself flashes twice (its own glow rises and falls), and a warm glow blooms over it, drawn over everything so it shows in daylight too */\n"
         "    function rxLens(lz){const sp=lz.userData.rxF||(lz.userData.rxF=(()=>{const s=new THREE.Sprite(new THREE.SpriteMaterial({map:rxGlowT(),color:'#ffd35c',transparent:true,depthWrite:false,depthTest:false,opacity:0}));s.visible=false;s.renderOrder=6;\n"
         "        s.position.copy(lz.position);lz.parent.add(s);return s})()),e0=lz.userData.lhLens;\n"
         "      rxGo(lz,()=>({t0:0,f(dt,n){const a=(n-this.t0)/1000,fl=Math.max(Math.exp(-(((a-.4)/.2)**2)),Math.exp(-(((a-1.2)/.22)**2)));lz.material.emissiveIntensity=e0+2.6*fl;sp.visible=fl>.01;sp.material.opacity=.85*fl;sp.scale.setScalar(.35+.75*fl);return a<1.9},\n"
         "        end(){lz.material.emissiveIntensity=e0;sp.visible=false}}),(e,n)=>{if(!e.t0||n-e.t0>1900)e.t0=n})}\n")
def apply(t, v, frame='#353c47', roof='#e04848', lens='#dcebf2'):
    for a in (OLD_L, OLD_T, OLD_D0, OLD_R):
        if t.count(a) != 1:
            sys.exit('anchor x%d: %s' % (t.count(a), a[:60]))
    t = t.replace(OLD_L, (NEW_L3 + NEW_W3).replace('__LENS__', lens).replace('__FRAME__', frame) if v == 3 else NEW_L + (NEW_W if v == 2 else ''))
    if v == 3:
        for a in (OLD_R3, OLD_G3):
            if t.count(a) != 1:
                sys.exit('anchor: ' + a[:40])
        t = t.replace(OLD_R3, NEW_R3.replace('__ROOF__', roof)).replace(OLD_G3, NEW_G3.replace('__FRAME__', frame))
    t = t.replace(OLD_T, NEW_T).replace(OLD_R, NEW_R)
    i = t.index(OLD_D0); j = t.index(OLD_D1, i) + len(OLD_D1)
    t = t[:i] + NEW_D.lstrip('\n') + t[j:]
    if 'rxLightDay' in t:
        sys.exit('rxLightDay still used')
    return t
ap = argparse.ArgumentParser(); ap.add_argument('--variant', type=int, choices=[1, 2, 3], required=True); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
for k, d in (('frame', '#353c47'), ('roof', '#e04848'), ('lens', '#dcebf2')):
    ap.add_argument('--' + k, default=d, help='案3: a colour as #rrggbb')
a = ap.parse_args()
import re
if not all(re.fullmatch('#[0-9a-f]{6}', c) for c in (a.frame, a.roof, a.lens)):
    sys.exit('colours as #rrggbb')
t = apply(open(a.src, encoding='utf-8').read(), a.variant, a.frame, a.roof, a.lens)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
