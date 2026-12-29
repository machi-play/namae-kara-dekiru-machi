#!/usr/bin/env python3
"""[lhbeam] the lighthouse's sweeping beams are never seen at night ("灯台だけど、夜にしても海を照らしているときが見えなかった").

Cause: the beams are shown only on headings whose path is "clear of land" from 0.9 to 7 units out, but every path starts on the lighthouse's own
lot (plaza cells) and then crosses the beach (sand) before the sea, so every heading counts as land: in every seaside town the beams are switched off
for the whole turn (measured: 0 of 180 headings clear, a beam drawn in no frame of the turn, in 灯/光/明/輝 towns of every month tried).

The fix: the beams are always on (dusk: softer), and each pixel of a beam is drawn only where the ground under it is sea or the lamp's own foot (its lot and the
beach between it and the sea): a small (N+6)x(N+6) map, one texture lookup a pixel, fading out a little past the island's edge and close to the eye; so they sweep across the
water and never lie over the town's roofs; they keep their light further along; a small glow flashes on the lamp room as a beam faces the eye.

  python3 fix_lhbeam.py --variant N [-o OUT] [--src index.html]   write the patched app (default OUT: the source, in place; never the main app)
  python3 fix_lhbeam.py --check [--src index.html]                 only verify that every anchor is found exactly once; writes nothing

  --variant 0  the app unchanged (現在)
  --variant 1  やわらかい光の帯: one soft fan each way (犬吠埼灯台 seen from the shore at night)
  --variant 2  光の筋: the soft fan with a brighter narrow core, a stronger flash (野島埼灯台, night photos of its beams over the sea)   <- recommended
  --variant 3  ゆっくり回る: as 2, turning at half the speed, so each sweep stays longer over the water (real lenses turn slowly: 犬吠埼 flashes every 15 s)

Every replacement is exact-once. Nothing draws from the town's random stream, so every town lays out as before.
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'
# the whole beam block of the lighthouse (from its comment to the end of its animation)
A_BEAM = "/* the lamp's beams: a rotating lens throws two narrow beams in opposite directions; each fades out along its length, and shows only while it sweeps out over the sea (over the town the light is out of sight above the roofs), so it reads as a light for ships */\n        if(lit){const sea=L.all.filter(c=>c.t==='sea');let sx=0,sz=0;sea.forEach(c=>{const dx=WX(c.i)+.5-x,dz=WX(c.j)+.5-z,l=Math.hypot(dx,dz)||1;sx+=dx/l;sz+=dz/l});const sl=Math.hypot(sx,sz)||1;sx/=sl;sz/=sl;\n          const ac=document.createElement('canvas');ac.width=4;ac.height=256;const ag=ac.getContext('2d'),gr=ag.createLinearGradient(0,0,0,256);gr.addColorStop(0,'#ffffff');gr.addColorStop(.25,'#9a9a9a');gr.addColorStop(.7,'#262626');gr.addColorStop(1,'#000000');ag.fillStyle=gr;ag.fillRect(0,0,4,256);const am=new THREE.CanvasTexture(ac);\n          const pv=new THREE.Group();pv.position.set(x,gy+.21,z);world.add(pv);const bms=[0,Math.PI].map(a0=>{const m=new THREE.Mesh(new THREE.ConeGeometry(.42,7,24,1,true),new THREE.MeshBasicMaterial({color:'#fff3b0',alphaMap:am,transparent:true,opacity:.3,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,fog:false}));\n            /* a flat, level fan (a real lens throws its light out horizontally, not down onto the ground) */m.geometry.translate(0,-3.5,0);m.geometry.scale(.38,1,1);m.geometry.rotateZ(Math.PI/2);m.geometry.rotateZ(.012);m.rotation.y=a0;pv.add(m);return m});\n          /* for each heading, is the beam's path clear of land? (it starts past the lamp's own shore and runs out to the island's edge); headings that cross the town are dark, with a soft fade at the edges */\n          const NB=180,clr=new Float32Array(NB);for(let b=0;b<NB;b++){const a=b/NB*Math.PI*2,dx=Math.cos(a),dz=-Math.sin(a);let land=0;for(let d=.9;d<7;d+=.2){const i=Math.floor(x+dx*d+N/2),j=Math.floor(z+dz*d+N/2),q=C[i]?.[j];if(q&&q.t!=='sea'){land=1;break}}clr[b]=land?0:1}\n          const vis=new Float32Array(NB);for(let b=0;b<NB;b++){let v=1;for(let k=-6;k<=6;k++)v=Math.min(v,clr[(b+k+NB)%NB]+Math.abs(k)/7);vis[b]=v}\n          anim.push(t=>{pv.rotation.y=t*.0009;bms.forEach(m=>{const a=pv.rotation.y+m.rotation.y,f=(((a/(Math.PI*2))%1)+1)%1*NB,b0=Math.floor(f)%NB,v=vis[b0]+(vis[(b0+1)%NB]-vis[b0])*(f-Math.floor(f)),c=Math.cos(a)*sx-Math.sin(a)*sz;m.material.opacity=.32*THREE.MathUtils.smoothstep(v,.3,1)*THREE.MathUtils.smoothstep(c,-.2,.3);m.visible=m.material.opacity>.003})})}"
B_BEAM = "/* the lamp's beams: a rotating lens throws two level beams in opposite directions that sweep out over the water, clearly at night and softly at dusk (as the beams of 犬吠埼 and 野島埼 cut across the dark sea).\n           A beam is drawn only where it is over the sea or the tower's own foot (a small map of the ground under it, looked up for every pixel), so it never lies over the town's roofs as a sheet,\n           and it fades out a little past the island's edge and where it passes close to the eye (no pale wedge across a near view); the lamp room flashes as a beam swings round to face the eye */\n        if(lit){const P=__P__,K=night?1:P.dusk,MG=3,W=N+2*MG,md=new Uint8Array(W*W*4);\n          /* the map: 1 over the sea, the lamp's own lot and the beach between it and the sea (cells toward the sea, sx,sz), 0 over the rest of the town; past the island's edge the sea's value fades over three cells */\n          let sx=0,sz=0;L.all.forEach(c=>{if(c.t!=='sea')return;const dx=WX(c.i)+.5-x,dz=WX(c.j)+.5-z,l=Math.hypot(dx,dz)||1;sx+=dx/l;sz+=dz/l});\n          const foot=(dx,dz)=>{const d=Math.hypot(dx,dz);return d<1.1||d<2.4&&dx*sx+dz*sz>.5*d*Math.hypot(sx,sz)};\n          for(let a=0;a<W;a++)for(let b=0;b<W;b++){const i=Math.min(N-1,Math.max(0,a-MG)),j=Math.min(N-1,Math.max(0,b-MG)),q=C[i][j],o=Math.max(Math.abs(a-MG-i),Math.abs(b-MG-j));\n            md[(b*W+a)*4]=255*(q.t==='sea'?[1,.5,.15,0][o]:o?0:foot(WX(i)+.5-x,WX(j)+.5-z)?1:0)}\n          const mt=new THREE.DataTexture(md,W,W);mt.magFilter=mt.minFilter=THREE.LinearFilter;mt.needsUpdate=true;const SU={uSea:{value:mt},uSeaO:{value:new THREE.Vector2(N/2+MG,W)},uInvW:TUNU.uInvW};\n          const ac=document.createElement('canvas');ac.width=4;ac.height=256;const ag=ac.getContext('2d'),gr=ag.createLinearGradient(0,0,0,256);gr.addColorStop(0,'#ffffff');gr.addColorStop(.35,'#bfbfbf');gr.addColorStop(.75,'#4d4d4d');gr.addColorStop(1,'#000000');ag.fillStyle=gr;ag.fillRect(0,0,4,256);const am=new THREE.CanvasTexture(ac);\n          const pv=new THREE.Group();pv.position.set(x,gy+.21,z);world.add(pv);\n          [0,Math.PI].forEach(a0=>[[.5,P.op],[.15,P.core]].forEach(([r,op])=>{if(!op)return;const g=new THREE.ConeGeometry(r,7,24,1,true),m=new THREE.MeshBasicMaterial({color:'#fff3b0',alphaMap:am,transparent:true,opacity:op*K,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,fog:false});\n            /* a flat, level fan (a real lens throws its light out horizontally, not down onto the ground) */g.translate(0,-3.5,0);g.scale(.45,1,1);g.rotateZ(Math.PI/2);g.rotateZ(.012);\n            m.onBeforeCompile=sh=>{Object.assign(sh.uniforms,SU);sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nuniform mat4 uInvW;uniform vec2 uSeaO;varying vec2 vSea;varying float vEyeD;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvSea=((uInvW*modelMatrix*vec4(transformed,1.)).xz+uSeaO.x)/uSeaO.y;').replace('#include <project_vertex>','#include <project_vertex>\\nvEyeD=-mvPosition.z;');\n              sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\\nuniform sampler2D uSea;varying vec2 vSea;varying float vEyeD;').replace('#include <alphamap_fragment>','#include <alphamap_fragment>\\ndiffuseColor.a*=texture2D(uSea,vSea).r*smoothstep(1.,3.,vEyeD);')};m.customProgramCacheKey=()=>'lhbeam';\n            const b=new THREE.Mesh(g,m);b.rotation.y=a0;pv.add(b)}));\n          /* the flash: a small glow just in front of the lamp room, bright while a beam points at the eye */\n          const fl=new THREE.Sprite(new THREE.SpriteMaterial({map:glowTex,color:'#fff6d8',transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,fog:false}));fl.visible=false;world.add(fl);const ce=new THREE.Vector3();\n          anim.push(t=>{pv.rotation.y=t*P.spd;world.worldToLocal(ce.copy(camera.position));const ex=ce.x-x,ez=ce.z-z,el=Math.hypot(ex,ez)||1,a=pv.rotation.y,f=P.flash*K*Math.pow(Math.abs(Math.cos(a)*ex-Math.sin(a)*ez)/el,P.fp);\n            fl.material.opacity=Math.min(1,f);fl.visible=f>.01;fl.position.set(x+ex/el*.3,gy+.21,z+ez/el*.3);fl.scale.setScalar(.45+.9*f)})}"
P = {1: "{op:.5,core:0,dusk:.4,flash:.6,fp:16,spd:.0009}",
     2: "{op:.4,core:.55,dusk:.4,flash:.9,fp:24,spd:.0009}",
     3: "{op:.4,core:.55,dusk:.4,flash:.9,fp:24,spd:.00045}"}
VARIANTS = [0] + sorted(P)
REC = 2
# the page's cards: [title, one line, the real reference]
CARDS = {1: ['やわらかい光の帯', '夜は海の上を光の帯が横切る。町の屋根の上には出ない。こちらを向くと灯室が光る', '犬吠埼灯台を夜に海岸から見たところ'],
         2: ['光の筋', '帯の中にもう一本、明るい筋が通る。こちらを向いたときの灯室の光も強め', '野島埼灯台の夜の写真（海の上をのびる光の筋）'],
         3: ['ゆっくり回る', '2と同じ光で、回る速さが半分。海の上にいる時間が長い', '犬吠埼灯台（ゆっくり回るレンズ、15秒ごとの閃光）']}


def edits(variant, page=False):
    """(anchor, replacement) pairs. page=True: every variant in one file, chosen when the town is built by window.__LBV (0 = the app as it is)."""
    if page:
        pv = "({1:%s,2:%s,3:%s})[window.__LBV]" % (P[1], P[2], P[3])
        return [(A_BEAM, "if(!(window.__LBV>0)){" + A_BEAM + "}else{" + B_BEAM.replace('__P__', pv) + "}")]
    if variant == 0:
        return []
    return [(A_BEAM, B_BEAM.replace('__P__', P[variant]))]


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %r' % (n, a[:100]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', dest='out')
    ap.add_argument('--src', default=MAIN)
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        n = src.count(A_BEAM)
        print('beam block: found %d time(s)' % n)
        sys.exit(0 if n == 1 else 1)
    if a.variant is None:
        ap.error('--variant or --check')
    out = a.out or a.src
    if os.path.realpath(out) == os.path.realpath(MAIN):
        raise SystemExit('refusing to write the main app (%s); give -o OUT' % MAIN)
    res = apply(src, edits(a.variant))
    open(out, 'w', encoding='utf-8').write(res)
    print('variant %d -> %s (%d bytes)' % (a.variant, out, len(res)))


if __name__ == '__main__':
    main()
