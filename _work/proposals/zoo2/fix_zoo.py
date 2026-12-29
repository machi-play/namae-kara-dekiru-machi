#!/usr/bin/env python3
"""zoo2: the zoo landmark (3x3) -- later_list items 10, 11, 16, 17, 19, 45 (decided, one setting) and 20 (the round flower bed, variants).

 10  the paw badge sat half sunk in the name board (centre .79, board top .76): it now sits on the arch's crown (centre .865, crown top .805).
 11  the gate leaves stand open wider: 72 deg -> 85 deg (1.25 -> 1.48 rad), hung 7 mm in from the pillars so the opened leaves clear the pillars' faces.
 16  the green arch ran up through the pillars and out of the red balls. The balls stay where they are; the arch is now an arc through both
     balls' centres (crown kept at .78), so each end runs straight into its ball toward the centre and ends hidden inside it; a gold collar
     sits round the arch where it enters each ball.
 17  the child's red balloon (string and balloon) is gone; the child stays.
 19  the lions' den (the grey rock dome with a dark mouth over the pen's front rail) is gone; the flat rock the lion lies on stays.
 45  a zoo with no street within three plots of it (at any level; 4 hill towns of 260 scanned) gets a footpath of paving stones from its gate
     to the nearest pavement, in the landmarks' footpath build (lmground 案1: '#dedad2', .36 wide, 3 mm under to 12 mm above the grass):
     over open grass only (no house, tree, field, pond or flight; scattered flowers give way), one level at a time by a flight of steps
     (the town's own level flights), and down the retaining wall to the pavement by the town's wall flight with a railed landing where the
     street is lower. Trees are not moved onto it, no grass tufts grow on it. Winter: damp paving swept down the middle with snow banked
     along both sides and trodden patches, as the heart plaza's way in (item 44), kept out of the app's snow cover.
 20  the round flower bed in the middle (--variant N):
       0 現在 (unchanged)   1 季節の花壇   2 トピアリー（ゾウ）   3 ヤシとカンナ   4 グラスと多年草

usage:  python3 fix_zoo.py [--check] [--variant N] [--param] [SRC [DST]]
   --check    only verify every anchor occurs exactly once (nothing written)
   --variant  the flower bed (item 20): 0 (default) = as it is, 1..4 as above
   --param    (test pages only) the fixes and all bed variants, chosen at build time by window.__ZOV (0 = the app as it is)
SRC defaults to /home/user/name-town/index.html; DST defaults to SRC (in place). Every replacement must match exactly once or nothing is written.
"""
import sys

# ---------------------------------------------------------------- 10, 11, 16: the gate
GATE = [
    ("{add(new THREE.TorusGeometry(.32,.025,8,32,Math.PI),'#3f8f45',0,.46,E);",
     "{/* the arch springs from the red balls: an arc through both balls' centres (crown at .78, as before), so each end runs straight into its ball toward the centre and ends hidden inside it; a gold collar round the arch where it enters each ball */"
     "const AY=.3938,AR=.78-AY,A0=Math.atan2(.61-AY,.32),AC=.057/AR/* the collar's middle, .057 along the arch from a ball's centre (the ball's radius .055) */;add(new THREE.TorusGeometry(AR,.022,8,40,Math.PI-2*A0).rotateZ(A0),'#3f8f45',0,AY,E)/* thinner than the name board is deep, so it stays behind the board's faces */;"
     "[A0+AC,Math.PI-A0-AC].forEach(t=>{const m=add(new THREE.CylinderGeometry(.03,.03,.03,16),'#d8ae4a',AR*Math.cos(t),AY+AR*Math.sin(t),E,{flatShading:false,roughness:.45,metalness:.3});m.rotation.z=t});"),
    # 10: the badge stands on the crown, clear above the board
    ("const pm=new THREE.MeshStandardMaterial({map:pt,roughness:.7});add(new THREE.CylinderGeometry(.065,.065,.025,24).rotateX(Math.PI/2),'#3f8f45',0,.79,E);[1,-1].forEach(e=>{const f=new THREE.Mesh(new THREE.CircleGeometry(.058,24),pm);f.position.set(0,.79,E+e*.0130)",
     "/* the paw badge sits on the arch's crown (top .802), clear above the name board */const pm=new THREE.MeshStandardMaterial({map:pt,roughness:.7}),BY=.865;add(new THREE.CylinderGeometry(.065,.065,.025,24).rotateX(Math.PI/2),'#3f8f45',0,BY,E);[1,-1].forEach(e=>{const f=new THREE.Mesh(new THREE.CircleGeometry(.058,24),pm);f.position.set(0,BY,E+e*.0130)"),
    # 11: the leaves stand open wider
    ("h.position.set(e*.26,.03,E);h.rotation.y=e*1.25;", "h.position.set(e*.253,.03,E);h.rotation.y=e*1.48/* open about 85 degrees, hung 7 mm off the pillar so the leaf clears its face */;"),
    ("/* ---- the gate: cream pillars with red balls, a green arch with the name and a paw badge, grille gates swung open ---- */",
     "/* ---- the gate: cream pillars with red balls, a green arch between the balls with the name and a paw badge on its crown, grille gates swung wide open ---- */"),
]

# ---------------------------------------------------------------- 17: the balloon; 19: the den
BALLOON = [
    ("\n        {/* a child's balloon */const bx=.12,bz=.6;rod(bx+.01,.14,bz,bx+.02,.32,bz,.0015,'#ffffff');add(SPH(.03,12,10).scale(1,1.2,1),'#e0453c',bx+.02,.35,bz,{flatShading:false,roughness:.3})}}", "}"),
]
DEN = [
    ("\n        {/* the lions' den: a low grey rock dome with a dark mouth facing the walk */const cx=-.6,cz=.4;add(SPH(.14,16,10,0,Math.PI*2,0,Math.PI/2).scale(1.1,.9,1),rockC,cx,.03,cz,{flatShading:true,roughness:.95});\n          const m=add(SPH(.075,14,8,0,Math.PI,0,Math.PI/2),'#3a332d',cx,.031,cz+.105,{side:THREE.DoubleSide})}", ""),
    ("a lion lying on a flat rock by its den, penguins", "a lion lying on a flat rock, penguins"),
]

# ---------------------------------------------------------------- 45: the footpath from a road-less zoo's gate to the street
PLAN = r"""
    /* [zoo2] a zoo with no street within three plots of it (at any level) gets a footpath of paving stones from its gate to the nearest pavement (ZPATH: its plots in order,
       each with the side it comes in by e, the side it leaves by x, whether a flight stands at that side (fin, fout), and at the last the drop to the street):
       over open grass only (no house, tree, field, pond or flight of steps; scattered flowers give way to it), one level at a time by a flight of steps,
       and where its street is lower, down the retaining wall by the wall flight with a railed landing (as under a house door).
       The cheapest way wins: a plot 1, a flight 3, a turn .3, a plot of flowers .5, the wall flight 3 and 1 a level more. Trees are not moved onto it */
    const ZPATH=[];{const seen=new Set();L.all.forEach(c0=>{const R=c0.o?.k==='lm'&&c0.o.ref;if(!R||R.lm!=='zoo'||(R.S||2)!==3||seen.has(R))return;seen.add(R);const fo=faceOf(R.gi,R.gj,false,3);if(fo.d)return;
      const fa=Math.round(Math.sin(fo.r)),fb=Math.round(Math.cos(fo.r)),i0=R.gi-1,j0=R.gj-1,
        ok=c=>!!c&&!isW(c)&&c.t==='grass'&&!c.o&&!c.fld&&!c.wet&&!c.pond&&!c.bsn&&!c.grv&&!c.rail&&!c.fallc&&!c.fore&&!c.fst&&!STAIRS.has(c),st=C[i0+1+fa*2]?.[j0+1+fb*2];
      if(!ok(st)||Math.abs(topY(st)-topY(C[i0][j0]))>.05)return;
      const D4=[[1,0],[-1,0],[0,1],[0,-1]],K=(c,d,dn)=>((c.i*N+c.j)*4+d)*2+(dn?1:0),dist=new Map(),prev=new Map(),Q=[];let best=null;
      const push=(c,d,dn,co,pk)=>{const k=K(c,d,dn);if(dist.has(k)&&dist.get(k)<=co)return;dist.set(k,co);prev.set(k,[pk,c]);Q.push([co,c,d,dn,k])};
      push(st,D4.findIndex(([a,b])=>a===fa&&b===fb),false,0,null);
      while(Q.length){let bi=0;Q.forEach((q,i)=>{if(q[0]<Q[bi][0])bi=i});const [co,c,d,dn,k]=Q.splice(bi,1)[0];if(dist.get(k)<co)continue;if(best&&co>=best.co)break;
        D4.forEach(([a,b],nd)=>{const n=C[c.i+a]?.[c.j+b];if(!n)return;const dh=topY(c)-topY(n);
          /* its street: a straight one alongside, level with it or up to two levels below, reached across the pavement on that side */
          if(n.t==='road'&&!n.rail&&(n.dir==='i'?b:n.dir==='j'?a:0)&&dh>-.05&&dh<.65){const tc=co+.5+(dh>.05?3+dh/.3-1:0);if(!best||tc<best.co)best={co:tc,k,a,b,dh}}
          if(!ok(n)||Math.abs(dh)>.35)return;const up=dh<-.05,down=dh>.05;/* a plot it steps down into and climbs out of again holds both flights: only on opposite sides */if(up&&dn&&nd!==d)return;
          push(n,nd,down,co+1+(n.flw?.5:0)+(up||down?3:0)+(nd!==d?.3:0),k)})}
      if(!best)return;const P=[];for(let k=best.k;k!=null;){const [pk,c]=prev.get(k);P.unshift(c);k=pk}
      P.forEach((c,t)=>{const p=P[t-1],q=P[t+1];ZPATH.push({c,e:p?[p.i-c.i,p.j-c.j]:[-fa,-fb],x:q?[q.i-c.i,q.j-c.j]:[best.a,best.b],fin:!!p&&topY(p)>topY(c)+.05,fout:!!q&&topY(q)>topY(c)+.05,gate:!p,end:q?null:best.dh});
        if(q&&Math.abs(topY(q)-topY(c))>.05){const [u,l]=topY(c)>topY(q)?[c,q]:[q,c];addLS(u,l.i-u.i,l.j-u.j)}c.clear=true;delete c.flw});
      const E=P[P.length-1];if(best.dh>.05)STAIRS.set(E,{a:best.a,b:best.b,c:[WX(E.i)+.5,WX(E.j)+.5],mid:1})})}"""

DRAW = r"""
    /* [zoo2] the zoo's footpath (ZPATH): paving stones .36 wide in the landmarks' footpath stone, 3 mm under the grass to 12 mm above it; from under the zoo's ground at the gate
       to the foot (under its first step) or the top of each flight, and on 4 cm into the pavement, or to just short of the retaining wall's cope above the wall flight.
       At a turn the two runs meet edge to edge, so no two tops overlap. In winter, as the heart plaza's way in: damp paving swept down the middle, snow banked along
       both sides with trodden patches (one plan texture over the whole way), kept out of the app's snow cover */
    yield;if(ZPATH.length){const w=.36,RS=[],CL=[];
      ZPATH.forEach(({c,e,x,fin,fout,gate,end})=>{const x0=WX(c.i)+.5,z0=WX(c.j)+.5,ty=topY(c),/* 3.5 mm short of the edge above a flight down (the top step stands on the plot's edge) */eg=([a,b])=>lsAt(c,a,b)?.4965:.5,s0=gate?.56:fin?.149:eg(e),s1=end==null?(fout?.149:eg(x)):end>.05?.29:.54,
          /* a straight stretch over several plots is one slab, so no slab ends on a plot's edge (where it would lie in the plane of the ground's side) */
          run=([a,b],p0,p1)=>{if(p1-p0<.002)return;const m=(p0+p1)/2,r=[a?p1-p0:w,a?w:p1-p0,x0+a*m,ty,z0+b*m],L=RS[RS.length-1],k=a?0:1,K=a?2:4,P=a?4:2;
            if(L&&L[3]===ty&&L[1-k]===w&&Math.abs(L[P]-r[P])<1e-6&&Math.abs(Math.abs(L[K]-r[K])-(L[k]+r[k])/2)<1e-6){const lo=Math.min(L[K]-L[k]/2,r[K]-r[k]/2),hi=Math.max(L[K]+L[k]/2,r[K]+r[k]/2);L[k]=hi-lo;L[K]=(lo+hi)/2}else RS.push(r)};
        if(e[0]===-x[0]&&e[1]===-x[1])run(x,-s0,s1);else{run(e,-w/2,s0);run(x,w/2,s1)}
        if(gate)CL.push([x0+e[0]*s0,z0+e[1]*s0]);CL.push([x0,z0]);if(end!=null)CL.push([x0+x[0]*s1,z0+x[1]*s1])});
      if(!winter)RS.forEach(([sx,sz,X,y,Z])=>box(sx,.015,sz,X,y-.003,Z,'#dedad2',{},0,false));
      else{const xs=RS.flatMap(r=>[r[2]-r[0]/2,r[2]+r[0]/2]),zs=RS.flatMap(r=>[r[4]-r[1]/2,r[4]+r[1]/2]),X0=Math.min(...xs),Z0=Math.min(...zs),SX=Math.max(...xs)-X0,SZ=Math.max(...zs)-Z0,PX=160,
          cv=document.createElement('canvas');cv.width=Math.ceil(SX*PX);cv.height=Math.ceil(SZ*PX);const x=cv.getContext('2d'),q=rng(0x2f0),U=([px,pz])=>[(px-X0)*PX,(pz-Z0)*PX],SH=w*.55*PX;
        /* damp paving: flagstones in three warm greys, darkened by the wet */
        x.fillStyle='#a89b8b';x.fillRect(0,0,cv.width,cv.height);const fs=PX*.09;for(let v=0,r=0;v<cv.height;v+=fs,r++)for(let u=-(r%2)*fs/2;u<cv.width;u+=fs){const t=q();x.fillStyle=t<.33?'#b9ad9d':t<.66?'#b3a696':'#bfb3a3';x.fillRect(u+1.5,v+1.5,fs-3,fs-3)}
        const sn=document.createElement('canvas');sn.width=cv.width;sn.height=cv.height;const s=sn.getContext('2d');s.fillStyle=SNW;s.fillRect(0,0,sn.width,sn.height);
        for(let i=0;i<sn.width*sn.height/600;i++){const r=6+q()*20;s.fillStyle=q()<.5?'rgba(150,166,188,.08)':'rgba(250,252,255,.16)';s.beginPath();s.ellipse(q()*sn.width,q()*sn.height,r,r*.6,q()*3,0,6.2832);s.fill()}
        const way=()=>{s.beginPath();CL.forEach((p,i)=>{const [u,v]=U(p);i?s.lineTo(u,v):s.moveTo(u,v)})};s.lineCap=s.lineJoin='round';
        /* swept down the middle */s.globalCompositeOperation='destination-out';s.filter='blur(6px)';s.lineWidth=SH;way();s.stroke();
        /* trodden snow left in patches */s.globalCompositeOperation='source-over';s.filter='blur(3px)';for(let k=1;k<CL.length;k++){const [a0,b0]=U(CL[k-1]),[a1,b1]=U(CL[k]),L=Math.hypot(a1-a0,b1-b0);
          for(let i=0;i<L/12;i++){const t=q(),o=(q()-.5)*1.25*SH,r=3+q()*12;s.fillStyle=`rgba(${q()<.5?'214,222,232':'196,206,219'},${.3+q()*.4})`;s.beginPath();s.ellipse(a0+(a1-a0)*t-(b1-b0)/L*o,b0+(b1-b0)*t+(a1-a0)/L*o,r,r*.6,q()*3,0,6.2832);s.fill()}}
        /* the banks' shaded edges */s.globalCompositeOperation='source-atop';s.filter='blur(4px)';s.strokeStyle='rgba(112,130,155,.3)';s.lineWidth=SH+16;way();s.stroke();s.filter='none';x.drawImage(sn,0,0);
        const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;const top=new THREE.MeshStandardMaterial({map:tx,roughness:.92}),sd=new THREE.MeshStandardMaterial({color:'#b3a898',roughness:.9});
        RS.forEach(([sx,sz,X,y,Z])=>{const g=new THREE.BoxGeometry(sx,.015,sz);g.translate(X,y+.0045,Z);const p=g.attributes.position,uv=g.attributes.uv;for(let i=8;i<12;i++)uv.setXY(i,(p.getX(i)-X0)/SX,1-(p.getZ(i)-Z0)/SZ);
          const m=new THREE.Mesh(g,[sd,sd,top,sd,sd,sd]);m.receiveShadow=true;m.userData.nosnow=1;world.add(m)})}}"""

PATH = [
    ("addLS=(c,a,b)=>{if(lsAt(c,a,b))return;LSK.add(c.i+','+c.j+','+a+','+b);LSTAIR.push({c,a,b})};",
     "addLS=(c,a,b)=>{if(lsAt(c,a,b))return;LSK.add(c.i+','+c.j+','+a+','+b);LSTAIR.push({c,a,b})};" + PLAN),
    ("box(a?tr+.002:.035,h+.03,a?.035:tr+.002,px+ta*sd*(W/2+.0175),tn,pz+tb*sd*(W/2+.0175),'#b3aa9b'))}});",
     "box(a?tr+.002:.035,h+.03,a?.035:tr+.002,px+ta*sd*(W/2+.0175),tn,pz+tb*sd*(W/2+.0175),'#b3aa9b'))}});" + DRAW),
    # no grass tufts on the zoo's footpath
    ("!LSTAIR.some(({c:u,a,b})=>u===c||u.i+a===c.i&&u.j+b===c.j)){/* no grass tufts at the top or the foot of a flight of steps */",
     "!ZPATH.some(z=>z.c===c)&&!LSTAIR.some(({c:u,a,b})=>u===c||u.i+a===c.i&&u.j+b===c.j)){/* no grass tufts on the zoo's footpath, nor at the top or the foot of a flight of steps */"),
]

# ---------------------------------------------------------------- 20: the round flower bed (soil disc and plants; kerb, benches, lamps unchanged)
BED_OLD = ("add(new THREE.CylinderGeometry(.16,.16,.012,36),winter?'#eef1f4':'#7a5a3e',fx,.081,fz,{},false);\n"
           "          if(!winter){const fq=rng(T.seed^0x3c1),FC=['#f49ab8','#ffffff','#f4c542','#ee6f8e'];for(let q=0;q<13;q++){const a=q/10*6.283+fq(),r=q<3?.04:.11;add(SPH(.04,10,8).scale(1,.6,1),q%2?'#5aa64a':'#6cb455',fx+Math.cos(a)*r,.095,fz+Math.sin(a)*r,{flatShading:true})}\n"
           "            for(let q=0;q<34;q++){const a=fq()*6.283,r=Math.sqrt(fq())*.14;add(SPH(.013,8,6),FC[q%4],fx+Math.cos(a)*r,.115+fq()*.01,fz+Math.sin(a)*r,{flatShading:false})}}")
BED_HEAD_OLD = "/* ---- the middle: a round flower bed with a stone kerb, benches facing it, lamps on the corners ---- */"

# each variant: [header comment, code]; the code draws the bed's soil disc (top .087) and its plants, in the zoo's frame, centred on (fx,fz)
BED = {
 1: ("/* ---- the middle: a round bed of seasonal bedding in two rings round a centre piece (after the round beds of Japanese parks and zoos, replanted each season), a stone kerb, benches facing it, lamps on the corners ---- */",
     r"""add(new THREE.CylinderGeometry(.16,.16,.012,36),winter?'#eef1f4':'#7a5a3e',fx,.081,fz,{},false);
          {/* spring: pansies round tulips about a clipped box ball; summer: marigolds round red salvia about a coleus; autumn: small chrysanthemums about a kochia turned red;
              winter: ornamental kale round a dwarf conifer, swept clear of snow */const Y=.087,S=SEASON,P={'春':['#f4d03f','#f7f1e1','#e5484d','#f28ab2','#5aa64a'],'夏':['#f39c34','#f6c445','#d9362b','#e0453a','#8c3b4f'],'秋':['#f2c230','#f4efe2','#d8573a','#e07aa0','#c8414f'],'冬':['#eef0e6','#dde8d8','#c86a9c','#b85d8f','#3f7a4a']}[S],
              pl=(geo,c,px,py,pz,o)=>{const m=add(geo,c,fx+px,py,fz+pz,Object.assign({flatShading:true},o||{}));if(winter)m.userData.nosnow=1;return m},
              dome=(px,pz,c)=>{pl(SPH(.024,8,6).scale(1,.45,1),'#4f9a45',px,Y,pz);pl(SPH(.019,8,6).scale(1,.5,1),c,px,Y+.009,pz)},
              kale=(px,pz,c,c2)=>{pl(new THREE.IcosahedronGeometry(.025,0).scale(1,.45,1),c,px,Y+.004,pz);pl(new THREE.IcosahedronGeometry(.015,0).scale(1,.6,1),c2,px,Y+.012,pz)};
            for(let k=0;k<16;k++){const a=k/16*6.283,px=Math.cos(a)*.128,pz=Math.sin(a)*.128;if(S==='冬')kale(px,pz,'#7fa27a',P[k%2]);else dome(px,pz,P[k%2])}
            for(let k=0;k<10;k++){const a=(k+.5)/10*6.283,px=Math.cos(a)*.074,pz=Math.sin(a)*.074,c=P[2+k%2];
              if(S==='春'){pl(new THREE.ConeGeometry(.012,.04,4),'#5aa64a',px,Y+.016,pz);pl(new THREE.CylinderGeometry(.0025,.0025,.03,4),'#5aa64a',px,Y+.04,pz);pl(SPH(.011,8,6).scale(1,1.35,1),c,px,Y+.06,pz,{flatShading:false})}
              else if(S==='夏'){pl(SPH(.02,8,6).scale(1,.5,1),'#4f9a45',px,Y,pz);pl(new THREE.ConeGeometry(.009,.05,5),c,px,Y+.03,pz)}
              else if(S==='秋')dome(px,pz,c);else kale(px,pz,'#86a27f',c)}
            /* the centre piece */if(S==='冬')pl(new THREE.ConeGeometry(.034,.11,7),P[4],0,Y+.055,0);else pl(new THREE.IcosahedronGeometry(.04,1).scale(1,S==='秋'?1.15:.9,1),P[4],0,Y+(S==='秋'?.042:.032),0)}"""),
 2: ("/* ---- the middle: a round lawn with a clipped topiary elephant on it, facing the gate, begonias round its foot (after zoo entrance topiary), a stone kerb, benches facing it, lamps on the corners ---- */",
     r"""add(new THREE.CylinderGeometry(.16,.16,.012,36),winter?'#eef1f4':'#79b95a',fx,.081,fz,{},false);
          {/* the elephant in clipped box: leafy masses for body, head, ears and trunk, four thick legs, turned to face the gate */const Y=.087,TG=winter?'#4a7d45':'#4a8a3c',h=new THREE.Group();h.position.set(fx-.01,Y,fz+.012);h.rotation.y=-Math.PI/2;g.add(h);
            const lf=(geo,px,py,pz)=>{const m=new THREE.Mesh(geo,mat(TG,{flatShading:true,roughness:.95}));m.position.set(px,py,pz);m.castShadow=m.receiveShadow=true;h.add(m);return m};
            lf(new THREE.IcosahedronGeometry(.06,1).scale(1.35,.95,1),-.02,.105,0);[[.03,.032],[.03,-.032],[-.065,.032],[-.065,-.032]].forEach(([px,pz])=>lf(new THREE.CylinderGeometry(.021,.023,.07,8),px,.035,pz));
            lf(new THREE.IcosahedronGeometry(.045,1),.07,.14,0);[-1,1].forEach(e=>{const m=lf(new THREE.IcosahedronGeometry(.04,1).scale(.28,1,.85),.05,.142,e*.045);m.rotation.y=e*.35});
            [[.1,.115,.018],[.113,.092,.016],[.122,.07,.014],[.13,.05,.013],[.137,.033,.012]].forEach(([px,py,r])=>lf(new THREE.IcosahedronGeometry(r,1),px,py,0));lf(new THREE.IcosahedronGeometry(.011,1),-.095,.1,0)}
          if(!winter)for(let k=0;k<18;k++){const a=k/18*6.283,px=fx+Math.cos(a)*.138,pz=fz+Math.sin(a)*.138;add(SPH(.017,8,6).scale(1,.55,1),'#3f8a3e',px,.087,pz,{flatShading:true});add(SPH(.012,8,6).scale(1,.5,1),['#e8506a','#f29bb0','#f7f3ee'][k%3],px,.094,pz,{flatShading:true})}"""),
 3: ("/* ---- the middle: a round bed with a Canary Island date palm (Phoenix) in bark mulch, red, orange and yellow cannas round its foot (after the palm beds of Japanese zoos), a stone kerb, benches facing it, lamps on the corners ---- */",
     r"""add(new THREE.CylinderGeometry(.16,.16,.012,36),winter?'#eef1f4':'#6b4a32',fx,.081,fz,{},false);
          {/* the palm: a thick trunk of stacked leaf bases, a crown of long arching fronds, two clusters of orange dates */const Y=.087,TH=.32;for(let k=0;k<8;k++)add(new THREE.CylinderGeometry(.031-k*.0006,.034-k*.0006,TH/8+.004,9),k%2?'#8a6a48':'#7a5c3e',fx,Y+(k+.5)*TH/8,fz,{flatShading:true}).rotation.y=k%2*Math.PI/9;
            add(SPH(.034,9,7),'#6d7f3a',fx,Y+TH+.012,fz,{flatShading:true});
            /* each frond rises from the crown and arches over: an inner and an outer blade, the outer bent down from the inner's tip */
            for(let k=0;k<14;k++){const a=k/14*6.283+(k%2)*.2,p1=k%3===0?.55:.3-(k%2)*.2,fr=new THREE.Group();fr.position.set(fx,Y+TH+.02,fz);fr.rotation.y=a;g.add(fr);
              [[0,0,p1,.1],[.1*Math.cos(p1),.1*Math.sin(p1),p1-.75,.12]].forEach(([u,v,p,l])=>{const m=new THREE.Mesh(new THREE.OctahedronGeometry(1,0).scale(l/2,.006,.026).translate(l/2,0,0),mat(winter?'#4f7f45':'#4f8f3a',{flatShading:true}));m.position.set(u,v,0);m.rotation.z=p;m.castShadow=m.receiveShadow=true;fr.add(m)})}
            [-1,1].forEach(e=>add(SPH(.016,7,5).scale(1,1.4,1),'#e08a2a',fx+e*.03,Y+TH-.012,fz+.01,{flatShading:true}));
            /* the cannas: broad paddle leaves in green and bronze, flower heads on tall stalks (cut down in winter) */
            if(!winter)for(let k=0;k<7;k++){const a=(k+.3)/7*6.283,px=fx+Math.cos(a)*.105,pz=fz+Math.sin(a)*.105,lc=k%3===1?'#6e3f33':'#3f7f3a',fc=['#e8452c','#f39a2b','#f4cf3a'][k%3];
              for(let j=0;j<4;j++){const m=add(SPH(.036,8,6).scale(.42,1,.14),lc,px+Math.cos(a+j*1.6)*.014,Y+.034,pz+Math.sin(a+j*1.6)*.014,{flatShading:true});m.rotation.set(0,a+j*1.6,.3)}
              add(new THREE.CylinderGeometry(.0028,.0028,.12,4),'#3f7f3a',px,Y+.06,pz,{flatShading:true});[[0,0],[.008,.006],[-.006,.008]].forEach(([u,v],j)=>add(SPH(.009,6,5),fc,px+u,Y+.123+j*.009,pz+v,{flatShading:true}))}}"""),
 4: ("/* ---- the middle: a round bed of ornamental grasses and perennials round a boulder (after naturalistic zoo planting: fountain grass, miscanthus, red-hot pokers, coneflowers; the grass left standing in winter), a stone kerb, benches facing it, lamps on the corners ---- */",
     r"""add(new THREE.CylinderGeometry(.16,.16,.012,36),winter?'#eef1f4':'#7d5f43',fx,.081,fz,{},false);
          {const Y=.087,S=SEASON,gc={'春':'#86c25a','夏':'#6fae4c','秋':'#b39256','冬':'#cdb98a'}[S],pc={'春':null,'夏':'#e8dcb4','秋':'#efe2bf','冬':'#e9dfc4'}[S],q=rng(T.seed^0x3c1);
            add(new THREE.DodecahedronGeometry(.05,0).scale(1.3,.7,1),rockC,fx-.03,Y+.012,fz+.035,{flatShading:true,roughness:.95});
            /* a clump of blades fanning out from one foot, a plume at each tip (none in spring) */
            const clump=(px,pz,n,L,c,p)=>{for(let k=0;k<n;k++){const a=(k+q()*.4)/n*6.283,t=.25+q()*.45,l=L*(.75+q()*.35),gm=add(new THREE.ConeGeometry(.0055,l,3).rotateY(k*1.3).translate(0,l/2,0),c,fx+px,Y-.002,fz+pz,{flatShading:true});gm.rotation.set(Math.sin(a)*t,0,-Math.cos(a)*t);
                if(p){const tip=new THREE.Vector3(0,l,0).applyEuler(gm.rotation);add(SPH(.0075,6,4).scale(1,2,1),p,fx+px+tip.x,Y-.002+tip.y,fz+pz+tip.z,{flatShading:true})}}};
            [[.07,-.06],[-.09,-.07],[.1,.06],[-.1,.08]].forEach(([px,pz])=>clump(px,pz,9,S==='春'?.05:.085,gc,pc));
            [[.02,-.11],[.04,.11]].forEach(([px,pz])=>clump(px,pz,11,S==='春'?.07:.15,gc,S==='春'?null:'#f1ead8'));
            /* summer: red-hot pokers and coneflowers; autumn: the coneflowers' dark seed heads */
            if(S==='夏')[[.12,-.01],[-.12,.0],[-.03,-.12]].forEach(([px,pz])=>{add(new THREE.CylinderGeometry(.0028,.0028,.115,4),'#5c8f3e',fx+px,Y+.0575,fz+pz,{flatShading:true});add(new THREE.ConeGeometry(.011,.03,6),'#f06a2a',fx+px,Y+.136,fz+pz,{flatShading:true});add(new THREE.CylinderGeometry(.011,.009,.022,6),'#f7c843',fx+px,Y+.116,fz+pz,{flatShading:true})});
            if(S==='夏'||S==='秋')[[.06,.02],[-.05,-.02],[.0,.07],[.08,-.1]].forEach(([px,pz])=>{add(new THREE.CylinderGeometry(.0025,.0025,.0955,4),'#5c8f3e',fx+px,Y+.04775,fz+pz,{flatShading:true});
              if(S==='夏')add(new THREE.CylinderGeometry(.016,.016,.005,10),'#e58bb3',fx+px,Y+.09,fz+pz,{flatShading:true});add(new THREE.ConeGeometry(.007,.012,6),'#6a3a22',fx+px,Y+.096,fz+pz,{flatShading:true})})}"""),
}


def page_edits():
    """test page only: every fix and every bed variant in one file, chosen at build time by window.__ZOV (0 = the app as it is; 1..4 = the fixes with bed variant N)."""
    ZF = "(window.__ZOV|0)"
    arch_new = GATE[0][1]
    R = [
        (GATE[0][0], "{if(!" + ZF + ")add(new THREE.TorusGeometry(.32,.025,8,32,Math.PI),'#3f8f45',0,.46,E);else{" + arch_new[1:] + "}"),
        (GATE[1][0], GATE[1][1].replace(",BY=.865;", ",BY=" + ZF + "?.865:.79;")),
        (GATE[2][0], "h.position.set(e*(" + ZF + "?.253:.26),.03,E);h.rotation.y=e*(" + ZF + "?1.48:1.25);"),
        (BALLOON[0][0], BALLOON[0][0].replace("\n        {/* a child's balloon */", "\n        if(!" + ZF + "){/* a child's balloon */")),
        (DEN[0][0], DEN[0][0].replace("\n        {/* the lions' den:", "\n        if(!" + ZF + "){/* the lions' den:")),
        (PATH[0][0], PATH[0][1].replace("const ZPATH=[];{const seen=new Set();", "const ZPATH=[];if(" + ZF + "){const seen=new Set();")),
        PATH[1], PATH[2],
    ]
    return R


def edits(variant=0, param=False):
    R = GATE + BALLOON + DEN + PATH
    if param:
        R = page_edits()
        body = "const ZOV=window.__ZOV|0;\n          if(!ZOV){" + BED_OLD + "}\n" + "".join(
            "          else if(ZOV===%d){%s}\n" % (v, BED[v][1]) for v in sorted(BED))
        R = R + [(BED_OLD, body.rstrip('\n'))]
    elif variant:
        R = R + [(BED_HEAD_OLD, BED[variant][0]), (BED_OLD, BED[variant][1])]
    return R


def main(argv):
    a = argv[1:]
    check = '--check' in a
    variant = int(a[a.index('--variant') + 1]) if '--variant' in a else 0
    if variant not in (0, *BED):
        print('unknown variant', variant); return 2
    param = '--param' in a
    pos = [x for i, x in enumerate(a) if not x.startswith('--') and not (i and a[i - 1] == '--variant')]
    src = pos[0] if pos else '/home/user/name-town/index.html'
    dst = pos[1] if len(pos) > 1 else src
    s = open(src, encoding='utf-8').read()
    R = edits(variant, param)
    for o, n in R:
        c = s.count(o)
        if c != 1:
            print('anchor count', c, repr(o[:80])); return 1
        s = s.replace(o, n)
    print('OK', len(R), 'replacements', '(variant %d)' % variant if not param else '(param)')
    if not check:
        open(dst, 'w', encoding='utf-8').write(s)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
