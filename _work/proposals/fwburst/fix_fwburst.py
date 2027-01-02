#!/usr/bin/env python3
"""fix_fwburst: the bursts (菊・芯入り牡丹・冠菊) read flat, as a real 割物 does from far away, instead of as a ball of dots seen in depth.

Why they look volumetric now: every star is a point on a 3-D sphere whose screen size is divided by its own depth (near stars big,
far ones small), the radii are jittered ±8 % (a lumpy shell), and the front and back caps of the sphere project onto the middle
of the disc, so dots fill the inside of the ring.

--variant 1  keep the sphere shell, cut the depth cues: one screen size for all stars of a shell (set from the burst centre's
             depth), every star at the same radius, and the stars whose direction points at or away from the viewer fade out
             (|cos| .7 → .92), so the middle is sparse and the edge evenly dense.
--variant 2  a flat burst turned to the viewer: the outer stars (72) and the 芯 (36) on two concentric, evenly spaced rings in
             the plane facing the camera, re-aimed every frame; short radial trails (菊 6 samples, 牡丹 4); 冠菊 keeps its long
             hanging tails. Same screen-constant size as 1.
The burst's light on the water and over the town (FWLB) is unchanged. No change to the barge or the boats (see fix_bargeswell.py).

usage: fix_fwburst.py --variant 1|2 [--check] [--src index.html] [-o out.html]
"""
import argparse, hashlib, pathlib, sys

MAIN = pathlib.Path('/home/user/name-town/index.html').resolve()

SIZE = [
    ("const FWpm=new THREE.ShaderMaterial({uniforms:{uS:{value:800}},",
     "const FWpm=new THREE.ShaderMaterial({uniforms:{uS:{value:800},uD:{value:1}},"),
    ("varying float vK;uniform float uS;void main(){vec4 mv=modelViewMatrix*vec4(position,1.);float s=size*length(modelViewMatrix[0].xyz)*uS/max(-mv.z,.01);",
     "varying float vK;uniform float uS,uD;void main(){vec4 mv=modelViewMatrix*vec4(position,1.);float s=size*length(modelViewMatrix[0].xyz)*uS/max(uD,.01);"),
    # one screen size per shell: the depth of the burst's centre, set as each shell's draw starts
    ("B=FWpq(Math.max(1,nv),FWpm),PS=B.P,CL=B.C,SZ=B.Z;world.add(B.o);",
     "B=FWpq(Math.max(1,nv),FWpm),PS=B.P,CL=B.C,SZ=B.Z;world.add(B.o);\n"
     "        /* every star of the shell is drawn at one screen size, set by the depth of the burst's centre: no near-big, far-small cue */\n"
     "        const bc=new THREE.Vector3();B.o.onBeforeRender=(r,s,c)=>{FWscale(r,s,c);bc.set(cx,cy,cz).applyMatrix4(B.o.matrixWorld).applyMatrix4(c.matrixWorldInverse);FWpm.uniforms.uD.value=-bc.z;FWpm.uniformsNeedUpdate=true};"),
]

V1 = [
    ("const FWmk=(b,rays,R,cx,cy0,cz,x0,y0,z0,cT,cI,wob)=>{",
     "const FWmk=(b,rays,R,cx,cy0,cz,x0,y0,z0,cT,cI,wob)=>{rays=rays.map(([dx,dy,dz,,u])=>[dx,dy,dz,1,u]);/* every star of a layer at one radius: an even shell, no lumps */"),
    ("upd(tc,t){const ta=tc-Tr-FWT.p,gt=Math.floor(t*.03);let vi=0;",
     "upd(tc,t){const ta=tc-Tr-FWT.p,gt=Math.floor(t*.03);let vi=0;vw.copy(camera.position);world.worldToLocal(vw).sub(vc).normalize();"),
    ("*KI[k],m=CH>0?",
     "*KI[k]*(1-THREE.MathUtils.smoothstep(Math.abs(D[k*3]*vw.x+D[k*3+1]*vw.y+D[k*3+2]*vw.z),.7,.92)),m=CH>0?"),
    ("        const n=L0.length,O=new Float32Array(n*3)",
     "        /* the stars heading at or away from the viewer (the sphere's front and back caps, which land in the middle of the disc) fade out: a ring with an even edge and a sparse centre */\n"
     "        const vw=new THREE.Vector3(),vc=new THREE.Vector3(cx,cy,cz);\n"
     "        const n=L0.length,O=new Float32Array(n*3)"),
]

V2 = [
    ("        const n=L0.length,O=new Float32Array(n*3)",
     "        /* a flat burst turned to the viewer: the outer stars and the 芯 on two concentric, evenly spaced rings (angles kept in A2), aimed every frame; short radial trails (冠菊 keeps its hanging tails) */\n"
     "        const ring=(l,m,f,a0)=>l.slice(0,m).map((s,i,a)=>{s[6]=R*f;s[3]=a0+i*6.2832/a.length;return s}),out=L0.filter(s=>s[6]>=.6*R),ins=L0.filter(s=>s[6]<.6*R);\n"
     "        L0.length=0;L0.push(...ring(out,72,st===4?.86:.94,0),...ring(ins,36,.43,Math.PI/36));const A2=L0.map(s=>s[3]),vw=new THREE.Vector3(),rt=new THREE.Vector3(),up=new THREE.Vector3(),vc=new THREE.Vector3(cx,cy,cz);\n"
     "        if(st===2){S=6}else if(st===3){S=4;TT=.1}\n"
     "        const n=L0.length,O=new Float32Array(n*3)"),
    ("upd(tc,t){const ta=tc-Tr-FWT.p,gt=Math.floor(t*.03);let vi=0;",
     "upd(tc,t){const ta=tc-Tr-FWT.p,gt=Math.floor(t*.03);let vi=0;vw.copy(camera.position);world.worldToLocal(vw).sub(vc).normalize();rt.set(vw.z,0,-vw.x).normalize();up.crossVectors(vw,rt);\n"
     "          for(let k=0;k<n;k++){const c=Math.cos(A2[k]),s=Math.sin(A2[k]);D[k*3]=c*rt.x+s*up.x;D[k*3+1]=c*rt.y+s*up.y;D[k*3+2]=c*rt.z+s*up.z}"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=[1, 2], default=1)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=str(MAIN))
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    R = SIZE + (V1 if a.variant == 1 else V2)
    h = pathlib.Path(a.src).read_text()
    bad = 0
    for old, new in R:
        n = h.count(old)
        if n != 1:
            print(f'anchor x{n}: {old[:80]!r}'); bad += 1
    if bad:
        sys.exit(1)
    print('md5 src', hashlib.md5(h.encode()).hexdigest(), f'variant {a.variant}: {len(R)} anchors OK')
    if a.check:
        return
    for old, new in R:
        h = h.replace(old, new, 1)
    if not a.out:
        sys.exit('give -o OUT (this script never writes main)')
    out = pathlib.Path(a.out).resolve()
    if out == MAIN or out.parent == MAIN.parent:
        sys.exit('refusing to write into /home/user/name-town/')
    out.write_text(h)
    print('wrote', out)


if __name__ == '__main__':
    main()
