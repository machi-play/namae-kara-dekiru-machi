#!/usr/bin/env python3
"""花火 2: how a shell goes up and how it opens.  Exact-once replacements on the app (index.html).   NOT applied by anyone yet.
ORDER:  the app now includes the launch barge (former main_fix_fw3d.py "pkg"), so apply this script alone. On an older copy: 1. main_fix_fw3d.py "pkg" (NOT --3d), 2. this script.
ORDER:  1. main_fix_fw3d.py  (group "pkg" only; NOT --3d)   2. this script.
  This script's anchors are the text as it stands with the launch barge in place (FWspect(), FWpick(...)): the app now carries it itself; on an older copy apply main_fix_fw3d.py "pkg" first.
  It refuses to run on a file that has the old flat-disc burst replaced by --3d (E1/E2): use --burst instead.

  --burst N   how a burst opens
      0  the app's flat disc turned to the camera (unchanged)
      1  (test page only: the earlier 3D streak sphere, main_fix_fw3d.py --3d; not offered here)
      2  菊:       ~200 stars on a jittered sphere in the world, each a glowing head that flashes white, burns in the
                   shell's colour and changes colour (変色) before it flickers out; behind it a tail of orange-gold
                   sparks that fades along its length and bends under gravity (drag + gravity, so the burst slows,
                   then droops)
      3  芯入り牡丹: bright dot-like stars with no long tails (only a short motion blur), an outer sphere that
                   changes colour and an inner pistil sphere of a second colour
      4  冠菊:     fewer, long-burning golden stars that slow quickly; their long glittering tails hang and droop
                   (しだれ柳 / 冠), and fade to ember
      5  千輪:     the shell throws ~14 small shells which each pop a little later into a small flower of 11 stars
      6  three shells, three kinds: 菊, 芯入り牡丹, 冠菊  (recommended)
  --rise N    how a shell goes up
      0  the app's (a 0.92 s rise on a short trail of 14 dots; the burst straight away)
      1  昇り曲導: a glowing ember rising on a faint glittering tail that falls away, slowing to the top
                   (1.9 s, ballistic), going out there, then a short dark pause (0.22 s) and the burst
      2  1 + 昇り小花: three small flowers pop off the rising shell
      3  1 + the mortar's flash and a puff of smoke on the barge, a cloud of smoke at the burst lit by it, the burst's
                   light on the water (its glittering reflection) and a brief flush of its colour over the town
      4  2 + 3
  --check     only report whether every replacement applies (old string exactly once, new string absent)
  -o PATH     write to PATH (default: overwrite the input)

The random streams of the town are untouched: the shells keep every q() draw they had (the rays' 4 draws each, a0, by,
R, ph, wob), and any new draw comes from FWr = rng(T.seed*7+4049), used only by the fireworks.
Draw calls (3 shells): before 3 x (lines + tips + core sprite + rise points) = 12;  --burst>=2: 3 x (one Points) + the 3
rise points only with --rise 0;  --rise>=3 adds one smoke Points and one water-light mesh (the light on the town is the
hemisphere light's colour, no new light).  The per-frame update writes into fixed typed arrays (no allocation).

Usage:  python3 fix_fireworks2.py [index.html] --burst N --rise N [--check] [-o out.html]
"""
import sys, os

# ---------------------------------------------------------------- anchors (text after main_fix_fw3d.py "pkg")
O_LOOP = "      for(let b=0;b<3;b++){const q=rng(T.seed+b*3),[cT,cI]=FW[(b+Math.floor(T.seed%5))%5].map(c=>new THREE.Color(c)),K=170+Math.floor(q()*40),S=9,rays=[];"
O_RAYS = "for(let k=0;k<K;k++){const an=k/K*Math.PI*2+(q()-.5)*.05,z=q()*2-1;rays.push([an,.55+.45*Math.sqrt(1-z*z)*(.9+q()*.2),q()])}/* the length of each streak is its ray's tilt out of the picture plane, so the flat burst still reads as a sphere */"
# the same 4 draws per ray as O_RAYS (main_fix_fw3d.py N_LOOP): a jittered Fibonacci sphere
N_LOOP = "for(let k=0;k<K;k++){const y=Math.max(-1,Math.min(1,1-2*(k+.5)/K+(q()-.5)*1.2/K)),r=Math.sqrt(1-y*y),an=k*2.399963+(q()-.5)*.3;rays.push([r*Math.cos(an),y,r*Math.sin(an),.92+q()*.16,q()])}"
O_OBJ = ("        const nv=K*S*2,p=new Float32Array(nv*3),col=new Float32Array(nv*3),g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('color',new THREE.BufferAttribute(col,3));\n"
 "        const lines=new THREE.LineSegments(g,new THREE.LineBasicMaterial({vertexColors:true,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,fog:false}));lines.frustumCulled=false;\n"
 "        const tp=new Float32Array(K*3),tc=new Float32Array(K*3),tg=new THREE.BufferGeometry();tg.setAttribute('position',new THREE.BufferAttribute(tp,3));tg.setAttribute('color',new THREE.BufferAttribute(tc,3));\n"
 "        const tips=new THREE.Points(tg,new THREE.PointsMaterial({size:1.7,sizeAttenuation:false,vertexColors:true,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,fog:false}));tips.frustumCulled=false;\n"
 "        const core=new THREE.Sprite(new THREE.SpriteMaterial({map:FGT,color:cI,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,fog:false,opacity:0}));\n"
 "        const burst=new THREE.Group();burst.add(lines,tips,core);")
O_RISE_DECL = ("        const NR=14,rp=new Float32Array(NR*3),rc=new Float32Array(NR*3),rg=new THREE.BufferGeometry();rg.setAttribute('position',new THREE.BufferAttribute(rp,3));rg.setAttribute('color',new THREE.BufferAttribute(rc,3));\n"
 "        const rise=new THREE.Points(rg,new THREE.PointsMaterial({size:2.4,sizeAttenuation:false,vertexColors:true,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,fog:false}));rise.frustumCulled=false;world.add(rise);\n")
O_PH = "        const ph=b/3+q()*.15,wob=q()*6;\n"
O_ANIM_HEAD = "        anim.push(t=>{const u=reduce.matches?.55:((t/P+ph)%1),bx=burst.position.x,bz=burst.position.z;burst.quaternion.copy(camera.quaternion);const pad=burst.userData.pad;if(pad){pad.userData.f.material.opacity=Math.max(0,1-u/.05)*.9;if(pad.userData.w)pad.position.y=y0+Math.sin(t*.0018+ph*9)*.01}\n"
O_RISE_UPD = ("          /* launch: 0 .. .22 of the cycle */\n"
 "          if(u<.22){const v=u/.22,e=1-(1-v)*(1-v);for(let k=0;k<NR;k++){const w=Math.max(0,e-k*.022),yy=y0+(by-y0)*w,j=k?Math.sin(wob+k*1.7)*.02:0;rp[k*3]=bx+j;rp[k*3+1]=yy;rp[k*3+2]=bz-j;const br=k?Math.max(0,1-k/NR)*(.35+.4*Math.abs(Math.sin(t*.03+k))):1.2;rc[k*3]=1*br;rc[k*3+1]=.85*br;rc[k*3+2]=.6*br}\n"
 "            rise.visible=true;rg.attributes.position.needsUpdate=true;rg.attributes.color.needsUpdate=true}else rise.visible=false;\n")
O_BURST_UPD_HEAD = ("          if(u<.22){burst.visible=false;return}burst.visible=true;\n"
 "          const f=(u-.22)/.78,grow=1-Math.pow(1-Math.min(1,f*2.2),3),fade=f<.55?1:Math.max(0,1-(f-.55)/.45),tail=.02+f*.12;\n"
 "          core.scale.setScalar(.9*(1-Math.min(1,f*5))+.05);core.material.opacity=Math.max(0,1-f*5);\n")
O_UPD = ("          rays.forEach(([an,ln,jt],k)=>{const cx=Math.cos(an),cy=Math.sin(an),Rk=R*ln*grow,s0=tail*(.4+jt*.9);\n"
 "            for(let m=0;m<S;m++)for(let e=0;e<2;e++){const sp=s0+(1-s0)*((m+e)/S),r=Rk*sp,dr=f*f*R*.55*sp*sp,i=((k*S+m)*2+e)*3;p[i]=cx*r;p[i+1]=cy*r-dr;p[i+2]=0;\n"
 "              const w=fade*1.2*(.3+.7*Math.pow((m+e)/S,1.2))*(.6+.4*jt),c=sp>.8?cT.clone().lerp(cI,(1-f)*.6):cT;col[i]=c.r*w;col[i+1]=c.g*w;col[i+2]=c.b*w}\n"
 "            const r=Rk,dr=f*f*R*.55;tp[k*3]=cx*r;tp[k*3+1]=cy*r-dr;tp[k*3+2]=0;const tw=fade*(f>.5?.5+.5*Math.sin(t*.05+k*3.1):1);tc[k*3]=cI.r*tw;tc[k*3+1]=cI.g*tw;tc[k*3+2]=cI.b*tw});\n")
O_UPD_END = "          g.attributes.position.needsUpdate=true;g.attributes.color.needsUpdate=true;tg.attributes.position.needsUpdate=true;tg.attributes.color.needsUpdate=true})}FWspect()}"
O_C = O_RISE_DECL + O_PH + O_ANIM_HEAD + O_RISE_UPD + O_BURST_UPD_HEAD + O_UPD + O_UPD_END
O_CMT = "A burst looks round from every side, so it is drawn in a plane turned to face the camera; the rising trail stays upright in the world */"

# the earlier 3D burst (#E2 of the 花火まわり page): only for the test page's F1 card
E2_UPD = ("{/* world-down droop */const g0=f*f*R*.55;if(pe)cM.copy(cI).lerp(cT,Math.min(1,f*1.6));else cM.copy(cT).lerp(cI,(1-f)*.6);"
 "rays.forEach(([dx,dy,dz,ln,jt],k)=>{const Rk=R*ln*grow,s0=pe?.8+jt*.12:tail*(.4+jt*.9);\n"
 "            for(let m=0;m<S;m++)for(let e=0;e<2;e++){const sp=s0+(1-s0)*((m+e)/S),r=Rk*sp,dr=g0*sp*sp,i=((k*S+m)*2+e)*3;p[i]=dx*r;p[i+1]=dy*r-dr;p[i+2]=dz*r;\n"
 "              const w=fade*1.2*(.3+.7*Math.pow((m+e)/S,1.2))*(.6+.4*jt),c=pe||sp>.8?cM:cT;col[i]=c.r*w;col[i+1]=c.g*w;col[i+2]=c.b*w}\n"
 "            tp[k*3]=dx*Rk;tp[k*3+1]=dy*Rk-g0;tp[k*3+2]=dz*Rk;const tw=fade*(f>.5?.5+.5*Math.sin(t*.05+k*3.1):1)*(pe?1.3:1),tc0=pe?cM:cI;tc[k*3]=tc0.r*tw;tc[k*3+1]=tc0.g*tw;tc[k*3+2]=tc0.b*tw})}")

# ---------------------------------------------------------------- new code
PRE = r"""      /* [fireworks2] how a shell goes up and opens.  FWF, the burst: 0 the app's flat disc turned to the camera; 1 the earlier 3D streak sphere; 2 菊 (glowing star heads on a sphere in the world,
         tails of sparks that fade along their length and bend under gravity, a colour change); 3 芯入り牡丹 (dots with no long tails, an inner sphere of a second colour); 4 冠菊 (long golden
         glittering tails that hang and droop); 5 千輪 (small shells that pop into small flowers round the burst); 6 the three shells as 菊, 芯入り牡丹 and 冠菊.
         FWG, the rise: 0 the app's; 1 昇り曲導 (a glowing ember on a faint glittering tail, slowing to the top, then a short dark pause before the burst); 2 1 + 昇り小花; 3 1 + the mortar's
         flash and smoke on the barge, smoke at the burst lit by it, the burst's light on the water and over the town; 4 2 + 3.
         A real 尺玉 climbs ~330 m in ~6 s and opens ~300 m wide: here the rise is 1.9 s (a third of real time) for a burst ~2 R wide at ~2 R above the barge, as in the app.
         Stars, tails, the rising ember and the small flowers of one shell are a single Points draw (sizes in world units, soft round heads, added light); new random draws come from FWr
         (the town's streams are untouched); the frame update writes into fixed typed arrays. */
      const FWF=@@F@@,FWG=@@G@@,FWr=rng(T.seed*7+4049),FWh=a=>{const x=Math.sin(a)*43758.5453;return x-Math.floor(x)},FWsty=b=>FWF===6?[2,3,4][b]:FWF,FWlb={2:3.0,3:2.6,4:4.4,5:3.1},
        FWT={r:FWG?1.9:.924,p:FWG?.22:0,lb:FWF>=2?Math.max(FWlb[FWsty(0)],FWlb[FWsty(1)],FWlb[FWsty(2)]):3.276},FWLB=new Float32Array(24),FWLF=new Float32Array(12),FWv2=new THREE.Vector2();
      FWT.P=Math.max(4200,(FWT.r+FWT.p+FWT.lb+.5)*1000);
      const FWpm=new THREE.ShaderMaterial({uniforms:{uS:{value:800}},vertexColors:true,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,
          vertexShader:'attribute float size;varying vec3 vC;varying float vK;uniform float uS;void main(){vec4 mv=modelViewMatrix*vec4(position,1.);float s=size*length(modelViewMatrix[0].xyz)*uS/max(-mv.z,.01);vC=color;if(s<3.){vC*=.4+.6*max(s,0.)/3.;s=3.;}vK=clamp((s-3.)/9.,0.,1.);gl_PointSize=min(s,96.);gl_Position=size>0.?projectionMatrix*mv:vec4(0.,0.,9.,1.);}',
          fragmentShader:'varying vec3 vC;varying float vK;void main(){vec2 d=gl_PointCoord*2.-1.;float r2=dot(d,d);if(r2>1.)discard;gl_FragColor=vec4(vC*(exp(-r2*mix(1.6,4.5,vK))+.1*(1.-r2)),1.);}'}),
        FWscale=(r,s,c)=>{r.getDrawingBufferSize(FWv2);FWpm.uniforms.uS.value=FWv2.y*.5/Math.tan(c.fov*Math.PI/360)},
        FWpq=(n,m)=>{const g=new THREE.BufferGeometry(),P=new Float32Array(n*3),Cc=new Float32Array(n*3),Z=new Float32Array(n);g.setAttribute('position',new THREE.BufferAttribute(P,3));g.setAttribute('color',new THREE.BufferAttribute(Cc,3));g.setAttribute('size',new THREE.BufferAttribute(Z,1));
          const o=new THREE.Points(g,m);o.frustumCulled=false;o.onBeforeRender=FWscale;return {o,P,C:Cc,Z,up(){g.attributes.position.needsUpdate=true;g.attributes.color.needsUpdate=true;g.attributes.size.needsUpdate=true}}},
        FWfib=(n,rot)=>{const D=[];for(let k=0;k<n;k++){const y=1-2*(k+.5)/n,r=Math.sqrt(1-y*y),a=k*2.399963+rot;D.push([r*Math.cos(a),y,r*Math.sin(a)])}return D},
        FWsmk=FWG>=3?FWpq(48,new THREE.ShaderMaterial({transparent:true,depthWrite:false,vertexColors:true,
          vertexShader:'attribute float size;attribute float alpha;varying vec3 vC;varying float vA;uniform float uS;void main(){vec4 mv=modelViewMatrix*vec4(position,1.);vC=color;vA=alpha;gl_PointSize=clamp(size*length(modelViewMatrix[0].xyz)*uS/max(-mv.z,.01),1.,160.);gl_Position=alpha>0.?projectionMatrix*mv:vec4(0.,0.,9.,1.);}',
          fragmentShader:'varying vec3 vC;varying float vA;void main(){vec2 d=gl_PointCoord*2.-1.;float r2=dot(d,d);if(r2>1.)discard;gl_FragColor=vec4(vC,vA*exp(-r2*2.5)*(1.-r2));}',uniforms:{uS:FWpm.uniforms.uS}})):null;
      if(FWsmk){const A=new Float32Array(48);FWsmk.o.geometry.setAttribute('alpha',new THREE.BufferAttribute(A,1));FWsmk.A=A;world.add(FWsmk.o)}
      /* one shell's stars, rising ember and small flowers; returns its frame update (tc: seconds into the shell's cycle) */
      /* the town's height near each burst (the merged buffers, the instanced models and the meshes built so far, on a .25 grid): a burst opens at least 1.25 R above it (lifted by up to .6) and
         any star or tail spark that sinks to .25 above it has burnt out, so no burst reaches into the buildings, the tower or the trees */
      const FWhf=FWF>=2?(()=>{const G=.25,n=Math.ceil((N+2)/G),Hm=new Float32Array(n*n).fill(-1),cap=L.maxE*STEP+3.1,ix=v=>Math.max(0,Math.min(n-1,Math.floor((v+N/2+1)/G))),pt=(x,y,z)=>{if(y>cap)return;const k=ix(x)*n+ix(z);if(Hm[k]<y)Hm[k]=y};
          B.forEach(e=>e.g.forEach(g=>{const p=g.attributes.position.array;for(let i=0;i<p.length;i+=3)pt(p[i],p[i+1],p[i+2])}));
          IN.forEach(e=>{const sz=MODELS[e.k].size;e.list.forEach(m=>{const E=m.elements;pt(E[12],E[13]+sz.y*Math.hypot(E[4],E[5],E[6]),E[14])})});
          world.updateMatrixWorld(true);const inv=new THREE.Matrix4().copy(world.matrixWorld).invert(),M=new THREE.Matrix4(),v=new THREE.Vector3();
          world.traverse(o=>{if(!o.isMesh||o.isInstancedMesh||!o.geometry.attributes.position)return;M.multiplyMatrices(inv,o.matrixWorld);const p=o.geometry.attributes.position;for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i).applyMatrix4(M);pt(v.x,v.y,v.z)}});
          return (x,z,r)=>{let m=-1;for(let a=ix(x-r);a<=ix(x+r);a++)for(let c=ix(z-r);c<=ix(z+r);c++)m=Math.max(m,Hm[a*n+c]);return m}})():null;
      const FWmk=(b,rays,R,cx,cy0,cz,x0,y0,z0,cT,cI,wob)=>{const FL=FWF>=2?FWhf(cx,cz,R*1.15)+.25:-9,cy=FWF>=2?Math.max(cy0,Math.min(cy0+.6,FL+1.25*R)):cy0,st=FWF>=2?FWsty(b):0,c2=new THREE.Color(FW[(b+Math.floor(T.seed%5)+2)%5][0]),V=FWr,gold=new THREE.Color('#ffc35e'),ember=new THREE.Color('#ff7a2a'),dkr=new THREE.Color('#a8401a');
        const L0=[];/* [ox,oy,oz, dx,dy,dz, rad, td, life, vt, t0, intensity, colour 1, colour 2] */
        let S=0,dt=.03,HS=.06,TS=.04,HI=1.6,TI=.8,TT=.25,SG=0,GL=0,CH=.58,TA=cT,TB=cT,TH=0;
        if(st===2){S=12;dt=.038;HS=.065;TS=.034;HI=1.7;TI=.95;TT=.2;SG=.08;TA=cT.clone().lerp(gold,.55);TB=ember;
          rays.forEach(([dx,dy,dz,ln],k)=>L0.push([cx,cy,cz,dx,dy,dz,R*.92*ln,.32,2.3+.5*V(),.2*R,0,1,cT,c2]))}
        else if(st===3){S=2;dt=.026;HS=.085;HI=2.1;TI=.6;TT=.06;TH=1;const pis=new THREE.Color('#fff0c8');
          rays.forEach(([dx,dy,dz,ln],k)=>{if(k%3)L0.push([cx,cy,cz,dx,dy,dz,R*.95*ln,.3,1.9+.4*V(),.16*R,0,1,cT,c2]);else L0.push([cx,cy,cz,dx,dy,dz,R*.43*ln,.26,1.5+.3*V(),.12*R,0,.9,pis,cI])})}
        else if(st===4){S=24;dt=.055;HS=.05;TS=.04;HI=1.3;TI=.6;TT=.6;SG=.32;GL=1;CH=-1;TA=gold;TB=dkr;const g2=new THREE.Color('#ffb347');
          rays.forEach(([dx,dy,dz,ln],k)=>{if(k%2===0)L0.push([cx,cy,cz,dx,dy,dz,R*.86*ln,.24,3.3+.7*V(),.34*R,0,1,gold,g2])})}
        else if(st===5){S=2;dt=.03;HS=.05;HI=1.9;TI=.6;TT=.06;TH=1;CH=-1;const NS=14,dim=new THREE.Color('#ffb860');
          FWfib(NS,V()*6).forEach(([dx,dy,dz],s)=>{const rs=R*.56*(.9+.2*V()),tp=.45+.25*V(),e=1-Math.exp(-tp/.2),ox=cx+dx*rs*e,oy=cy+dy*rs*e-.1*R*(tp-.2*e),oz=cz+dz*rs*e,cs=s%3===2?cI:s%2?c2:cT;
            L0.push([cx,cy,cz,dx,dy,dz,rs,.2,tp,.1*R,0,.35,dim,dim]);/* the small shell's dim trace */
            FWfib(11,V()*6).forEach(([ex,ey,ez])=>L0.push([ox,oy,oz,ex,ey,ez,R*.21*(.9+.2*V()),.18,1.0+.4*V(),.1*R,tp,1,cs,cs]))})}
        const n=L0.length,O=new Float32Array(n*3),D=new Float32Array(n*3),RA=new Float32Array(n),TD=new Float32Array(n),LF=new Float32Array(n),VT=new Float32Array(n),T0=new Float32Array(n),KI=new Float32Array(n),C1=new Float32Array(n*3),C2=new Float32Array(n*3);
        L0.forEach((s,k)=>{for(let a=0;a<3;a++){O[k*3+a]=s[a];D[k*3+a]=s[3+a]}RA[k]=s[6];TD[k]=s[7];LF[k]=s[8];VT[k]=s[9];T0[k]=s[10];KI[k]=s[11];C1[k*3]=s[12].r;C1[k*3+1]=s[12].g;C1[k*3+2]=s[12].b;C2[k*3]=s[13].r;C2[k*3+1]=s[13].g;C2[k*3+2]=s[13].b});
        const NRS=FWG?44:0,NFL=FWG===2||FWG===4?3:0,nv=n*(S+1)+1+(FWG?1+NRS:0)+NFL*16,B=FWpq(Math.max(1,nv),FWpm),PS=B.P,CL=B.C,SZ=B.Z;world.add(B.o);
        /* the small flowers on the rise: 8 stars each, at a third, a half and two thirds of the climb */
        const FD=FWfib(8,V()*6),FLc=[new THREE.Color('#fff3d6'),c2,cT],Tr=FWT.r,H=cy-y0,
          path=(s,o)=>{const e=1-Math.pow(1-s,2.4),w=Math.sin(wob+s*9)*.012*(1-s);o[0]=x0+w;o[1]=y0+H*e;o[2]=z0-w;return o},PA=[0,0,0];
        const lt=a=>a<0?0:a<.15?1+1.5*(1-a/.15):Math.pow(Math.max(0,1-a/(FWT.lb*.85)),1.5);/* the burst's light: a flash, then fading as the stars burn out */
        let maxR=0;for(let k=0;k<n;k++)maxR=Math.max(maxR,Math.hypot(O[k*3]-cx,O[k*3+1]-cy,O[k*3+2]-cz)+RA[k]);
        const self={n,S,nv,maxR,st,lt,dt,SG,cy,FL,
          /* every star's position at age a (for the clearance check) */
          at(k,a,o){const td=TD[k],e=1-Math.exp(-a/td),rr=RA[k]*e;o[0]=O[k*3]+D[k*3]*rr;o[1]=O[k*3+1]+D[k*3+1]*rr-VT[k]*(a-td*e);o[2]=O[k*3+2]+D[k*3+2]*rr;return o},T0,LF,
          upd(tc,t){const ta=tc-Tr-FWT.p,gt=Math.floor(t*.03);let vi=0;
          for(let k=0;k<n;k++){const age=ta-T0[k],lf=LF[k];
            if(age<0||age>lf){for(let j=0;j<=S;j++)SZ[vi++]=0;continue}
            const x=age/lf,I0=Math.min(1,.3+age*5)*(x<.72?1:Math.pow((1-x)/.28,1.4)*(x>.8?.45+.55*FWh(k*7.13+gt):1))*KI[k],m=CH>0?Math.min(1,Math.max(0,(x-CH)/.08)):0,hf=KI[k]>=.9&&age<.1?1-age/.1:0;
            const hr=((C1[k*3]+(C2[k*3]-C1[k*3])*m)*(1-hf)+cI.r*hf)*HI*I0,hg=((C1[k*3+1]+(C2[k*3+1]-C1[k*3+1])*m)*(1-hf)+cI.g*hf)*HI*I0,hb=((C1[k*3+2]+(C2[k*3+2]-C1[k*3+2])*m)*(1-hf)+cI.b*hf)*HI*I0;
            for(let j=0;j<=S;j++){const aj=age-j*dt,i=vi*3;if(aj<0){SZ[vi++]=0;continue}
              const td=TD[k],ex=Math.exp(-aj/td),e=1-ex,rr=RA[k]*e,dr=VT[k]*(aj-td*e)+SG*j*dt*j*dt;
              PS[i]=O[k*3]+D[k*3]*rr;PS[i+1]=O[k*3+1]+D[k*3+1]*rr-dr;PS[i+2]=O[k*3+2]+D[k*3+2]*rr;const yv=PS[i+1];if(yv<FL){SZ[vi++]=0;continue}const fl=yv<FL+.35?(yv-FL)/.35:1;
              if(!j){CL[i]=hr*fl;CL[i+1]=hg*fl;CL[i+2]=hb*fl;SZ[vi]=HS*(1+hf*.4)}
              else{const f=j/S,gap=(RA[k]/td*ex+VT[k])*dt,s0=TS*(1-.45*f),sz=Math.max(s0,gap*2.2),w=fl*TI*I0*Math.exp(-j*dt/TT)*Math.sqrt(s0/sz)*(GL?.3+1.4*(FWh(k*13.7+j*3.1+gt)>.55):1);
                if(TH){CL[i]=hr/HI*w;CL[i+1]=hg/HI*w;CL[i+2]=hb/HI*w}else{CL[i]=(TA.r+(TB.r-TA.r)*f)*w;CL[i+1]=(TA.g+(TB.g-TA.g)*f)*w;CL[i+2]=(TA.b+(TB.b-TA.b)*f)*w}SZ[vi]=sz}
              vi++}}
          /* the burst's flash at its centre */
          {const i=vi*3;if(n&&ta>=0&&ta<.12){const w=1-ta/.12;PS[i]=cx;PS[i+1]=cy;PS[i+2]=cz;SZ[vi]=R*.18*w+.05;CL[i]=cI.r*1.8*w*w;CL[i+1]=cI.g*1.8*w*w;CL[i+2]=cI.b*1.8*w*w}else SZ[vi]=0;vi++}
          if(FWG){/* 昇り曲導: the ember, slowing to the top and going out there */
            {const i=vi*3;if(tc<Tr){const s=tc/Tr,w=(s>.86?(1-s)/.14:1)*(1.25+.35*FWh(gt*1.7+b));path(s,PA);PS[i]=PA[0];PS[i+1]=PA[1];PS[i+2]=PA[2];SZ[vi]=.075;CL[i]=1.6*w;CL[i+1]=1.2*w;CL[i+2]=.75*w}else SZ[vi]=0;vi++}
            /* its tail: sparks shed along the climb that twinkle, drift and sink as they die */
            for(let k=0;k<NRS;k++){const te=(k+.5)/NRS*Tr*.96,a=tc-te,lf=.28+.32*FWh(k*3.3+b*7),i=vi*3;
              if(a<0||a>lf){SZ[vi++]=0;continue}path(te/Tr,PA);PS[i]=PA[0]+(FWh(k*1.7)-.5)*.09*a;PS[i+1]=PA[1]-.3*a*a;PS[i+2]=PA[2]+(FWh(k*2.9)-.5)*.09*a;
              const w=.85*Math.pow(1-a/lf,1.5)*(.3+1.1*(FWh(k*5.1+gt)>.5));CL[i]=1.2*w;CL[i+1]=.8*w;CL[i+2]=.36*w;SZ[vi]=.032;vi++}
            /* 昇り小花 */
            for(let f=0;f<NFL;f++){const te=Tr*(.32+.2*f),C0=FLc[f];path(te/Tr,PA);const fx=PA[0],fy=PA[1],fz=PA[2];
              for(let m=0;m<8;m++){const a=tc-te,lf=.5+.15*FWh(f*8+m+b);for(let j=0;j<2;j++){const aj=a-j*.035,i=vi*3;if(aj<0||a>lf){SZ[vi++]=0;continue}
                const e=1-Math.exp(-aj/.12),d=FD[(m+f*3)%8],w=(j?.4:1.5)*Math.pow(1-a/lf,1.2)*(a<.06?1.6:1);PS[i]=fx+d[0]*.2*e;PS[i+1]=fy+d[1]*.2*e-.25*(aj-.12*e);PS[i+2]=fz+d[2]*.2*e;
                CL[i]=C0.r*w;CL[i+1]=C0.g*w;CL[i+2]=C0.b*w;SZ[vi]=j?.026:.036;vi++}}}}
          B.up();const L=b*8;FWLB[L]=cx;FWLB[L+1]=cy;FWLB[L+2]=cz;FWLB[L+3]=R*(1-Math.exp(-Math.max(0,ta)/.3));FWLB[L+4]=cT.r;FWLB[L+5]=cT.g;FWLB[L+6]=cT.b;FWLB[L+7]=n&&ta>=0?lt(ta):0}};return self};
      /* the barge's smoke and the smoke at the burst (G3, G4): dark grey on the night sky, lit by the mortar's flash and the burst's light */
      const FWsmoke=(b,tc,x0,y0,z0,cx,cy,cz,R,cT,Ib,Fl)=>{if(!FWsmk)return;const P=FWsmk.P,Cc=FWsmk.C,Z=FWsmk.Z,A=FWsmk.A,cyc=FWT.P/1000,ta0=tc-FWT.r-FWT.p;
        for(let i=0;i<16;i++){const v=b*16+i,k=v*3;if(i<7){let a=tc-i*.015;if(a<0)a+=cyc;P[k]=x0+.05*a+(FWh(i*3.1+b)-.5)*.07;P[k+1]=y0+.03+.2*(1-Math.exp(-a/.8))+i*.012;P[k+2]=z0+.02*a+(FWh(i*5.3+b)-.5)*.07;
            Z[v]=.07+.09*Math.min(a,2.5);A[v]=.5*Math.exp(-a/1.4)*Math.min(1,a/.05);const l=.16+Fl*1.4*Math.max(0,1-a/.25);Cc[k]=l;Cc[k+1]=l*.82+.02;Cc[k+2]=l*.62+.04}
          else{const q=i-7;let a=ta0;if(a<0)a+=cyc;const d=FWh(q*7.7+b*3)*6.28,yy=FWh(q*2.3+b)*2-1,rr=Math.sqrt(1-yy*yy),s=R*.3*(1-Math.exp(-a/.5));
            P[k]=cx+Math.cos(d)*rr*s+.05*a;P[k+1]=cy+yy*s*.7-.02*a;P[k+2]=cz+Math.sin(d)*rr*s+.02*a;Z[v]=R*.2+.12*a;A[v]=.3*Math.exp(-a/1.8)*Math.min(1,a/.1);
            const l=ta0>=0?Ib*.55:0;Cc[k]=.05+cT.r*l;Cc[k+1]=.05+cT.g*l;Cc[k+2]=.06+cT.b*l}}FWsmk.up();FWsmk.o.geometry.attributes.alpha.needsUpdate=true};
      /* after the three shells (G3, G4): the burst's light on the water (a rippled mirror: each burst's glow and its broken reflection) and a flush of its colour over the town (the hemisphere light) */
      const FW2post=()=>{if(FWG<3)return;const W=[];L.all.forEach(c=>{if(!isW(c))return;const x=WX(c.i),z=WX(c.j),y=WY+.002;W.push(x,y,z,x,y,z+1,x+1,y,z+1,x,y,z,x+1,y,z+1,x+1,y,z)});if(!W.length&&!FWsmk)return;
        const U={uB:{value:[0,1,2].map(()=>new THREE.Vector4())},uC:{value:[0,1,2].map(()=>new THREE.Vector3())},uF:{value:[0,1,2].map(()=>new THREE.Vector4())},uE:{value:new THREE.Vector3()},uT:{value:0}};
        if(W.length){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(W,3));
          const m=new THREE.Mesh(g,new THREE.ShaderMaterial({uniforms:U,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2,
            vertexShader:'varying vec3 vP;void main(){vP=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
            fragmentShader:'uniform vec4 uB[3];uniform vec3 uC[3];uniform vec4 uF[3];uniform vec3 uE;uniform float uT;varying vec3 vP;void main(){vec3 V=normalize(vP-uE);'+
              'vec3 n=normalize(vec3(sin(vP.x*21.+uT*1.1)*.05+sin(vP.z*13.-vP.x*7.+uT*.7)*.05,1.,sin(vP.z*25.-uT*1.3)*.05+cos(vP.x*11.+vP.z*9.+uT*.9)*.04));vec3 Rr=reflect(V,n);vec3 a=vec3(0.);'+
              'for(int i=0;i<3;i++){vec3 D=uB[i].xyz-vP;float d=dot(D,Rr),rad=max(uB[i].w,.05),p=length(D-Rr*max(d,0.));a+=uC[i]*((d>0.?smoothstep(rad,rad*.2,p)*.5:0.)+.25/(1.+.3*dot(D.xz,D.xz)));'+
              'vec3 F=uF[i].xyz-vP;a+=vec3(1.,.72,.4)*uF[i].w*.6/(1.+50.*dot(F.xz,F.xz));}gl_FragColor=vec4(a,1.);}'}));m.frustumCulled=false;world.add(m)}
        const h0=hemi.intensity,hc=hemi.color.clone(),inv=new THREE.Matrix4();
        anim.push(t=>{let r=0,g=0,bb=0;for(let b=0;b<3;b++){const L=b*8,I=FWLB[L+7];U.uB.value[b].set(FWLB[L],FWLB[L+1],FWLB[L+2],FWLB[L+3]);U.uC.value[b].set(FWLB[L+4]*I,FWLB[L+5]*I,FWLB[L+6]*I);
            U.uF.value[b].set(FWLF[b*4],FWLF[b*4+1],FWLF[b*4+2],FWLF[b*4+3]);r+=FWLB[L+4]*I;g+=FWLB[L+5]*I;bb+=FWLB[L+6]*I}
          inv.copy(world.matrixWorld).invert();U.uE.value.copy(camera.position).applyMatrix4(inv);U.uT.value=t*.001;
          hemi.intensity=1;hemi.color.setRGB(hc.r*h0+r*.2,hc.g*h0+g*.2,hc.b*h0+bb*.2)})};
"""

# per shell, after the site: build, then the frame update
def region_c(F, G, page):
    out = []
    oldrise = page or G == 0
    newsys = page or F >= 2 or G >= 1
    oldburst = page or F in (0, 1)
    if oldrise: out.append(O_RISE_DECL)
    out.append(O_PH)
    if newsys:
        out.append("        /* [fireworks2] this shell's stars, rising ember and small flowers (one Points draw); the burst's centre is where the rise ends */\n"
                   "        const FU=" + ("FWF>=2||FWG?" if page else "") + "FWmk(b,rays,R,sx,by,sz,sx,y0,sz,cT,cI,wob)" + (":null" if page else "") + ";const BY=" + ("FU?FU.cy:by" if page else "FU.cy") + ";\n")
    if page:
        out.append("        window.__fw2=window.__fw2||{T:FWT,F:FWF,G:FWG,sh:[]};window.__fw2.sh[b]={ph,R,c:[sx,BY,sz],l:[sx,y0,sz],FU,st:FWF>=2?FWsty(b):FWF};window.__npFoc['launch'+b]={p:new THREE.Vector3(sx,y0,sz),face:0};\n")
    h = "        anim.push(t=>{"
    if page: h += "let tq=reduce.matches?FWT.r+FWT.p+.9:((t/FWT.P+ph)%1)*FWT.P/1000;if(window.__fwSolo!=null&&window.__fwSolo!==b)tq=FWT.P/1000-.01;"
    else: h += "const tq=reduce.matches?FWT.r+FWT.p+.9:((t/FWT.P+ph)%1)*FWT.P/1000;"
    h += "const bx=burst.position.x,bz=burst.position.z;"
    if page: h += "if(FWF===0)burst.quaternion.copy(camera.quaternion);"
    elif F == 0: h += "burst.quaternion.copy(camera.quaternion);"
    # the mortar's flash
    if page: fl = "pad.userData.f.material.opacity=FWG?Math.min(1,Math.max(0,1-tq/.15)*1.3):Math.max(0,1-tq/.21)*.9;"
    elif G == 0: fl = "pad.userData.f.material.opacity=Math.max(0,1-tq/.21)*.9;"
    else: fl = "pad.userData.f.material.opacity=Math.min(1,Math.max(0,1-tq/.15)*1.3);"
    h += "const pad=burst.userData.pad;if(pad){" + fl + ("if(FWG>=3)pad.userData.f.scale.setScalar(.75);" if page else ("pad.userData.f.scale.setScalar(.75);" if G >= 3 else "")) + "if(pad.userData.w)pad.position.y=y0+Math.sin(t*.0018+ph*9)*.01}\n"
    out.append(h)
    if oldrise:
        r = O_RISE_UPD.replace("/* launch: 0 .. .22 of the cycle */", "/* launch: the app's rise, 0 .. .924 s */").replace("if(u<.22){const v=u/.22,", "if(tq<FWT.r){const v=tq/FWT.r,").replace("yy=y0+(by-y0)*w", "yy=y0+(" + ("BY" if newsys else "by") + "-y0)*w")
        if page: r = r.replace("if(tq<FWT.r){", "if(!FWG&&tq<FWT.r){")
        out.append(r)
    if newsys:
        u = "          if(FU)FU.upd(tq,t);" if page else "          FU.upd(tq,t);"
        if page or G >= 3:
            u += ("if(FWG>=3){" if page else "{") + "FWLF[b*4]=sx;FWLF[b*4+1]=y0;FWLF[b*4+2]=sz;FWLF[b*4+3]=tq<.15?2*Math.pow(1-tq/.15,1.5):0;FWsmoke(b,tq,sx,y0,sz,sx,BY,sz,R,cT,FWLB[b*8+7],FWLF[b*4+3])}"
        out.append(u + "\n")
    if oldburst:
        ob = ("          {const f=(tq-FWT.r-FWT.p)/3.276;if(" + ("FWF>=2||" if page else "") + "f<0||f>=1){burst.visible=false" + (";if(FWF<2)FWLB[b*8+7]=0" if page else (";FWLB[b*8+7]=0" if G >= 3 else "")) + "}else{burst.visible=true;\n"
              "          const grow=1-Math.pow(1-Math.min(1,f*2.2),3),fade=f<.55?1:Math.max(0,1-(f-.55)/.45),tail=.02+f*.12;\n"
              "          core.scale.setScalar(.9*(1-Math.min(1,f*5))+.05);core.material.opacity=Math.max(0,1-f*5);\n")
        if page: ob += "          if(FWF===1)" + E2_UPD + "else{\n" + O_UPD + "}"
        elif F == 1: ob += "          " + E2_UPD
        else: ob += O_UPD
        ob += "          g.attributes.position.needsUpdate=true;g.attributes.color.needsUpdate=true;tg.attributes.position.needsUpdate=true;tg.attributes.color.needsUpdate=true"
        if page or G >= 3:
            ob += ";" + ("if(FWG>=3){" if page else "{") + "const L=b*8;FWLB[L]=bx;FWLB[L+1]=by;FWLB[L+2]=bz;FWLB[L+3]=R*grow;FWLB[L+4]=cT.r;FWLB[L+5]=cT.g;FWLB[L+6]=cT.b;FWLB[L+7]=fade*(f<.06?2.5:1)*(1-f*.5);FWsmoke(b,tq,bx,y0,bz,bx,by,bz,R,cT,FWLB[L+7],FWLF[b*4+3])}"
        ob += "}}"
        out.append(ob)
    out.append("})}FWspect();FW2post()}")
    return ''.join(out)

def reps(F, G, page=False):
    fv = "((window.__NP||{}).F|0)" if page else str(F)
    gv = "((window.__NP||{}).G|0)" if page else str(G)
    R = []
    pre = PRE.replace('@@F@@', fv).replace('@@G@@', gv)
    if not page:
        # main gets only the parts it uses
        if G < 3: pre = pre.replace("FWsmk=FWG>=3?", "FWsmk=false?")
    R.append(("fireworks2: shared setup before the three shells", O_LOOP, pre + O_LOOP))
    if page:
        R.append(("fireworks2: rays (page: flat or on a sphere)", O_RAYS, "const cM=new THREE.Color(),pe=FWF===1&&b===1;if(FWF>=1){" + N_LOOP + "}else{" + O_RAYS + "}"))
        R.append(("fireworks2: the old burst's objects only for F0/F1", O_OBJ, O_OBJ.replace("burst.add(lines,tips,core);", "if(FWF<2)burst.add(lines,tips,core);")))
    elif F >= 2:
        R.append(("fireworks2: rays on a sphere in the world (same 4 draws a ray)", O_RAYS, N_LOOP))
        R.append(("fireworks2: no disc objects", O_OBJ, "        const burst=new THREE.Group();/* [fireworks2] no flat disc: FWmk draws the stars */"))
    R.append(("fireworks2: comment", O_CMT, "A burst is drawn by [fireworks2] below (FWF/FWG); the rising trail stays upright in the world */"))
    R.append(("fireworks2: rise and burst, per shell", O_C, region_c(F, G, page)))
    return R

def apply(t, R, check=False, verbose=True):
    bad = []
    for name, old, new in R:
        a = t.count(old); b = t.count(new) if new and new != old else 0
        if verbose: print(f'{name}: old x{a}, new x{b}')
        if not (a == 1 and b == 0): bad.append(name)
    if bad: return None, bad
    for name, old, new in R:
        assert t.count(old) == 1, name
        t = t.replace(old, new)
    return t, []

if __name__ == '__main__':
    av = sys.argv[1:]; F = G = None; out = None; path = None; check = '--check' in av
    i = 0
    while i < len(av):
        a = av[i]
        if a == '--burst': F = int(av[i+1]); i += 2; continue
        if a == '--rise': G = int(av[i+1]); i += 2; continue
        if a == '-o': out = av[i+1]; i += 2; continue
        if a == '--check': i += 1; continue
        path = a; i += 1
    if F is None or G is None: print(__doc__); sys.exit(2)
    if F == 1: print('--burst 1 is the earlier 3D burst: use main_fix_fw3d.py --3d instead (and no --burst here)'); sys.exit(2)
    if not (0 <= F <= 6 and 0 <= G <= 4): print('--burst 0,2..6  --rise 0..4'); sys.exit(2)
    if F == 0 and G == 0: print('--burst 0 --rise 0 changes nothing'); sys.exit(2)
    path = path or '/home/user/name-town/index.html'
    t = open(path, encoding='utf-8').read()
    if 'FWspect()' not in t: print('main_fix_fw3d.py "pkg" is not applied to', path, '- apply it first'); sys.exit(1)
    if 'world-down droop' in t: print(path, 'has main_fix_fw3d.py --3d applied; this script replaces that burst: apply "pkg" only'); sys.exit(1)
    nt, bad = apply(t, reps(F, G))
    if bad: print('NOT applied:', bad); sys.exit(1)
    if check: print(f'check ok: all {len(reps(F,G))} replacements apply exactly once (nothing written)'); sys.exit(0)
    out = out or path
    open(out, 'w', encoding='utf-8').write(nt); print('written', out, f'(--burst {F} --rise {G})')
