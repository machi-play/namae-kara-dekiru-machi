#!/usr/bin/env python3
"""fix_fwburst2: the opened shells look like real Japanese 割物 (菊・牡丹・冠菊), not like a ball of beads.

What a real 割物 looks like: every star burns as a bright head that leaves a trail of sparks along its own path, so a 菊 opens as
many thin streaks radiating from the centre whose ends sit on a round outline, brightest at the rim (the trails there lie across
the view and overlap); the streaks lengthen as the shell grows, then droop at their ends as the stars slow and fall; the stars
change colour mid-flight, flicker and go out, and the trails fade after them from the head back. 牡丹 has no tails: bright, even,
glowing points. 冠菊 has long golden trails that hang down and glitter. The whole burst is a glow of light, with smoke after.

Now: each star is drawn as a row of separate round points (head + samples along a short tail) on a 3-D shell: up close or far,
the samples read as beads, the far ones small and the near ones big.

Fix: each shell's stars become one mesh of camera-facing ribbons (one draw a shell), worked out on the GPU from the burst's age:
the ribbon of a star is its own path over the last moments (each spark sinking as it cools), laid in the colour the star had at
that moment, fading toward its end; a soft round head with a halo on the front; a faint glow over the whole burst while it opens.
Widths are in world units with a pixel floor (thinner than a pixel dims instead of shrinking), additive, no depth writes.
The rise, the small flowers, the centre flash, the smoke, the burst's light on the water and over the town, the launch timing,
the palette and the number of shells are unchanged. The old star points are no longer filled (their buffer has no star slots).

--variant 1  菊（尾を引く）: every shell a 菊 with trails (the middle one a 芯入り菊: an inner ring of pale stars turning to the
             shell's light colour). 参考：長岡・大曲の割物の菊.
--variant 2  菊・牡丹・冠菊のまぜ: each shell, each time it is fired, is a 菊 (trails), a 牡丹 (glowing dots) or a 冠菊 (long golden
             hanging trails that glitter), some with a 芯; the three shells in the air at once are always of different kinds and
             the colours move round the palette. 参考：隅田川花火大会.
--variant 3  菊と冠菊のまぜ: v2 without the 牡丹. Each shell, each time it is fired, turns between a 菊 (trails) and a 冠菊 (long
             golden hanging trails that glitter), some 菊 with a 芯; the three shells in the air at once are never all of one kind and
             the colours move round the palette. 参考：長岡・大曲の菊と冠菊（錦冠菊）.

usage: fix_fwburst2.py --variant 1|2|3 [--check] [--src IN] [-o OUT]
"""
import argparse, hashlib, pathlib, sys

MAIN = pathlib.Path('/home/user/name-town/index.html').resolve()
FORBID = pathlib.Path('/home/user/name-town').resolve()

VS = (
    "attribute vec3 aDir;attribute vec4 aS;attribute vec3 aU;"
    "uniform float uA,uT,uR,uFL,uPx;uniform vec2 uRes;uniform vec3 uC;uniform vec4 uK0,uK1,uK2,uK3,uQ0,uQ1,uG;"
    "uniform vec3 uA1,uA2,uB1,uB2,uW1,uW2,uF;"
    "varying vec3 vC,vP;varying vec2 vQ;float RA,TD,LF,VT;"
    "vec3 at(float a){float e=1.-exp(-a/TD);vec3 p=uC+aDir*RA*e;p.y-=VT*(a-TD*e);return p;}"
    "float hs(float x){return fract(sin(x)*43758.5453);}"
    # the star's brightness at age a: lights up, burns steady, then dims and flickers out at the end of its life
    "float lum(float a){float x=a/LF;if(x>1.)return 0.;float f=x<.72?1.:pow((1.-x)/.28,1.4)*(x>.8?.45+.55*step(.5,hs(aS.y*91.7+floor(uT*30.))):1.);return min(1.,.12+a*3.5)*f;}"
    "vec4 clp(vec3 p){return projectionMatrix*modelViewMatrix*vec4(p,1.);}"
    "void main(){bool core=uK3.z>.5&&aS.z>.5;float md=aU.x>2.5?2.:aU.x>1.5?1.:0.,sc=length(modelViewMatrix[0].xyz);"
    "vC=vec3(0.);vP=vec3(aU.y,aU.z,md);vQ=vec2(aU.x,aS.y*97.);gl_Position=vec4(0.,0.,9.,1.);if(uA<0.)return;"
    # the faint glow of the whole burst
    "if(md>1.5){if(uG.w<=0.)return;vec4 c=clp(uC);if(c.w<.01)return;float h=min(uR*1.6*sc*uPx/c.w,uRes.y*.8);c.xy+=aU.yz*h*2./uRes*c.w;gl_Position=c;vC=uG.rgb*uG.w;return;}"
    "if(uK3.y>.5&&aS.w>.5&&!core)return;"
    "RA=(core?uQ0.x:uK0.x)*uR*aS.x;TD=core?uQ0.y:uK0.y;LF=core?uQ0.z+uQ0.w*aS.y:uK0.z+uK0.w*aS.y;VT=(core?uQ1.x:uK1.x)*uR;"
    "float age=uA,HS=uK1.y*(core?uQ1.y:1.),TL=uK1.z*(core?uQ1.z:1.),TW=uK1.w*(core?.8:1.),IK=core?uQ1.w:1.;"
    "vec3 c1=core?uB1:uA1,c2=core?uB2:uA2;"
    "if(md>.5){if(age>LF)return;vec3 P=at(age);if(P.y<uFL)return;vec4 c=clp(P);if(c.w<.01)return;"
    "float hf=age<.06?.5*(1.-age/.06):0.,m=uK3.x>0.?clamp((age/LF-uK3.x)/.08,0.,1.):0.,rp=HS*sc*uPx/c.w,hp=max(rp,1.5);"
    "vC=mix(mix(c1,c2,m),uF,hf)*uK2.y*IK*lum(age)*min(1.,(P.y-uFL)/.35)*min(1.,rp*rp/2.25);"
    "c.xy+=aU.yz*min(hp*3.,80.)*2./uRes*c.w;gl_Position=c;return;}"
    # a trail point: where the star was s*TL ago, sunk since by its own fall, in the colour it had then (dark once laid after the star went out
    # or below the floor: a trail vertex is never moved away, so no ribbon is ever pulled across the screen)
    "float s=aU.x,ae=max(0.,age-s*TL),dd=age-ae;vec3 P=at(ae);P.y-=.5*uK2.x*dd*dd;"
    "float s2=s<.95?s+.04:s-.04,ae2=max(0.,age-s2*TL),d2=age-ae2;vec3 Q=at(ae2);Q.y-=.5*uK2.x*d2*d2;"
    "vec4 c=clp(P),q=clp(Q);if(c.w<.01||q.w<.01)return;vec2 dv=(q.xy/q.w-c.xy/c.w)*uRes*(s<.95?1.:-1.);"
    "if(dot(dv,dv)<1e-4){vec4 e=clp(P-aDir*.05);dv=(e.xy/e.w-c.xy/c.w)*uRes;}dv=normalize(dv+vec2(1e-6,0.));"
    "float rp=TW*sc*uPx/c.w*(1.-.6*s),hw=max(rp,.9),m=uK3.x>0.?clamp((ae/LF-uK3.x)/.08,0.,1.):0.;"
    "vC=mix(mix(c1,c2,m),mix(uW1,uW2,s),uK3.w*s)*uK2.z*IK*pow(1.-s,mix(1.6,.9,uK2.w))*lum(ae)*clamp((P.y-uFL)/.35,0.,1.)*min(1.,rp/.9);"
    "c.xy+=vec2(-dv.y,dv.x)*aU.y*hw*2./uRes*c.w;gl_Position=c;}"
)
FS = (
    "uniform float uT;uniform vec4 uK2;varying vec3 vC,vP;varying vec2 vQ;"
    "void main(){float I;if(vP.z>.5){float r2=dot(vP.xy,vP.xy);if(r2>1.)discard;"
    "I=vP.z>1.5?(1.-r2)*(1.-r2)*exp(-r2*2.):exp(-r2*18.)+.1*exp(-r2*4.)*(1.-r2);}"
    "else{float v=vP.x;I=(1.-v*v)*exp(-v*v*2.5);"
    # 冠菊: the hanging trail glitters, its sparks blinking on and off
    "if(uK2.w>0.)I*=.55+1.1*step(.7,fract(sin(floor(vQ.x*70.)*12.9898+vQ.y+floor(uT*18.)*7.31)*43758.5453));}"
    "gl_FragColor=vec4(vC*I,1.);}"
)

# kinds: K0 (radius/R, drag time, life, life jitter), K1 (fall speed/R, head size, trail seconds, trail width),
#        K2 (trail sag, head brightness, trail brightness, glitter), K3 (colour change at, every other star only, 芯, trail warmth),
#        warm trail colours near/far
KINDS = r"""{kiku:{K0:[.92,.32,2.3,.5],K1:[.3,.042,.7,.022],K2:[.6,1.8,1.05,0],K3:[.56,0,0,.45],W:['#ffd9a0','#ff7a2a']},
          botan:{K0:[.95,.3,1.9,.4],K1:[.16,.058,.07,.03],K2:[0,2.2,.8,0],K3:[.55,0,0,0],W:['#ffffff','#ffffff']},
          kamuro:{K0:[.86,.24,3.0,.5],K1:[.45,.04,1.5,.026],K2:[.5,1.4,.85,1],K3:[-1,1,0,1],W:['#ffc35e','#a8401a']}}"""

PICK = {
    1: "/* 菊 every time; the middle shell a 芯入り菊 */pick=c=>['kiku',b===1,0],",
    2: "/* the three shells in the air are always of three different kinds, and turn through them (and round the palette) launch by launch */"
       "pick=c=>[['kiku',1],['botan',0],['kamuro',0],['kiku',0],['botan',1]][(b*2+c)%5].concat([c]),",
    3: "/* each shell turns 菊・冠菊 launch by launch; the three in the air are never all of one kind; one 菊 in three of four launches has a 芯 */"
       "pick=c=>[['kiku',1],['kamuro',0],['kiku',0],['kamuro',0]][(b+c)%4].concat([c]),",
}


def builder(v):
    return (
        "/* [fwburst2] one shell's stars as real 割物 stars (one draw): a mesh of camera-facing ribbons, one per star, worked out on the GPU from the burst's age.\n"
        "           A ribbon is the star's own path over its last moments (TL s), each spark sunk since by its own fall (sag), laid in the colour the star had then and\n"
        "           fading toward its end: the streaks grow out of the centre as the shell opens and droop at their ends as it slows; the heads go out first and\n"
        "           their trails fade after them, from the head back. A soft head with a halo; a faint glow over the whole burst while it opens. Widths in world\n"
        "           units with a pixel floor (thinner dims instead of shrinking), added light, no depth writes. Kinds: 菊 (trails), 牡丹 (dots), 冠菊 (long golden\n"
        "           hanging trails that glitter, every other star); a 芯 is every third star on an inner ring in pale light turning to the shell's light colour */\n"
        "        FWtr=(b,rays,R,cx,cy,cz,FL,cT,cI,c2)=>{const M=12,n=rays.length,per=2*(M+1)+4,NV=n*per+4,KD=" + KINDS + ",\n"
        "          dir=new Float32Array(NV*3),aS=new Float32Array(NV*4),aU=new Float32Array(NV*3),ix=[],pis=new THREE.Color('#fff0c8'),gold=new THREE.Color('#ffc35e'),g2=new THREE.Color('#ffb347');\n"
        "          rays.forEach(([dx,dy,dz,ln,u],k)=>{const o=k*per;for(let i=0;i<per;i++){const v=o+i;dir.set([dx,dy,dz],v*3);aS.set([ln,u,k%3===0?1:0,k%2],v*4);\n"
        "              aU.set(i<2*(M+1)?[(i>>1)/M,i&1?1:-1,0]:[2,(i-2*(M+1))&1?1:-1,(i-2*(M+1))&2?1:-1],v*3)}\n"
        "            for(let i=0;i<M;i++){const a=o+2*i;ix.push(a,a+1,a+3,a,a+3,a+2)}const h=o+2*(M+1);ix.push(h,h+1,h+3,h,h+3,h+2)});\n"
        "          {const o=n*per;for(let i=0;i<4;i++)aU.set([3,i&1?1:-1,i&2?1:-1],(o+i)*3);ix.push(o,o+1,o+3,o,o+3,o+2)}\n"
        "          const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(NV*3),3));g.setAttribute('aDir',new THREE.BufferAttribute(dir,3));\n"
        "          g.setAttribute('aS',new THREE.BufferAttribute(aS,4));g.setAttribute('aU',new THREE.BufferAttribute(aU,3));g.setIndex(ix);\n"
        "          const V4=()=>new THREE.Vector4(),C3=()=>new THREE.Color(),U={uA:{value:-1},uT:{value:0},uR:{value:R},uFL:{value:FL},uPx:{value:800},uRes:{value:new THREE.Vector2(1,1)},uC:{value:new THREE.Vector3(cx,cy,cz)},\n"
        "            uK0:{value:V4()},uK1:{value:V4()},uK2:{value:V4()},uK3:{value:V4()},uQ0:{value:new THREE.Vector4(.43,.26,1.5,.3)},uQ1:{value:new THREE.Vector4(.12,.8,.5,.9)},uG:{value:V4()},\n"
        "            uA1:{value:C3()},uA2:{value:C3()},uB1:{value:pis},uB2:{value:C3()},uW1:{value:C3()},uW2:{value:C3()},uF:{value:C3()}};\n"
        "          const o=new THREE.Mesh(g,new THREE.ShaderMaterial({uniforms:U,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide,\n"
        "            vertexShader:'" + VS + "',\n"
        "            fragmentShader:'" + FS + "'}));\n"
        "          o.frustumCulled=false;o.onBeforeRender=(r,s,c)=>{r.getDrawingBufferSize(U.uRes.value);U.uPx.value=U.uRes.value.y*.5/Math.tan(c.fov*Math.PI/360)};\n"
        "          const FC=FW.map(p=>new THREE.Color(p[0])),FI=FW.map(p=>new THREE.Color(p[1])),s0=Math.floor(T.seed%5),self={o,c:cT.clone(),life:0},\n"
        "            " + PICK[v] + "\n"
        "            set=([kd,core,c])=>{const K=KD[kd];U.uK0.value.fromArray(K.K0);U.uK1.value.fromArray(K.K1);U.uK2.value.fromArray(K.K2);U.uK3.value.fromArray(K.K3);U.uK3.value.z=core?1:0;\n"
        "              const p=c==null?null:(b+s0+c)%5,a=p==null?cT:FC[p],i=p==null?cI:FI[p],z=p==null?c2:FC[(p+2)%5];U.uW1.value.set(K.W[0]);U.uW2.value.set(K.W[1]);\n"
        "              if(kd==='kamuro'){U.uA1.value.copy(gold);U.uA2.value.copy(g2)}else{U.uA1.value.copy(a);U.uA2.value.copy(z)}U.uB2.value.copy(i);U.uF.value.copy(i);self.c.copy(U.uA1.value);\n"
        "              U.uG.value.set(self.c.r,self.c.g,self.c.b,0);self.life=K.K0[2]+K.K0[3]+K.K1[2]};\n"
        "          let cur=-1;set(pick(0));\n"
        "          /* each frame: the burst's age and the clock (for the flicker); which kind this launch is; the glow (a flash as it opens, gone in about a second) */\n"
        "          self.u=(ta,t,tc)=>{const cy=reduce.matches?0:Math.round((t*.001-tc)/(FWT.P*.001));if(cy!==cur){cur=cy;set(pick(((cy%60)+60)%60))}\n"
        "            U.uA.value=ta;U.uT.value=t*.001;U.uG.value.w=ta<0?0:.16*Math.exp(-ta/.45)*Math.min(1,ta/.04);o.visible=ta>=0&&ta<self.life+.2};\n"
        "          return self},\n"
    )


def reps(v):
    return [
        # the builder, next to the other shared firework helpers
        ("FWfib=(n,rot)=>{", builder(v) + "        FWfib=(n,rot)=>{"),
        # each shell makes its ribbon mesh; the star points get no slots (S=-1: n*(S+1)=0)
        ("const NRS=FWG?44:0,NFL=",
         "const TRL=FWtr(b,rays,R,cx,cy,cz,FL,cT,cI,c2);world.add(TRL.o);S=-1;/* [fwburst2] the stars are the ribbon mesh: no star points */\n        const NRS=FWG?44:0,NFL="),
        ("for(let k=0;k<n;k++){const age=ta-T0[k],lf=LF[k];",
         "TRL.u(ta,t,tc);for(let k=0;k<n&&S>=0;k++){const age=ta-T0[k],lf=LF[k];"),
        # the burst's light takes the colour of the shell as it is this launch
        ("FWLB[L+4]=cT.r;FWLB[L+5]=cT.g;FWLB[L+6]=cT.b;", "FWLB[L+4]=TRL.c.r;FWLB[L+5]=TRL.c.g;FWLB[L+6]=TRL.c.b;"),
    ]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=[1, 2, 3], default=1)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=str(MAIN))
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    R = reps(a.variant)
    h = pathlib.Path(a.src).read_text(encoding='utf8')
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
    if not a.out:
        sys.exit('need -o OUT')
    out = pathlib.Path(a.out).resolve()
    if out == FORBID or FORBID in out.parents:
        sys.exit('refusing to write under /home/user/name-town')
    for old, new in R:
        h = h.replace(old, new, 1)
    out.write_text(h, encoding='utf8')
    print('wrote', out)


if __name__ == '__main__':
    main()
