#!/usr/bin/env python3
"""[tunnelwalk] people walk into the road tunnels and come out of them (「トンネルだけど、人が入れるようにできないかな？」).

Now: a road tunnel's bore (a round arch .35 across the axis) holds the carriageway only. The street's pavements run up to the portal's
headwall, which stands across them, so the walkers' pavement walk is cut 3 cm short of it and they turn round there (a dead end).
The railway tunnels stay rail-only (a single track under its overhead line in a bore .215 across: no room, and nobody walks on the line).

案1 歩道つきトンネル (参考: a Japanese two-lane road tunnel with a raised 歩道 and a railing on each side): the road bore becomes a
   flattened arch .45 across (springing .17, rise .31: its crown .48 as high as before but for .01), a raised sidewalk (.035, the
   pavement's height) runs in on each side behind a railing, the street's kerb stepping in under the headwall to meet it, and a lamp
   on each wall over it (every other place of the crown's lamps), glowing at night.
案2 人の通るトンネル (参考: a small pedestrian tunnel (人道トンネル) dug beside a road tunnel): the road bore narrows to .32 across, and
   beside it on each side a small arched tunnel for people only (.11 across, its crown .255 over the road) is cut in the same headwall,
   in line with the pavement, which runs straight into it, with lamps on its crown.
Both: where a pavement walk now reaches a bored portal's face, its end is a way in (as a way out over the island's edge): someone
   reaching it walks straight on in, darkening fragment by fragment as the cars do (the same depth ramp) and, deep in the dark
   (28 to 42 cm in), dissolving pixel by pixel, then is away a while; and people come back out of it, appearing in the dark and
   walking out. Nobody with a brim or an umbrella goes in, nobody goes in while someone is coming out there, and nobody comes out while someone is on that way.

usage: fix_tunnelwalk.py --variant {1,2} [--check] [--src IN] [-o OUT]   (default src: /home/user/name-town/index.html)
"""
import argparse, hashlib, pathlib, sys

MAIN = pathlib.Path('/home/user/name-town/index.html').resolve()
FORBID = MAIN.parent

# ---------------------------------------------------------------- shared: the walkers
WALK = [
    # the darkening of a walker's materials in a bore, and the ways in
    ("const CM=new Map(),clipM=m=>{let c=CM.get(m);if(!c){c=m.clone();c.clippingPlanes=CLIP;CM.set(m,c)}return c}",
     "const CM=new Map(),clipM=m=>{let c=CM.get(m);if(!c){c=m.clone();c.clippingPlanes=CLIP;if(TW.length)twDark(c);CM.set(m,c)}return c}"),
    ("const EX=nodes.filter(m=>{if(m.",
     "/* [tunnelwalk] the bored road portals people walk into (TW), and their walkers' darkening: per fragment, by its depth dd into the bore (as a car's, the same ramp), and from 28 to 42 cm in it\n"
     "           dissolves pixel by pixel (a fixed screen pattern, so it does not crawl), so one going in is gone in the dark and one coming out appears there; only in the hill's own cell, at its road's level */\n"
     "        const TW=TUNP.filter(p=>p.wk),twDark=m=>{const A={value:TW.map(p=>new THREE.Vector4(p.x,p.z,p.a,p.b))},B={value:TW.map(p=>new THREE.Vector4(p.ty,p.oF,p.thru?-p.oB:-Math.min(p.oF-.08,p.oB+.3),0))};\n"
     "          m.onBeforeCompile=sh=>{Object.assign(sh.uniforms,{uInvW:TUNU.uInvW,uWA:A,uWB:B});const n=TW.length;\n"
     "            sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nuniform mat4 uInvW;varying vec3 vTW;').replace('#include <project_vertex>','#include <project_vertex>\\nvTW=(uInvW*modelMatrix*vec4(transformed,1.)).xyz;');\n"
     "            sh.fragmentShader=sh.fragmentShader.replace('#include <common>',`#include <common>\\nuniform vec4 uWA[${n}],uWB[${n}];varying vec3 vTW;`).replace('#include <opaque_fragment>',\n"
     "              `{float k=0.,v=0.;for(int i=0;i<${n};i++){vec2 d=vTW.xz-uWA[i].xy;float dd=dot(d,uWA[i].zw);if(abs(d.x*uWA[i].w-d.y*uWA[i].z)<.5&&dd<.98&&abs(vTW.y-uWB[i].x-.2)<.3){k=max(k,smoothstep(-uWB[i].y,uWB[i].z,dd));v=max(v,smoothstep(.28,.42,dd));}}\n"
     "              if(v>fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))))discard;outgoingLight*=mix(vec3(1.),vec3(1.,.78,.5),min(1.,k*1.4)*.55)*(1.-.94*k);}\\n#include <opaque_fragment>`)};\n"
     "          m.customProgramCacheKey=()=>'twalk'+TW.length;m.needsUpdate=true};\n"
     "        const EX=nodes.filter(m=>{if(m."),
    # after EX: the tunnel ways join it (after its filter, which clears .out on every other node)
    ("/* [leaving] what each meeting point of walks is:",
     "/* [tunnelwalk] a pavement walk that reaches a bored portal's face (its sidewalk or its own small tunnel runs on in) ends at a way in: in along the bore's axis to 46 cm deep (tl), from where the walk ends */\n"
     "        nodes.forEach(m=>{if(m.e.length!==1||m.e[0].k!=='p')return;const p=TW.find(p=>Math.abs((m.x-p.x)*p.a+(m.z-p.z)*p.b)<.01&&Math.abs((m.x-p.x)*p.b-(m.z-p.z)*p.a)<.5);if(!p)return;\n"
     "          const s=m.e[0],k=s.A===m?0:s.K-1;m.x=s.f[k*3];m.y=s.f[k*3+1];m.z=s.f[k*3+2];m.out=[p.a,p.b];m.tl=.46;m.tw=p;EX.push(m)});\n"
     "        /* [leaving] what each meeting point of walks is:"),
    # back in at a way in: not into a tunnel's way while someone is on it, nor with a brim or an umbrella
    ("if(!en||!room([en.x,0,en.z],.15))continue;",
     "if(!en||!room([en.x,0,en.z],.15)||en.tw&&(w.wide||P.some(o=>o.en===en&&(o.m==='exit'||o.m==='enter'))))continue;"),
    ("w.en=en;w.m='enter';w.eu=.14;", "w.en=en;w.m='enter';w.eu=en.tl||.14;"),
    ("const e=.14+k*G.gap;", "const e=(en.tl||.14)+k*G.gap;"),
    ("if(w.m==='exit'&&w.eu>.14+(w.G?(w.G.m.length-1)*w.G.gap:0)){", "if(w.m==='exit'&&w.eu>(e.tl||.14)+(w.G?(w.G.m.length-1)*w.G.gap:0)){"),
    ("/* at a way out: on out over the edge */if(n?.out&&!w.home){",
     "/* at a way out: on out over the edge (or on into a tunnel: not with a brim or an umbrella, nor while someone is coming out of it) */if(n?.out&&!w.home&&!(n.tw&&(w.wide||P.some(o=>o!==w&&o.en===n&&o.m==='enter')))){"),
    # the portal's darkening material for what is built in the bore (as the cars'), and the TUNP entry: a way in when bored
    ("const tMesh=(parts,parent,k,F)=>{", "const tMesh=(parts,parent,k,F,U)=>{"),
    ("        else{const m=new THREE.Mesh(BGU.mergeGeometries(gs,false),TMAT[kd]);",
     "        /* [tunnelwalk] (dk#colour: lit, and darkened by its depth into the bore as a car is) */else if(kd[0]==='d'){const m=new THREE.Mesh(BGU.mergeGeometries(gs,false),tDark(mat(kd.slice(2)).clone(),U));m.castShadow=m.receiveShadow=true;m.userData.nosnow=1;if(RVT)m.userData.rvStill=1;parent.add(m)}\n"
     "        else{const m=new THREE.Mesh(BGU.mergeGeometries(gs,false),TMAT[kd]);"),
    ("const bore=tunBoreOf(n,a,b),info=tunBuild((kd,g)=>parts.push([kd,g]),dh,false,capC(n),bore);RVT=1;tMesh(parts,world,k,F);RVT=0;",
     "const bore=tunBoreOf(n,a,b),info=tunBuild((kd,g)=>parts.push([kd,g]),dh,false,capC(n),bore),U=tUni();U.uTO.value.set(fx,ty,fz);U.uTD.value.set(a,0,b);U.uTa.value=info.oF;U.uTb.value=bore&&bore.thru?info.oB:Math.min(info.oF-.08,info.oB+.3);U.uTn.value=1;RVT=1;tMesh(parts,world,k,F,U);RVT=0;"),
    ("TUNP.push(Object.assign({c,n,k,a,b,x:fx,z:fz,ty,thru:!!(bore&&bore.thru)},info))};",
     "TUNP.push(Object.assign({c,n,k,a,b,x:fx,z:fz,ty,thru:!!(bore&&bore.thru),/* [tunnelwalk] people walk in where it is bored */wk:!!bore},info))};"),
    # the lamps' glow at night on the walls / crowns people walk under: moved toward the eye by its reach (only with the eye in front of the mouth)
    ("    const tNight=(toW,info)=>{if(!lit)return;",
     "    /* [tunnelwalk] a walkway lamp's glow: as the stadium's floodlights', just before it is drawn it is moved toward the eye by .4 of its size (and made as much smaller, so it looks the same),\n"
     "       so the wall beside the lamp does not cut it; only with the eye out in front of the mouth (nv: out of the bore), so seen from above or behind it stays in the hill, hidden */\n"
     "    const tEye=(sp,nv)=>{if(!sp)return;const P0=sp.position.clone(),s0=sp.scale.x,E=new THREE.Vector3();sp.onBeforeRender=(r,s,cam)=>{world.worldToLocal(E.setFromMatrixPosition(cam.matrixWorld)).sub(P0);const d=E.length();E.divideScalar(d);\n"
     "      const m=s0*.4*THREE.MathUtils.smoothstep(E.dot(nv),.05,.35);sp.position.copy(P0).addScaledVector(E,m);sp.scale.setScalar(s0*(d-m)/d);sp.updateMatrixWorld()}};\n"
     "    const tNight=(toW,info)=>{if(!lit)return;{const nv=toW(0,0,1).sub(toW(0,0,0)).normalize();info.wl.forEach(([u,y,o,s])=>{const p=toW(u,y,o);tEye(glow(p.x,p.y,p.z,s),nv)})}"),
]

# ---------------------------------------------------------------- 案1 歩道つきトンネル
V1 = [
    ("/* the road bore's radius: a car in its lane (outer corner .287 off the axis) keeps .06 clear of the lining and the arch */const TRR=.35;",
     "/* the road bore: [tunnelwalk] a flattened arch, TRR across the axis, rising TRV over its springing at TRH (TRE: how much less it rises than it is wide), with a raised sidewalk behind a railing\n"
     "       each side (.335 to the wall): a car in its lane (outer corner .287 off the axis) keeps .048 clear of the railing, and a walker on the sidewalk (.395 off the axis, 3.5 cm round) 1 cm of the lining to the top of the head */const TRR=.45,TRV=.31,TRH=.17,TRE=TRV-TRR;"),
    ("const archP=(r,hs,y0,n=12)=>{const p=[[-r,y0],[-r,hs]];for(let k=1;k<n;k++){const a=Math.PI-Math.PI*k/n;p.push([r*Math.cos(a),hs+r*Math.sin(a)])}",
     "/* (e: an arch rising e more than it is wide, a half ellipse; [tunnelwalk]) */const archP=(r,hs,y0,n=12,e=0)=>{const p=[[-r,y0],[-r,hs]];for(let k=1;k<n;k++){const a=Math.PI-Math.PI*k/n;p.push([r*Math.cos(a),hs+(r+e)*Math.sin(a)])}"),
    ("const notchShape=(W,r,hs,y0,top)=>{const s=new THREE.Shape();s.moveTo(-W,y0);archP(r,hs,y0).forEach",
     "const notchShape=(W,r,hs,y0,top,e=0)=>{const s=new THREE.Shape();s.moveTo(-W,y0);archP(r,hs,y0,12,e).forEach"),
    ("const ringShape=(ri,ro,hs,y0)=>{const s=new THREE.Shape(),O=archP(ro,hs,y0),I=archP(ri,hs,y0).reverse();",
     "const ringShape=(ri,ro,hs,y0,e=0)=>{const s=new THREE.Shape(),O=archP(ro,hs,y0,12,e),I=archP(ri,hs,y0,12,e).reverse();"),
    ("const lining=(r,hs,oB,oF,colF,M=8)=>{const P=archP(r,hs,-.004),n=P.length,pos=[],nor=[],col=[],idx=[];\n      const NP=P.map(([u,y],k)=>{if(k<=1)return [1,0];if(k>=n-2)return [-1,0];const l=Math.hypot(u,y-hs);return [-u/l,-(y-hs)/l]});",
     "const lining=(r,hs,oB,oF,colF,M=8,e=0)=>{const P=archP(r,hs,-.004,12,e),n=P.length,pos=[],nor=[],col=[],idx=[];\n      const NP=P.map(([u,y],k)=>{if(k<=1)return [1,0];if(k>=n-2)return [-1,0];const nu=u/r/r,ny=(y-hs)/(r+e)/(r+e),l=Math.hypot(nu,ny);return [-nu/l,-ny/l]});"),
    ("const capGeo=(r,hs,o,rim,mid)=>{const P=archP(r,hs,-.004,16),",
     "const capGeo=(r,hs,o,rim,mid,e=0)=>{const P=archP(r,hs,-.004,16,e),"),
    ("const r=rail?.215:TRR,hs=rail?.3:.12,crown=hs+r,D=.14,",
     "const r=rail?.215:TRR,e=rail?0:TRE,hs=rail?.3:TRH,crown=hs+r+e,D=.14,"),
    ("let w=0;(rail?[]:lampA).forEach((L,i)=>{w+=Math.exp(-(((o-L)/.03)**2))*(1-lampK[i])*.6});const cf=Math.max(0,Math.min(1,(y-hs)/r))**2;\n        return base.add(warm.clone().multiplyScalar(w*cf*(night?.55:.2)*(1-t*.4)))};",
     "let w=0,v=0;(rail?[]:lampA).forEach((L,i)=>{const g=Math.exp(-(((o-L)/.03)**2))*(1-lampK[i]);w+=g*.6;if(i%2===0)v+=g*.7});const cf=Math.max(0,Math.min(1,(y-hs)/(r+e)))**2,\n"
     "          /* [tunnelwalk] (and a pool round each wall lamp over a sidewalk) */cv=rail?0:THREE.MathUtils.smoothstep(Math.abs(u),.3,.44)*Math.exp(-(((y-hs-.03)/.09)**2));\n"
     "        return base.add(warm.clone().multiplyScalar((w*cf+v*cv*(night?1.1:.6))*(night?.55:.2)*(1-t*.4)))};"),
    ("emit('lin',lining(r-.006,hs,oB,oF,colF,bore?26:10));if(!thru)emit('lin',capGeo(r-.003,hs,oB+.004,colF(oB,0,hs),tCol(night?'#050407':'#070609')));",
     "emit('lin',lining(r-.006,hs,oB,oF,colF,bore?26:10,e));if(!thru)emit('lin',capGeo(r-.003,hs,oB+.004,colF(oB,0,hs),tCol(night?'#050407':'#070609'),e));"),
    ("emit('film',film(r-.01,oB,D,", "emit('film',film(rail?r-.01:.33,oB,D,"),
    ("emit('#cfc9bd',ext(notchShape(W,r,hs,y0,[[W,Hw],[-W,Hw]]),-.012,D));\n      emit('#bdb6aa',ext(ringShape(r-.003,r+.034,hs,y0-.004),D-.004,D+.01));",
     "emit('#cfc9bd',ext(notchShape(W,r,hs,y0,[[W,Hw],[-W,Hw]],e),-.012,D));\n      emit('#bdb6aa',ext(ringShape(r-.003,r+(rail?.034:.02),hs,y0-.004,e),D-.004,D+.01));\n"
     "      /* [tunnelwalk] the sidewalks: the pavement's own height (.035) and colour, from the railing (.335) to the wall, from the bore's end to the hill's face; under the headwall the street's kerb\n"
     "         (.37) steps in to the railing's line on a strip to the headwall's front. On the kerb a railing (高欄: posts about every .1, a top rail and a middle rail) from the mouth to the end.\n"
     "         Lit, and darkened by depth as the cars are; a lamp on each wall over the sidewalk at every other crown lamp's place, fading into the dark as those do */\n"
     "      let wl=[];if(!rail){const o1=D+.004,o0=oB+.02,np=Math.max(2,Math.round((o1-o0)/.1)+1),yl=hs+.03,ul=(r-.006)*Math.sqrt(1-(.03/(r+e-.006))**2);[-1,1].forEach(s=>{const U=(a,b)=>s>0?[a,b]:[-b,-a];\n"
     "          if(oB<0)emit('dk#dcdcd8',bx(...U(.335,.447),-.005,.035,oB,0));emit('dk#dcdcd8',bx(...U(.335,.37),-.005,.035,Math.max(0,oB),oF));\n"
     "          for(let k=0;k<np;k++){const o=o1-(o1-o0)*k/(np-1);emit('dk#c9cdd1',bx(...U(.335,.343),.034,.13,o-.004,o+.004))}emit('dk#c9cdd1',bx(...U(.334,.344),.122,.134,o0-.006,o1+.006));emit('dk#c9cdd1',bx(...U(.336,.342),.08,.088,o0,o1));\n"
     "          const at=lampA.map((o,i)=>[s*(ul-.003),yl,o,lampK[i]]).filter((_,i)=>i%2===0);emit('lampI',{g:bx(-.006,.006,-.009,.009,-.012,.012),at});wl.push([s*(ul-.016),yl,at[0][2],.08])})}"),
    ("return {D,oF,oB,lampO,crown,Hw,r,hs}};", "return {D,oF,oB,lampO,crown,Hw,r,hs,wl}};"),
    ("const ok=S.every(q=>topY(n)-.08-q.yR>=(q.rail?.515:.12+TRR)+.03)", "const ok=S.every(q=>topY(n)-.08-q.yR>=(q.rail?.515:TRH+TRV)+.03)"),
    ("const holed=(q,o0,o1)=>{const r=(q.rail?.215:TRR)+.004,hs=q.rail?.3:.12,",
     "const holed=(q,o0,o1)=>{const r=(q.rail?.215:TRR)+.004,hs=q.rail?.3:TRH,"),
    ("const h=new THREE.Path(),P=archP(r,hs,-.014);", "const h=new THREE.Path(),P=archP(r,hs,-.014,12,q.rail?0:TRE);"),
    ("const {Hw,Ytop}=tunH(topY(n)-q.yR,.12+TRR);", "const {Hw,Ytop}=tunH(topY(n)-q.yR,TRH+TRV);"),
]

# ---------------------------------------------------------------- 案2 人の通るトンネル
V2 = [
    ("/* the road bore's radius: a car in its lane (outer corner .287 off the axis) keeps .06 clear of the lining and the arch */const TRR=.35;",
     "/* the road bore's radius: a car in its lane (outer corner .287 off the axis) keeps .027 clear of the lining and the arch; [tunnelwalk] beside it each side a small tunnel for people (人道トンネル),\n"
     "       centred TPU off the axis on the pavement's walking line, TPR round, springing at TPH: a walker in it (3.5 cm round) keeps 1.4 cm clear of its lining to the top of the head */const TRR=.32,TPU=.41,TPR=.055,TPH=.2;"),
    ("const notchShape=(W,r,hs,y0,top)=>{const s=new THREE.Shape();s.moveTo(-W,y0);archP(r,hs,y0).forEach(([u,y])=>s.lineTo(u,y));",
     "/* (pd: with the people's two small arches either side of the road's, [tunnelwalk]) */const notchShape=(W,r,hs,y0,top,pd)=>{const s=new THREE.Shape(),PA=c=>archP(TPR,TPH,y0).forEach(([u,y])=>s.lineTo(u+c,y));s.moveTo(-W,y0);if(pd)PA(-TPU);archP(r,hs,y0).forEach(([u,y])=>s.lineTo(u,y));if(pd)PA(TPU);"),
    ("emit('#cfc9bd',ext(notchShape(W,r,hs,y0,[[W,Hw],[-W,Hw]]),-.012,D));\n      emit('#bdb6aa',ext(ringShape(r-.003,r+.034,hs,y0-.004),D-.004,D+.01));",
     "emit('#cfc9bd',ext(notchShape(W,r,hs,y0,[[W,Hw],[-W,Hw]],!rail),-.012,D));\n      emit('#bdb6aa',ext(ringShape(r-.003,r+(rail?.034:.022),hs,y0-.004),D-.004,D+.01));\n"
     "      /* [tunnelwalk] the people's tunnels: each a lined tube as the road's (lit at the mouth, dark at the back, a dark end cap at a dead end), its floor the pavement's own (.035 high, lit and darkened\n"
     "         by depth as the cars are) from the bore's end to the hill's face, the street's kerb stepping in to its inner wall on a strip under the headwall, and a row of small lamps on its crown,\n"
     "         fading into the dark as the road's do */\n"
     "      let wl=[];if(!rail){const pN=Math.max(2,Math.round((oF-.05-lEnd)/.15)+1),pA=[...Array(pN)].map((_,i)=>oF-.05-i*(oF-.05-lEnd)/(pN-1)),pK=pA.map(o=>{const t=(oF-o)/(oF-oB);return thru?.2*t:THREE.MathUtils.smoothstep(t,.45,1.02)*.85}),\n"
     "          /* (a narrow tube: it is dark sooner than the road's, from just inside its mouth) */cP=(o,u,y)=>{const t=(oF-o)/(oF-oB),base=tLerp(night?nf:front,back,THREE.MathUtils.smoothstep(t,night?0:.1,.62)**(night?.9:1.15));let w=0;pA.forEach((L,i)=>{w+=Math.exp(-(((o-L)/.03)**2))*(1-pK[i])*.6});\n"
     "            return base.add(warm.clone().multiplyScalar(w*Math.max(0,Math.min(1,(y-TPH+.06)/(TPR+.06)))**2*(night?.55:.2)*(1-t*.4)))};\n"
     "        [-1,1].forEach(s=>{const c=s*TPU,sh=g=>g.translate(c,0,0);emit('lin',sh(lining(TPR-.006,TPH,oB,oF,cP,bore?26:10)));if(!thru)emit('lin',sh(capGeo(TPR-.003,TPH,oB+.004,cP(oB,0,TPH),tCol(night?'#050407':'#070609'))));\n"
     "          if(oB<0)emit('dk#dcdcd8',bx(c-TPR-.002,c+TPR+.002,-.012,.035,oB,0));emit('dk#dcdcd8',bx(...(s>0?[c-TPR,.37]:[-.37,c+TPR]),-.005,.035,Math.max(0,oB),oF));\n"
     "          emit('lampI',{g:bx(-.007,.007,-.006,.003,-.008,.008),at:pA.map((o,i)=>[c,TPH+TPR-.006-.004,o,pK[i]])});wl.push([c,TPH+TPR-.03,pA[0],.07])})}"),
    ("return {D,oF,oB,lampO,crown,Hw,r,hs}};", "return {D,oF,oB,lampO,crown,Hw,r,hs,wl}};"),
    ("s.closePath();\n        const h=new THREE.Path(),P=archP(r,hs,-.014);h.moveTo(P[0][0],P[0][1]);P.slice(1).forEach(([u,y])=>h.lineTo(u,y));h.closePath();s.holes.push(h);",
     "s.closePath();\n        const hole=(P,c=0)=>{const h=new THREE.Path();h.moveTo(P[0][0]+c,P[0][1]);P.slice(1).forEach(([u,y])=>h.lineTo(u+c,y));h.closePath();s.holes.push(h)};hole(archP(r,hs,-.014));\n"
     "        /* [tunnelwalk] and the people's two small tunnels beside the road's */if(!q.rail)[-1,1].forEach(e=>hole(archP(TPR+.004,TPH,-.014),e*TPU));"),
]

VARIANTS = {1: V1 + WALK, 2: V2 + WALK}


def apply(src, variant):
    h = src
    for old, new in VARIANTS[variant]:
        n = h.count(old)
        if n != 1:
            raise SystemExit('anchor x%d: %r' % (n, old[:90]))
        h = h.replace(old, new)
    return h


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=sorted(VARIANTS), required=True)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=str(MAIN))
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    src = pathlib.Path(a.src).read_text(encoding='utf8')
    out = apply(src, a.variant)
    if a.check:
        print('ok: variant %d, %d anchors, each once; src md5 %s' % (a.variant, len(VARIANTS[a.variant]), hashlib.md5(src.encode()).hexdigest()))
        return
    if not a.out:
        sys.exit('-o OUT is required (the main app is never written)')
    o = pathlib.Path(a.out).resolve()
    if o == MAIN or FORBID in o.parents or o.parent == FORBID:
        sys.exit('refusing to write under %s' % FORBID)
    o.write_text(out, encoding='utf8')
    print('wrote', o, len(out))


if __name__ == '__main__':
    main()
