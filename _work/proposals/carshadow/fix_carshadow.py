#!/usr/bin/env python3
"""[carshadow] the shadow under a driving car flickers (車の下の影がちらつく).

  python3 fix_carshadow.py --variant N --src index.html -o OUT   write the patched app
  python3 fix_carshadow.py --check --src index.html              only verify that every anchor is found exactly once; writes nothing

Cause: the sun's shadow map has 2048 texels across 1.8 N of island (N 16: 1.4 cm a texel; a car is 36 x 16 cm). By day the sun is high, so what
shows of a car's shadow is a 1-3 texel rim round its foot. As the car drives (0.8 texel a frame at 30 fps) the car is rasterised into the map
at a new sub-texel phase every frame, so the rim's stair steps and the soft-PCF streaks in it change every frame: it crawls and pulses.

  --variant 0  現在: unchanged
  --variant 1  やわらかい接地影: driving cars no longer cast into the sun's shadow map by day; each gets a soft shadow of its own body and cabin projected
               along the sunlight onto the road (smooth at any speed), which only darkens where the sun really falls (not inside a building's shadow)
  --variant 2  まるい接地影: as 1, but a plain soft blob just under the car, ignoring the sun's direction (the classic blob shadow of games)

Tested and not proposed: snapping each car to the shadow map's texel grid (its shadow keeps its shape but then jumps a texel at a time against the car:
measured flicker 2.5x worse), a 4096/8192 map or other bias/normalBias/radius/filter settings (they change every shadow in the town; radius does nothing
with PCFSoftShadowMap in three r160, and 4096 does not reduce the flicker).

Only the cars that drive (traffic) are touched. The sun, its shadow map settings and everything else in the town draw exactly as before.
Only with the sun at 45 degrees or more (昼 in spring, summer, autumn; that is where the flicker is worst, 0.09-0.12 against 0.04-0.06 in the
morning and evening): with a lower sun (winter day, rainbow day, morning, evening) the long shadow crosses kerbs and pavements, which a shadow lying on
the road cannot follow, so the car keeps its shadow-map shadow there. At night (no sun shadow) nothing changes.
"""
import argparse, sys

A_NCAR = "      const nCar=Math.round("
A_PUSH = "cs.s=((k*.37)%1)*cs.seg.len;CARS.push(cs)}"
A_VIS = "c.car.visible=al>0&&(p.vis||c.seg.kind!=='out'&&c.seg.kind!=='in');tunCar(c)})})}"
VARIANTS = [0, 1, 2]

# shared: the sunlight's direction (toward the sun) and one texel of the sun's shadow map
SUNF = ("      /* [carshadow] the sunlight's direction (toward the sun) and one texel of the sun's shadow map */\n"
        "      const sunF=()=>{const sc=sun.shadow.camera;return {z:sun.position.clone().sub(sun.target.position).normalize(),tx:(sc.right-sc.left)/sun.shadow.mapSize.x}};\n")

# 1 / 2: a soft shadow of the car's own, on a ShadowMaterial (so it is only drawn where the sun falls), the car itself no longer casting by day
BLOB_DEF = SUNF + (
    "      /* [carshadow] the car's own soft shadow, drawn just above the road (7 mm: 3 mm over the road's markings, whose tops are 4 mm up) and moving with the car, smooth at any speed.\n"
    "         It is the union of two boxes (body from P.y0 to .23 high, cabin .22-.37) projected along the sunlight (P.flat: straight down), each a convex polygon (up to six edges, uE: outward normal and offset,\n"
    "         in the car's own units) with a soft edge as wide as the shadow map's own softness. On a ShadowMaterial: it darkens only where the sun reaches the road (not\n"
    "         again inside a building's shadow), and it is cut at the island edge like the car. Only with the sun 45 degrees up or more (a summer, spring or autumn day): a lower sun\n"
    "         throws the car's shadow far across the kerb and the pavement, which a shadow lying on the road cannot follow, so then the car keeps its shadow-map shadow */\n"
    "      const hull=q=>{q.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);const cr=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]),lo=[],up=[];\n"
    "        for(const p of q){while(lo.length>1&&cr(lo[lo.length-2],lo[lo.length-1],p)<=0)lo.pop();lo.push(p)}for(const p of q.slice().reverse()){while(up.length>1&&cr(up[up.length-2],up[up.length-1],p)<=0)up.pop();up.push(p)}\n"
    "        return lo.slice(0,-1).concat(up.slice(0,-1))};\n"
    "      const blobCar=(cs,P)=>{const F0=sunF();if(!sun.castShadow||F0.z.y<.7)return;const BX=[[.218,-.47,.47,P.y0,.23],[.19,-.29,.21,.22,.37]],sc=cs.car.scale.x,E=Array.from({length:12},()=>new THREE.Vector3(0,0,-1e3)),U={uE:{value:E},uS:{value:P.soft*F0.tx/sc}};\n"
    "        /* how dark the sun's own shadow makes the road now, per channel: what is left of the light (sky and fill) over all of it (plus the sun on level ground), in display\n"
    "           terms (^1/2.2: 0.76 by day, 0.85 in the morning, as the shadow map gives); the blob is that shade as a tinted veil over a road of typical brightness (0.68) */\n"
    "        const sh0=['r','g','b'].map(k=>{const a=hemi.color[k]*hemi.intensity+fill.color[k]*fill.intensity*Math.max(0,fill.position.clone().normalize().y),d=sun.color[k]*sun.intensity*Math.max(0,F0.z.y);return Math.pow(a/(a+d),1/2.2)}),lo=Math.min(...sh0),al=(1-lo)*P.op;\n"
    "        const m=new THREE.ShadowMaterial({color:new THREE.Color().setRGB(...sh0.map(s=>.68*(s-lo)/Math.max(1e-3,1-lo)),THREE.SRGBColorSpace),opacity:al,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-4,clippingPlanes:CLIP});\n"
    "        m.onBeforeCompile=sh=>{Object.assign(sh.uniforms,U);\n"
    "          sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\n#include <clipping_planes_pars_vertex>\\nvarying vec2 vLP;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvLP=position.xz;')\n"
    "            .replace('#include <logdepthbuf_vertex>','#include <logdepthbuf_vertex>\\n#include <clipping_planes_vertex>');\n"
    "          sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\\n#include <clipping_planes_pars_fragment>\\nvarying vec2 vLP;uniform vec3 uE[12];uniform float uS;')\n"
    "            .replace('#include <logdepthbuf_fragment>','#include <clipping_planes_fragment>\\n#include <logdepthbuf_fragment>\\nfloat da=-1e3,db=-1e3;for(int i=0;i<6;i++){da=max(da,dot(uE[i].xy,vLP)-uE[i].z);db=max(db,dot(uE[i+6].xy,vLP)-uE[i+6].z);}\\nfloat cov=1.-smoothstep(-uS,uS,min(da,db));')\n"
    "            .replace('opacity * ( 1.0 - getShadowMask() )','opacity*cov*getShadowMask()')};\n"
    "        m.customProgramCacheKey=()=>'carblob';const R=.62+.37*Math.min(4,Math.hypot(F0.z.x,F0.z.z)/Math.max(.2,F0.z.y)),g=new THREE.PlaneGeometry(2*R,2*R).rotateX(-Math.PI/2).translate(0,.003/sc,0);\n"
    "        const b=new THREE.Mesh(g,m);b.receiveShadow=true;b.castShadow=false;b.renderOrder=1;b.userData.nosnow=1;cs.car.add(b);cs.car.traverse(o=>{if(o.isMesh&&o!==b)o.castShadow=false});\n"
    "        const q=new THREE.Quaternion(),l=new THREE.Vector3();\n"
    "        cs.sh=()=>{if(!cs.car.visible)return;cs.car.getWorldQuaternion(q);l.copy(sunF().z).applyQuaternion(q.invert());const k=P.flat?0:1,sx=-l.x/Math.max(.2,l.y)*k,sz=-l.z/Math.max(.2,l.y)*k;\n"
    "          BX.forEach(([w,z0,z1,y0,y1],i)=>{const Q=[];for(const x of [-w,w])for(const z of [z0,z1])for(const y of [y0,y1])Q.push([x+sx*y,z+sz*y]);const H=hull(Q);\n"
    "            for(let e=0;e<6;e++){const a=H[e%H.length],c=H[(e+1)%H.length],nx=c[1]-a[1],nz=a[0]-c[0],n=Math.hypot(nx,nz)||1;E[i*6+e].set(nx/n,nz/n,(nx*a[0]+nz*a[1])/n)}})}};\n")

# the blob's look: op scales the sun shadow's own shade (1: as dark as the shadow map's shadow), soft edge in shadow-map texels, lowest casting height of the body
# (1: from .14: the bumper and sills, below that, cast nothing on the road today because of the sun's shadow bias, so the shadow keeps today's size), flat (2: straight down)
P1 = "{op:1,soft:2,flat:0,y0:.14}"
P2 = "{op:.9,soft:5,flat:1,y0:.07}"
VIS_SH = A_VIS[:-len("})})}")] + ";if(c.sh)c.sh()})})}"

def edits(v, page=False):
    """[(old, new)] for variant v (page=True: every variant, chosen when the town is built by window.__CSV; for the test page only)"""
    if not page and v == 0:
        return []
    call = ("({1:" + P1 + ",2:" + P2 + "}[window.__CSV])") if page else (P1 if v == 1 else P2)
    return [(A_NCAR, BLOB_DEF + A_NCAR),
            (A_PUSH, "cs.s=((k*.37)%1)*cs.seg.len;" + ("if(window.__CSV)" if page else "") + "blobCar(cs," + call + ");CARS.push(cs)}"),
            (A_VIS, VIS_SH)]

def apply(src, v):
    t = src
    for a, b in edits(v):
        n = t.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (must be 1): %r' % (n, a[:90]))
        t = t.replace(a, b)
    return t

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        for v in VARIANTS[1:]:
            for x, _ in edits(v):
                n = src.count(x)
                print('v%d %s %r' % (v, 'ok ' if n == 1 else 'BAD(%d)' % n, x[:70]))
                if n != 1:
                    sys.exit(1)
        print('check ok')
        return
    if a.variant is None or not a.out:
        ap.error('--variant N and -o OUT (or --check)')
    open(a.out, 'w', encoding='utf-8').write(apply(src, a.variant))
    print('wrote', a.out, 'variant', a.variant)

if __name__ == '__main__':
    main()
