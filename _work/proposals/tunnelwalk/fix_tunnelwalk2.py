#!/usr/bin/env python3
"""fix_tunnelwalk2.py: people walk into a road tunnel and come out of its other mouth (fix_tunnelwalk.py re-made on the current body).

Now: a road tunnel's bore holds the carriageway only; the street's pavements end at the portal's headwall, and the walkers turn round there.

Every bored road tunnel gets a walkway (a railway tunnel, and a road portal whose hill is not bored, stay as they are):
  歩道つきトンネル: the road bore becomes a flattened arch .465 each side of the axis (its crown as high as before), and the street's two pavements run
  on into it as they are: the same kerb line (.37 off the axis), the same height (.035) and the same colour, out to the bore's wall, so there is no
  step and no jog where they pass the mouth. A railing stands against each kerb's face inside the hill, and a small lamp on each wall over the walkway.
  The headwall is widened with the bore (.49 each side: still inside the street's cell; its coping is as it was).
The pavement's walk goes on in along the walkway.
  - Through a hill one cell deep the two mouths' walks meet in the middle: one walks straight through, in sight all the way.
  - A longer hill with a mouth at each end of the line (the pair that shares one name plate): the walk runs to the dark end of the bore (where the
    cars vanish); the walker darkens with its depth as the cars do, is gone in the dark, crosses the hill unseen in the time the way takes, and walks
    out of the far mouth's dark the same way.
  - A tunnel with one mouth (its road leaves the town through the hill, as the cars do): its dark end is a way out of the town and into it, as a
    pavement's end at the island's edge: one walks in and is gone in the dark, and people come walking out of the dark.
The two walkways are each walked one way (nobody can pass anybody on them): in on the left, as the cars drive, and out on the other side, so nobody
meets anybody inside and nobody waits at a mouth. One who comes to a mouth along the pavement on the way-out side turns back there as now, and so
does anyone with a brim or an umbrella, and a line of schoolchildren.

The town stays the same: the streets' pavement walks end where they ended (the headwall's place is kept as their end although people now pass it), the
walkways' walks are not counted where the people are set out, and no random draw is added, removed or moved while the town is made. The bore's crown,
the headwall's height, the name plate and the cars in the bore are as they were.

  python3 fix_tunnelwalk2.py --src IN (--check | -o OUT)
Every anchor must occur exactly once in IN or nothing is written; OUT may not be under /home/user/name-town."""
import argparse, os, sys

MAIN = '/home/user/name-town/'

TRR_A = "/* the road bore's radius: a car in its lane (outer corner .287 off the axis) keeps .06 clear of the lining and the arch */const TRR=.35;"
HEAD_A = "const tunBuild=(emit,dh,rail,grassC,bore,flat)=>{\n      const r=rail?.215:TRR,hs=rail?.3:.12,crown=hs+r,D=TUD,"
WALL_A = "emit('#cfc9bd',ext(notchShape(W,r,hs,y0,[[W,Hw],[-W,Hw]]),-.012,D));"
RING_A = "r+.034,hs,y0-.004),D-.004,D+.01));"
HOLE_A = "const holed=(q,o0,o1)=>{const r=(q.rail?.215:TRR)+.004,hs=q.rail?.3:.12,s=new THREE.Shape(),"

# ---------------------------------------------------------------- the portal that people walk through, and what stands in its bore
PORTAL = [
    # the bore's own darkening for what is built in it (as a car's)
    ("const tMesh=(parts,parent,k,F)=>{", "const tMesh=(parts,parent,k,F,U)=>{"),
    ("        else{const m=new THREE.Mesh(BGU.mergeGeometries(gs,false),TMAT[kd]);",
     "        /* [tunnelwalk] (dk#colour: a walkway's floor or railing: lit, and darkened by its depth into the bore as a car is) */else if(kd[0]==='d'){const m=new THREE.Mesh(BGU.mergeGeometries(gs,false),tDark(mat(kd.slice(2)).clone(),U));m.castShadow=m.receiveShadow=true;m.userData.nosnow=1;if(RVT)m.userData.rvStill=1;parent.add(m)}\n"
     "        else{const m=new THREE.Mesh(BGU.mergeGeometries(gs,false),TMAT[kd]);"),
    ("info=tunBuild((kd,g)=>parts.push([kd,g]),dh,false,capC(n),bore,flat);RVT=1;tMesh(parts,world,k,F);RVT=0;",
     "/* [tunnelwalk] a bored road tunnel has a walkway (wk: on its -u and its +u side, whether the ground beside the street stands in a retaining wall there, from below the bore's springing up: that wall's face runs into the mouth 1 mm outside the lining) */wk=bore?[-1,1].map(s=>{const m=C[c.i-b*s]?.[c.j+a*s];return wallAt(m,b*s,-a*s)&&!nbOf(m,b*s,-a*s)&&topY(m)-ty>=.25}):null,info=tunBuild((kd,g)=>parts.push([kd,g]),dh,false,capC(n),bore,flat,wk),U=tUni();U.uTO.value.set(fx,ty,fz);U.uTD.value.set(a,0,b);U.uTa.value=/* the walkway's own ramp starts from nothing at the hill's face, where it takes over from the street's pavement (a car's, and the road's film, start at the headwall's front), and is as deep as theirs where they are */0;U.uTb.value=info.oK;U.uTn.value=info.kM;"
     "if(bore&&!bore.thru)U.uTc.value.set(info.endC.r,info.endC.g,info.endC.b,.85);RVT=1;tMesh(parts,world,k,F,U);RVT=0;"),
    ("TUNP.push(Object.assign({c,n,k,a,b,x:fx,z:fz,ty,thru:!!(bore&&bore.thru)},info))};",
     "TUNP.push(Object.assign({c,n,k,a,b,x:fx,z:fz,ty,thru:!!(bore&&bore.thru),/* [tunnelwalk] with a walkway */wk:!!wk},info))};"),
]

# ---------------------------------------------------------------- the walkers
WALK = [
    # the walkways' walks, the pavements' old ends, and the walkers' darkening
    ("        /* no walk reaches the island's edge: it ends 6 cm short of it */",
     "        /* [tunnelwalk] TW: the mouths people walk into (with a walkway). A walk along each walkway (tw: its mouth p and its side s), from where the\n"
     "           street's pavement walk ends before the headwall, in to the middle of a hill one cell deep (where the far mouth's walk meets it) or to the dark end of a longer bore, 22 cm before its end wall.\n"
     "           They come after every other walk, so a town's other walks are listed as they were. twCut: the headwall's old place across a pavement (its front and a walker's radius): the streets'\n"
     "           pavement walks still end there, as long as they were, so the people are set out as before. twDark: a walker's darkening in those bores, per fragment by its depth (a car's own ramp and\n"
     "           end-wall tint), and over the last stretch of a dead end it dissolves pixel by pixel (a fixed screen pattern), so it is gone in the dark before its walk ends */\n"
     "        const TW=TUNP.filter(p=>p.wk),twCut=(x,z)=>TUNP.some(p=>{if(!p.wk)return false;const dd=(x-p.x)*p.a+(z-p.z)*p.b;return dd>-p.D-RW&&dd<.5&&Math.abs((x-p.x)*p.b-(z-p.z)*p.a)<.5}),\n"
     "          twDark=m=>{const n=TW.length,A={value:TW.map(p=>new THREE.Vector4(p.x,p.z,p.a,p.b))},B={value:TW.map(p=>new THREE.Vector4(p.ty,p.D,p.oK,p.kM))},E={value:TW.map(p=>new THREE.Vector4(p.endC.r,p.endC.g,p.endC.b,p.thru?0:.85))},H={value:TW.map(p=>-p.oB)};\n"
     "            m.onBeforeCompile=sh=>{Object.assign(sh.uniforms,{uInvW:TUNU.uInvW,uWA:A,uWB:B,uWC:E,uWE:H});\n"
     "              sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nuniform mat4 uInvW;varying vec3 vTW;').replace('#include <project_vertex>','#include <project_vertex>\\nvTW=(uInvW*modelMatrix*vec4(transformed,1.)).xyz;');\n"
     "              sh.fragmentShader=sh.fragmentShader.replace('#include <common>',`#include <common>\\nuniform vec4 uWA[${n}],uWB[${n}],uWC[${n}];uniform float uWE[${n}];varying vec3 vTW;`).replace('#include <opaque_fragment>',\n"
     "                `{for(int i=0;i<${n};i++){vec2 d=vTW.xz-uWA[i].xy;float dd=dot(d,uWA[i].zw);if(abs(d.x*uWA[i].w-d.y*uWA[i].z)<.5&&dd>-uWB[i].y&&dd<uWE[i]&&abs(vTW.y-uWB[i].x-.2)<.3){float k=uWB[i].w*(1.-pow(1.-pow(clamp((dd+uWB[i].y)/(uWB[i].y-uWB[i].z),0.,1.),1.8),2.2));\n"
     "                outgoingLight*=mix(vec3(1.),vec3(1.,.78,.5),min(1.,k*1.4)*.55)*pow(1.-.9*k,2.2);outgoingLight=mix(outgoingLight,uWC[i].rgb,uWC[i].a*smoothstep(-uWB[i].z-.45,-uWB[i].z-.1,dd));\n"
     "                if(uWC[i].a*smoothstep(uWE[i]-.5,uWE[i]-.26,dd)>.85*fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))))discard;}}}\\n#include <opaque_fragment>`)};\n"
     "            m.customProgramCacheKey=()=>'twalk'+n;m.needsUpdate=true};\n"
     "        TW.forEach(p=>[-1,1].forEach(s=>{const lx=-p.b*s,lz=p.a*s,dp=p.thru?.5:-p.oB-.22;SG.push({p:[p.x-p.a*.21+lx*PL,p.z-p.b*.21+lz*PL],q:[p.x+p.a*dp+lx*PL,p.z+p.b*dp+lz*PL],k:'p',o:[lx,lz],c:p.c,tw:{p,s}})}));\n"
     "        /* no walk reaches the island's edge: it ends 6 cm short of it */"),
    # the town's triangles near a walkway's floor in the hill's cells too
    ("if(IC[k]&&y0<TY[k]+.3&&y1>TY[k]-.2)f(i*Q+j)}};\n        L.all.forEach(c=>{TY[c.i*N+c.j]=topY(c)});",
     "if(IC[k]&&(y0<TY[k]+.3&&y1>TY[k]-.2||y0<TZ[k]+.3&&y1>TZ[k]-.2))f(i*Q+j)}};\n        L.all.forEach(c=>{TY[c.i*N+c.j]=topY(c)});\n"
     "        /* [tunnelwalk] (and near the street's level in the cells a tunnel's walkway runs through: TZ) */const TZ=new Float32Array(N*N).fill(-9);SG.forEach(s=>{if(s.tw)for(let k=0;k<=8;k++){const i=Math.floor(s.p[0]+(s.q[0]-s.p[0])*k/8+N/2),j=Math.floor(s.p[1]+(s.q[1]-s.p[1])*k/8+N/2);if(i>=0&&j>=0&&i<N&&j<N)TZ[i*N+j]=topY(s.c)}});"),
    ("const walk=(p,q,y0,n,yp,rw=RW,hd=HD,part=false,rg=false)=>{", "const walk=(p,q,y0,n,yp,rw=RW,hd=HD,part=false,rg=false,/* [tunnelwalk] cut(x,z): no way there either */cut=null)=>{"),
    ("&&free(x,z,y,rw,hd)?y:null}", "&&free(x,z,y,rw,hd)&&!(cut&&cut(x,z))?y:null}"),
    ("for(const s of SG){yield;const yp=s.yp??topY(s.c)+.035;",
     "for(const s of SG){yield;/* [tunnelwalk] a walkway's walk starts at the end of the street's pavement walk before the mouth (none there: no walk), and is made whole or not at all */if(s.tw){const m=nodes.find(m=>m.e.length===1&&m.e[0].k==='p'&&!m.e[0].tw&&Math.hypot(m.x-s.p[0],m.z-s.p[1])<.06);if(!m)continue;s.p=[m.x,m.z]}const yp=s.yp??topY(s.c)+.035;"),
    (":RW,HD,s.k==='p',s.k==='x'?2:true);", ":RW,HD,s.k==='p'&&!s.tw,s.k==='x'?2:true,s.k==='p'&&!s.tw?twCut:null);"),
    ("if(!w&&s.k==='p'&&(w=walk(s.q,s.p,yp,s.o,yp,RW,HD,true,true))){", "if(!w&&s.k==='p'&&!s.tw&&(w=walk(s.q,s.p,yp,s.o,yp,RW,HD,true,true,twCut))){"),
    # each walkway's walk and the far mouth's on the same line: joined in the middle, or from dark end to dark end
    ("        /* the ways out and in: where a pavement runs square off the island's edge",
     "        /* [tunnelwalk] a walkway's walk and the far mouth's on the same line (tw.o): through a hill one cell deep they share their middle end; in a longer hill one's dark end leads on, unseen, to the\n"
     "           other's (tq). A walk to the middle whose far one could not be made is taken out again (and its end with it) */\n"
     "        {const tw=WS.filter(s=>s.tw);tw.forEach(s=>{s.tw.o=tw.find(t=>t.tw.p!==s.tw.p&&t.tw.p.k===s.tw.p.k&&t.tw.s===-s.tw.s)});\n"
     "          for(const s of tw){if(s.tw.o){if(!s.tw.p.thru)s.B.tq=s.tw.o.B}else if(s.tw.p.thru){WS.splice(WS.indexOf(s),1);s.A.e.splice(s.A.e.indexOf(s),1);nodes.splice(nodes.indexOf(s.B),1)}}}\n"
     "        /* the ways out and in: where a pavement runs square off the island's edge"),
    ("        /* [leaving] what each meeting point of walks is:",
     "        /* [tunnelwalk] a walkway's dark end with no far mouth to come out of (a tunnel with one mouth: its road leaves the town): a way out and in, as a pavement's end at the island's edge (tw) */\n"
     "        WS.forEach(s=>{if(s.tw&&!s.tw.p.thru&&!s.B.tq){s.B.out=[s.tw.p.a,s.tw.p.b];s.B.tw=1;EX.push(s.B)}});\n"
     "        /* [leaving] what each meeting point of walks is:"),
    ("if(!en||!room([en.x,0,en.z],.15))continue;",
     "if(!en||!room([en.x,0,en.z],.15)||/* [tunnelwalk] in by a tunnel: nobody with a brim or an umbrella, no line of schoolchildren, and only along the walkway that leads out */en.tw&&(w.wide||w.G||en.e[0].tw.s<0))continue;"),
    ("const CN=nodes.filter(m=>(m.kd==='corner'||m.kd==='junc')&&m.e.some(e=>e.k==='p'));",
     "/* [tunnelwalk] (a walkway's dark end is no dead end: the way goes on) */nodes.forEach(m=>{if(m.tq)m.kd='mid'});\n        const CN=nodes.filter(m=>(m.kd==='corner'||m.kd==='junc')&&m.e.some(e=>e.k==='p'));"),
    ("const pv=WS.filter(s=>s.k==='p'&&!s.br)", "const pv=WS.filter(s=>s.k==='p'&&!s.br&&/* [tunnelwalk] nor a tunnel's walkways */!s.tw)"),
    ("const CM=new Map(),clipM=m=>{let c=CM.get(m);if(!c){c=m.clone();c.clippingPlanes=CLIP;CM.set(m,c)}return c},",
     "const CM=new Map(),clipM=m=>{let c=CM.get(m);if(!c){c=m.clone();c.clippingPlanes=CLIP;if(TW.length)twDark(c);CM.set(m,c)}return c},"),
    # unseen through the hill, and out at the far mouth
    ("for(const w of P){if(w.G&&w.G.m[0]!==w)continue;\n            if(w.m==='in'){",
     "for(const w of P){if(w.G&&w.G.m[0]!==w)continue;\n"
     "            /* [tunnelwalk] unseen through the hill (tun): after the time the way takes it is at the far walkway's dark end (tq), when there is room there, and walks out */\n"
     "            if(w.m==='tun'){if((w.tin-=dt)>0||!room([w.tq.x,0,w.tq.z],.09))continue;const s=w.tq.e[0];Object.assign(w,{s,d:-1,u:s.len,hs:[],ox:0,oz:0,ovx:0,ovz:0,st:0,m:'net',tq:null});pos(s,s.len,q);w.x=q[0];w.y=q[1];w.z=q[2];w.yaw=Math.atan2(s.p[0]-s.q[0],s.p[1]-s.q[1]);w.g.visible=true}\n"
     "            if(w.m==='in'){"),
    ("/* at a way out: on out over the edge */if(n?.out&&!w.home){",
     "/* [tunnelwalk] at a walkway's dark end: on, unseen, through the hill */if(n?.tq){w.m='tun';w.tq=n.tq;w.tin=Math.hypot(n.tq.x-n.x,n.tq.z-n.z)/w.v;w.g.visible=false;w.sq=w.yf=w.ys=null;continue}\n"
     "              /* at a way out: on out over the edge ([tunnelwalk] or on into the dark of a tunnel with one mouth: anyone) */if(n?.out&&(!w.home||n.tw)){"),
    ("const ok=(s,n)=>s.k!=='d'&&!(s.br&&R3.brShut)",
     "const ok=(s,n)=>s.k!=='d'&&/* [tunnelwalk] nobody with a brim or an umbrella, and no line of schoolchildren, into a tunnel's walkway; and each walkway is walked one way only, so nobody meets anybody on it and nobody has to wait at a mouth: in on the left (as the cars drive: the mouth's -u side), out on the other (which is the far mouth's left) */!(s.tw&&(w.wide||w.G||s.A===n&&s.tw.s>0))&&!(s.br&&R3.brShut)"),
    ("if(!o.length&&w.wide)o=n.e.filter(s=>s!==w.s&&s.k==='p');", "if(!o.length&&w.wide)o=n.e.filter(s=>s!==w.s&&s.k==='p'&&!s.tw);"),
    ("for(const s of m.e){if(s.k!=='p'&&s.k!=='x'||s===ex&&m===n)continue;", "for(const s of m.e){if(s.k!=='p'&&s.k!=='x'||s===ex&&m===n||/* [tunnelwalk] (nor the wrong way along a tunnel's walkway) */s.tw&&s.A===m&&s.tw.s>0)continue;"),
]

# ---------------------------------------------------------------- the wider bore, its headwall, and the pavements carried on into it
BORE = [
    (TRR_A, TRR_A + "/* [tunnelwalk] a road bore people walk through: a flattened arch, TWR each side of the axis, rising TWE more than that (less: a half ellipse) over its springing at .21 (its walls upright to above a walker's head), its crown as high as the round one's. TWK: the street's kerb line, which runs on into the bore (a car in its lane, outer corner .287 off the axis, keeps .074 clear of the railing at it; a walker on the pavement's line, out to .445, keeps .014 clear of the lining). TWW: its headwall's half width (the plain one's is .48), inside the street's cell and the coping's ends (.495) */const TWR=.465,TWE=-.205,TWK=.37,TWW=.49;"),
    ("const archP=(r,hs,y0,n=12)=>{const p=[[-r,y0],[-r,hs]];for(let k=1;k<n;k++){const a=Math.PI-Math.PI*k/n;p.push([r*Math.cos(a),hs+r*Math.sin(a)])}",
     "/* (e: an arch rising e more than it is wide, a half ellipse; [tunnelwalk]) */const archP=(r,hs,y0,n=12,e=0)=>{const p=[[-r,y0],[-r,hs]];for(let k=1;k<n;k++){const a=Math.PI-Math.PI*k/n;p.push([r*Math.cos(a),hs+(r+e)*Math.sin(a)])}"),
    ("const lining=(r,hs,yf,oB,oF,colF,M=8)=>{const P=archP(r,hs,yf),n=P.length,pos=[],nor=[],col=[],idx=[];\n      const NP=P.map(([u,y],k)=>{if(k<=1)return [1,0];if(k>=n-2)return [-1,0];const l=Math.hypot(u,y-hs);return [-u/l,-(y-hs)/l]});",
     "const lining=(r,hs,yf,oB,oF,colF,M=8,e=0)=>{const P=archP(r,hs,yf,12,e),n=P.length,pos=[],nor=[],col=[],idx=[];\n      const NP=P.map(([u,y],k)=>{if(k<=1)return [1,0];if(k>=n-2)return [-1,0];const nu=u/r/r,ny=(y-hs)/(r+e)/(r+e),l=Math.hypot(nu,ny);return [-nu/l,-ny/l]});"),
    ("const capGeo=(r,hs,o,rim,mid)=>{const P=archP(r,hs,-.004,16),", "const capGeo=(r,hs,o,rim,mid,e=0)=>{const P=archP(r,hs,-.004,16,e),"),
    (HEAD_A, "const tunBuild=(emit,dh,rail,grassC,bore,flat,wk)=>{\n      const r=rail?.215:wk?TWR:TRR,e=wk?TWE:0,hs=rail?.3:wk?.21:.12,crown=hs+r+e,D=TUD,"),
    ("W=.48,y0=-.02;", "W=wk?TWW:.48,y0=-.02;"),
    ("const cf=Math.max(0,Math.min(1,(y-hs)/r))**2;", "const cf=Math.max(0,Math.min(1,(y-hs)/(r+e)))**2;"),
    ("oB,oF,colF,bore?26:10);g.userData.dead=!thru;", "oB,oF,colF,bore?26:10,e);g.userData.dead=!thru;"),
    ("not black */));", "not black */,e));"),
    ("emit('film',film(r-.006,oB,D,", "emit('film',film(wk?/* [tunnelwalk] to 3 mm inside the pavements' kerbs */TWK+.003:r-.006,oB,D,"),
    (WALL_A, "/* [tunnelwalk] the headwall and the arch trim of a bore people walk through: upright piers and trim legs to the springing, and over them the wall and the trim round the flattened arch, each a piece of its own (so nothing that spans from the ground to the arch lies over the walkway). Beside a retaining wall the trim has no leg (it would stand 3 mm proud of that wall's face, a sliver down to the pavement), and its inner edge leaves the springing from behind the wall's face: the arch's trim grows out of the wall, and below it the wall runs straight into the lining */\n"
     "      if(wk){const A=q=>archP(q,hs,hs,12,e).slice(1,-1),S=new THREE.Shape(),G=new THREE.Shape();S.moveTo(-W,hs);A(r).forEach(([u,y])=>S.lineTo(u,y));S.lineTo(W,hs);S.lineTo(W,Hw);S.lineTo(-W,Hw);S.closePath();emit('#cfc9bd',ext(S,-.012,D));\n"
     "        G.moveTo(-r-.02,hs);A(r+.02).slice(1).forEach(([u,y])=>G.lineTo(u,y));{const I=A(r-.008);if(wk[0])I[0][0]=.0045-r;if(wk[1])I[I.length-1][0]=r-.0045;I.reverse().forEach(([u,y])=>G.lineTo(u,y))}G.closePath();emit('#bdb6aa',ext(G,D-.004,D+.01));\n"
     "        [-1,1].forEach(s=>{const U=(a,b)=>s>0?[a,b]:[-b,-a];emit('#cfc9bd',bx(...U(r,W),y0,hs,-.012,D));if(!wk[(s+1)/2])emit('#bdb6aa',bx(...U(r-.008,r+.02),y0-.004,hs,D-.004,D+.01))})}else{" + WALL_A),
    (RING_A, RING_A + "}\n"
     "      /* [tunnelwalk] the walkways: the street's two pavements carried on into the hill as they are (their kerb line TWK, their height .035 and their colour: no step and no jog at the mouth), out to the bore's wall,\n"
     "         from the hill's face (where the street's pavement ends) to the bore's end; against the kerb's face, standing on the road, a railing (posts about every .1, a top rail and a middle rail: all of it short of a walker on the pavement's line, who comes to 5 mm from the kerb's edge) from just inside the hill's face:\n"
     "         to 2 cm before a dead end, and through a hill to the middle, where the far mouth's railing meets it (its last post half a bay short of there, so the bays run on evenly). On each wall over the\n"
     "         walkway, above the heads, a small lamp at every other crown lamp's place, fading into the dark as those do. Floor and railing are lit, and darkened by depth with the cars' curve, from no darkening at the hill's face (so the pavement is one strip of one colour across the mouth) to the bore's full dark where the road's is */\n"
     "      if(wk){const o0=thru?oB:oB+.02,o1=-.004,np=Math.max(2,Math.round((o1-o0)/.1)+(thru?0:1)),yl=.26,ul=(r-.006)*Math.sqrt(1-((yl-hs)/(r+e-.006))**2),kp='dk'+pvC('#dcdcd8');[-1,1].forEach(s=>{const U=(a,b)=>s>0?[a,b]:[-b,-a];\n"
     "          emit(kp,bx(...U(TWK,r+.002),-.005,.035,oB,0));\n"
     "          for(let k=0;k<np;k++){const o=o1-(o1-o0)*k/(np-(thru?.5:1));emit('dk#c9cdd1',bx(...U(TWK-.007,TWK),-.003,.13,o-.004,o+.004))}emit('dk#c9cdd1',bx(...U(TWK-.009,TWK+.002),.122,.134,o0-(thru?0:.006),o1+.002));emit('dk#c9cdd1',bx(...U(TWK-.006,TWK-.001),.08,.088,o0,o1));\n"
     "          emit('lampI',{g:bx(-.006,.006,-.009,.009,-.012,.012),at:lampA.map((o,i)=>[s*(ul-.004),yl,o,lampK[i]]).filter((_,i)=>i%2===0)})})}"),
    ("-.484,.484));", "-(wk?/* [tunnelwalk] between the wider headwall's ends and the coping's */.4925:.484),wk?.4925:.484));"),
    # the hill's bore and the road on its floor
    ("bx(-TRR-.004,TRR+.004,-.013,0,o0,0)", "bx(/* [tunnelwalk] the road on the floor: out to under the pavements' kerbs in the hill, and its skin under the headwall to 2 mm short of them */-TWK-.004,TWK+.004,-.013,0,o0,0)"),
    (".002-TRR,TRR-.002)", ".002-TWK,TWK-.002)"),
    (HOLE_A, "const holed=(q,o0,o1)=>{const wk=!q.rail,r=(q.rail?.215:TWR)+.004,e=wk?TWE:0,hs=q.rail?.3:.21,s=new THREE.Shape(),"),
    ("const h=new THREE.Path(),P=archP(r,hs,-.014);", "const h=new THREE.Path(),P=archP(r,hs,-.014,12,e);"),
]

RULES = BORE + PORTAL + WALK


def apply(h):
    R = RULES
    for a, b in R:
        n = h.count(a)
        if n != 1:
            raise SystemExit('anchor x%d: %r' % (n, a[:90]))
    for a, b in R:
        if h.count(a) != 1:
            raise SystemExit('anchor lost after an earlier change: %r' % a[:90])
        h = h.replace(a, b)
    return h, len(R)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='only check that every anchor occurs exactly once')
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', dest='out')
    a = ap.parse_args()
    h, n = apply(open(a.src, encoding='utf-8').read())
    if a.check:
        print('ok: %d anchors, each once, in %s' % (n, a.src))
        return
    if not a.out:
        sys.exit('give -o OUT')
    out = os.path.realpath(a.out)
    if out == MAIN.rstrip('/') or out.startswith(MAIN):
        sys.exit('refusing to write under ' + MAIN)
    open(out, 'w', encoding='utf-8').write(h)
    print('wrote', out)


if __name__ == '__main__':
    main()
