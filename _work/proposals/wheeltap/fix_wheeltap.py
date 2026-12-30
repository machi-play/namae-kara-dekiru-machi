#!/usr/bin/env python3
"""[wheeltap] 観覧車をタップした時の反応 (was: the cabins sway one after another). Proposals:
  --variant 1  the cabins stay lit as now; on a tap the light in each cabin's glass turns, one cabin after another from the lowest, to the cabin's own colour and back
  --variant 2  the wheel makes one extra turn in 4.5 s, easing in and out, and goes on at its own pace (a whole turn, so it ends exactly where it would have been; the cabins stay upright)
  --variant 3  at dusk and at night the cabins are dark; on a tap their lights come on one after another from the lowest, stay on a moment together, and go out
  --variant 4  (the user's ①) the cabins' light is a warm white at dusk and night; the cabin that is tapped turns yellow-orange and stays so while the wheel's card is open
               (at least 1.2 s), then goes back to white; tapping another cabin moves the colour to it. Nothing else moves
In 1 and 3 it is the cabin's own glass that changes (its material, one copy per cabin), not a glow laid over it. By day the clear glass takes the light the same way.
usage: fix_wheeltap.py (--check | -o OUT) --src IN --variant N   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--variant', type=int, required=True, choices=[1, 2, 3, 4])
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
OLD = ("    /* 観覧車: the cabins sway gently one after another round the wheel, and settle */\n"
       "    function rxWheel(wh){const G=wh.userData.gond||[];rxCh(wh,3.8,G.map((g,i)=>{const d=i*.1;return [g,'rotation','z',a=>.2*Math.sin((a-d)*5.2)*rxBump(a,d,d+.35,d+1.6,d+2.6),24]}))}")
def glass(note, col, i1, vfn, dur):
    return ("    /* 観覧車 ([wheeltap]): " + note + ". Each cabin's glass gets its own copy of the material the first time, kept from then on */\n"
            "    function rxWheel(wh){const G=wh.userData.gond||[],n=G.length,i0=Math.round((-Math.PI/2-wh.rotation.z)/(Math.PI*2)*n),L=[],TE=n*.16+1.6,D=" + dur + ";\n"
            "      for(let k=0;k<n;k++){const g=G[((i0+k)%n+n)%n];g.children.forEach(me=>{if(!me.userData.gl)return;if(!me.userData.g0){me.userData.g0=me.material;me.material=me.material.clone()}L.push([me.material,me.userData.g0,k*.16,new THREE.Color(" + col + ")])})}\n"
            "      rxGo(wh,()=>({t0:0,f(dt,n2){const a=(n2-this.t0)/1000;L.forEach(([m,o,d,C])=>{const v=" + vfn + ";m.color.copy(o.color).lerp(C,v);m.emissive.copy(o.emissive).lerp(C,v);m.emissiveIntensity=o.emissiveIntensity+(" + i1 + "-o.emissiveIntensity)*v;if(o.transparent)m.opacity=o.opacity+(.85-o.opacity)*v});return a<D},\n"
            "        end(){L.forEach(([m,o])=>{m.color.copy(o.color);m.emissive.copy(o.emissive);m.emissiveIntensity=o.emissiveIntensity;m.opacity=o.opacity})}}),(e,n2)=>{if(!e.t0||n2-e.t0>D*1000)e.t0=n2})}")
MARK = [("cabin(G[q%4]).forEach(([g,m])=>{const me=new THREE.Mesh(g,m);if(m===SHM)me.raycast=()=>{};", "cabin(G[q%4]).forEach(([g,m])=>{const me=new THREE.Mesh(g,m);/* [wheeltap] its glass */if(m===gOut||m===gIn)me.userData.gl=1;if(m===SHM)me.raycast=()=>{};"),
        ("pv.scale.setScalar(1.2);pv.userData.nosnow=1;", "pv.scale.setScalar(1.2);pv.userData.nosnow=1;pv.userData.cc=G[q%4];")]
if a.variant == 1:
    E = MARK + [(OLD, glass("the cabins' light turns to each cabin's own colour, one after another from the lowest, and back", "g.userData.cc", "Math.max(.9,o.emissiveIntensity*1.15)", "rxBump(a,d,d+.2,d+.9,d+1.7)", "TE+.3"))]
elif a.variant == 3:
    E = MARK[:1] + [("gOut=lit?mat(winLit,emis):new THREE.MeshStandardMaterial({color:'#cfe6f3',transparent:true,opacity:.32,", "gOut=lit?/* [wheeltap] dark until the wheel is tapped */new THREE.MeshStandardMaterial({color:'#2f3a5c',emissive:'#ffbf73',emissiveIntensity:0,roughness:.3,flatShading:true}):new THREE.MeshStandardMaterial({color:'#cfe6f3',transparent:true,opacity:.32,"),
         (OLD, glass("the cabins' lights come on one after another from the lowest, stay on together a moment, and go out", "'#ffe2b0'", "1.1", "rxSm(d,d+.25,a)*(1-rxSm(TE,TE+1.2,a))", "TE+1.3"))]
elif a.variant == 4:
    E = MARK[:1] + [("gOut=lit?mat(winLit,emis):new THREE.MeshStandardMaterial({color:'#cfe6f3',transparent:true,opacity:.32,", "gOut=lit?/* [wheeltap] a warm white, so the tapped cabin's yellow-orange stands out */new THREE.MeshStandardMaterial({color:'#fff6e6',emissive:'#ffe8c8',emissiveIntensity:night?1.1:.8,flatShading:true}):new THREE.MeshStandardMaterial({color:'#cfe6f3',transparent:true,opacity:.32,"),
         ("if(k==='wheel'){const wh=up.find(q=>q.userData.gond);if(wh){rxWheel(wh);return {bb:rxBB([wh])}}return null}",
          "if(k==='wheel'){const wh=up.find(q=>q.userData.gond);if(wh){/* [wheeltap] the cabin tapped, or the one nearest the point */const G=wh.userData.gond;rxWheel(wh,up.find(q=>G.includes(q))||G.map(q=>[rxWP(q).distanceTo(lp),q]).sort((a,b)=>a[0]-b[0])[0][1]);return {bb:rxBB([wh])}}return null}"),
         (OLD, "    /* 観覧車 ([wheeltap] 4): the tapped cabin's light turns yellow-orange and stays so while the wheel's card is open (at least 1.2 s), then goes back; one cabin at a time. Its glass gets its own copy of the material the first time, kept from then on */\n"
               "    function rxWheel(wh,g){const me=g.children.find(m=>m.userData.gl);if(!me)return;if(!me.userData.g0){me.userData.g0=me.material;me.material=me.material.clone()}const m=me.material,o=me.userData.g0,C=new THREE.Color('#ffae2b');wh.userData.selG=g;\n"
               "      const put=v=>{m.color.copy(o.color).lerp(C,v);m.emissive.copy(o.emissive).lerp(C,v);m.emissiveIntensity=o.emissiveIntensity+(Math.max(1,o.emissiveIntensity*1.1)-o.emissiveIntensity)*v;if(o.transparent)m.opacity=o.opacity+(.85-o.opacity)*v};\n"
               "      rxGo(g,()=>({t0:0,v:0,f(dt,n2){const on=(n2-this.t0)<1200||!!(card&&card.k==='wheel'&&wh.userData.selG===g);this.v+=((on?1:0)-this.v)*Math.min(1,dt*6);put(this.v);return on||this.v>.01},end(){put(0)}}),(e,n2)=>{e.t0=n2})}")]
else:
    E = [(OLD, "    /* 観覧車 ([wheeltap] 2): the wheel makes one extra turn, easing in and out, and goes on at its own pace; the cabins stay upright */\n"
           "    function rxWheel(wh){const G=wh.userData.gond||[],D=4.5,set=o=>{rx(wh,'rotation','z',o);G.forEach(g=>rx(g,'rotation','z',-o))};\n"
           "      rxGo(wh,()=>({t0:0,f(dt,n){const q=(n-this.t0)/1000,u=Math.min(1,q/D);set(q<D?Math.PI*2*(u*u*u*(u*(u*6-15)+10)):0);return q<D},end(){set(0)}}),(e,n)=>{if(!e.t0||n-e.t0>D*1000)e.t0=n})}")]
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
    t = t.replace(old, new)
if a.check:
    print('ok', a.variant); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
