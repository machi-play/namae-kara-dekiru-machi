#!/usr/bin/env python3
"""Falling snow that still reads as snowfall from far away (名前からできるまち, index.html).
  --variant 1 (案A 遠くでも雪が見える): the falling snow is drawn in two layers of round soft flakes, each one Points draw,
      moved on the GPU from the clock (the same fall and sway as before): the 900 flakes over the island as before, plus a wide,
      thin veil all round the island (a far eye looks through snow on every side, the sky in front of it included), its flakes
      near the eye left out. A flake never shrinks below a small dot on the screen (fainter when it would be smaller), and the
      flakes take no fog (it faded the far ones into the sky's colour).
  --variant 2 (案B 遠くは雪でかすむ): 1, and far off the snow thickens into a light white veil: the fog the far side of the
      town fades into is whitened while snow falls and starts a little nearer. The sky is untouched.
usage: fix_snowfar.py --variant 1|2 [--src IN] (-o OUT | --check)
Every anchor must occur exactly once. --check verifies the anchors of every variant on --src and writes nothing."""
import argparse, os, sys

MAIN = os.path.realpath('/home/user/name-town/index.html')
TOWN = os.path.realpath('/home/user/name-town')

OLD_SNOW = (
    "yield;if(T.fx.has('snow')&&winter){const n=900,p=new Float32Array(n*3),q=rng(T.seed+5);for(let k=0;k<n;k++){p[k*3]=(q()-.5)*N*1.6;p[k*3+1]=q()*N*.9-N*.15;p[k*3+2]=(q()-.5)*N*1.6}\n"
    "      const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(p,3));/* [snowflake] round soft flakes, not squares */const fc=document.createElement('canvas');fc.width=fc.height=32;{const x=fc.getContext('2d'),gr=x.createRadialGradient(16,16,0,16,16,16);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.45,'rgba(255,255,255,.85)');gr.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=gr;x.fillRect(0,0,32,32)}const ft=new THREE.CanvasTexture(fc);const sm=new THREE.PointsMaterial({color:'#ffffff',size:.07,map:ft,transparent:true,opacity:.9,depthWrite:false});const pts=new THREE.Points(g,sm);world.add(pts);\n"
    "      let lt=0;anim.push(t=>{const dt=Math.max(0,Math.min(50,lt?t-lt:16));lt=t;/* never negative: applySnow runs every animation once at a later time before the clock starts */for(let k=0;k<n;k++){let y=p[k*3+1]-dt*.0006;if(y<-N*.15)y+=N*.9;p[k*3+1]=y;p[k*3]+=Math.sin(t*.001+k)*.0015}g.attributes.position.needsUpdate=true})}")


def new_snow(haze):
    s = (
        "yield;if(T.fx.has('snow')&&winter){/* [snowfar] the falling snow: two layers of round soft flakes, one Points draw each, moved on the GPU from the clock: each flake falls .6 a second through its band of height"
        " and comes back in at the top (faded in at the top and out at the bottom, so none pops) and sways .09 to the side and back.\n"
        "        near: the 900 flakes over the island, as before. far: a thin veil all round (a cylinder three islands across, from under the island to well above it), so an eye far out still looks"
        " through snow on every side, the sky in front of it included; its flakes closer to the eye than a third of the eye's distance from the town fade out (they would be big blots), so up close the picture is the near layer's.\n"
        "        [snowflake] a flake is a round soft dot (white in the middle, fading out to its rim), never a square, and never smaller than 1.6 pixels across: a far flake stays a fine white speck, fainter the smaller it would be,"
        " instead of vanishing (so the snow is finer and softer with distance); white by day, a dimmer blue-white at night (lit only by the town and the night sky). No fog on the flakes (it faded the far ones into the sky's colour) */\n"
        "      const q=rng(T.seed+5),uT={value:0},fc=new THREE.Color(night?'#c8d1ea':'#ffffff'),V2=new THREE.Vector2(),flakes=(n,y0,h,at,far)=>{const p=new Float32Array(n*3),ph=new Float32Array(n);for(let k=0;k<n;k++){at(p,k);ph[k]=far?q()*6.283:k}\n"
        "        const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('aK',new THREE.BufferAttribute(ph,1));const u={uT,uC:{value:fc},uS:{value:1},uM:{value:1},uD:{value:1}};\n"
        "        const m=new THREE.ShaderMaterial({uniforms:u,transparent:true,depthWrite:false,defines:{Y0:y0.toFixed(3),HH:h.toFixed(3),FAR:far?1:0},\n"
        "          vertexShader:`attribute float aK;uniform float uT,uS,uM,uD;varying float vA;void main(){vec3 p=position;float y=mod(p.y-Y0-uT*.0006,HH);p.y=Y0+y;p.x-=.09*cos(uT*.001+aK);\n"
        "            vec4 mv=modelViewMatrix*vec4(p,1.);float z=-mv.z,s=.07*uS/z;vA=smoothstep(0.,.05*HH,y)*(1.-smoothstep(.95*HH,HH,y))*mix(.55,1.,clamp(s/uM,0.,1.));\n"
        "            #if FAR\n"
        "            vA*=smoothstep(.2*uD,.35*uD,z);\n"
        "            #endif\n"
        "            gl_PointSize=max(s,uM);gl_Position=projectionMatrix*mv;}`,\n"
        "          fragmentShader:`uniform vec3 uC;varying float vA;void main(){float r=length(gl_PointCoord-.5)*2.,a=r<.45?1.-r/3.:.85*(1.-r)/.55;if(a<=0.)discard;gl_FragColor=vec4(uC,.9*a*vA);\n"
        "            #include <tonemapping_fragment>\n"
        "            #include <colorspace_fragment>\n"
        "            }`});\n"
        "        const pts=new THREE.Points(g,m);pts.frustumCulled=false;/* the flakes move in the shader: the box of the start positions says nothing */\n"
        "        pts.onBeforeRender=(r,s,cam)=>{const pr=r.getPixelRatio();u.uS.value=r.getSize(V2).y*pr*.5;u.uM.value=1.6*pr;u.uD.value=cam.position.distanceTo(controls.target)};world.add(pts)};\n"
        "      flakes(900,-N*.15,N*.9,(p,k)=>{p[k*3]=(q()-.5)*N*1.6;p[k*3+1]=q()*N*.9-N*.15;p[k*3+2]=(q()-.5)*N*1.6},false);\n"
        "      flakes(6000,-N*.6,N*2.2,(p,k)=>{const r=N*2.2*Math.sqrt(q()),a=q()*6.283;p[k*3]=Math.cos(a)*r;p[k*3+1]=-N*.6+q()*N*2.2;p[k*3+2]=Math.sin(a)*r},true);\n"
        "      anim.push(t=>{uT.value=t})")
    if haze:
        s += (";\n      /* [snowfar] far off, the falling snow thickens into a light white veil: the fog the far side of the town fades into is whitened (at night a little, to a pale blue) and starts a little nearer (fit); the sky is untouched */"
              "scene.fog.color.lerp(new THREE.Color('#ffffff'),night?.3:.65);scene.fog.snow=1")
    return s + "}"


FIT_OLD = "camera.near=need*.006;camera.far=need*6;scene.fog&&(scene.fog.near=need*1.25,scene.fog.far=need*2.6);"
FIT_NEW = ("camera.near=need*.006;camera.far=need*6;/* [snowfar] while snow falls the fog (whitened) starts nearer and thickens more slowly: the snow's light veil over the far side */"
           "scene.fog&&(scene.fog.near=need*(scene.fog.snow?.85:1.25),scene.fog.far=need*(scene.fog.snow?3.4:2.6));")

VARIANTS = {
    1: [(OLD_SNOW, new_snow(False))],
    2: [(OLD_SNOW, new_snow(True)), (FIT_OLD, FIT_NEW)],
}


def patch(s, v):
    for o, n in VARIANTS[v]:
        c = s.count(o)
        if c != 1:
            raise SystemExit('variant %d: anchor x%d: %s' % (v, c, o[:80]))
        s = s.replace(o, n)
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=sorted(VARIANTS))
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    s = open(a.src, encoding='utf-8').read()
    if a.check:
        ok = True
        for v in ([a.variant] if a.variant else sorted(VARIANTS)):
            try:
                patch(s, v)
                print('variant %d: ok' % v)
            except SystemExit as e:
                ok = False
                print(e)
        print('check ok' if ok else 'check FAILED')
        sys.exit(0 if ok else 1)
    if not a.variant or not a.o:
        raise SystemExit('need --variant and -o OUT (or --check)')
    out = os.path.realpath(a.o)
    if out == TOWN or out.startswith(TOWN + os.sep):
        raise SystemExit('refusing to write under /home/user/name-town')
    open(out, 'w', encoding='utf-8').write(patch(s, a.variant))
    print('wrote', out, 'variant', a.variant)


if __name__ == '__main__':
    main()
