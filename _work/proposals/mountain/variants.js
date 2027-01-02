    /* [mountain] ---- proposal only: how the mountains of a 山あい town are drawn (window.__MV; 0 = the app, unchanged) ----
       The layout is not touched: every cell keeps its level (e), so streets, houses, landmarks, flights of steps and tunnels are where they were.
       Only the open mountain ground (MSET: grass cells at level 3 and up with nothing but trees on them, no tunnel bore, no flight, no notch) is drawn anew.
       Variants 1-3 draw it as one height field (a lattice of RS points per cell, shared along cell edges, so neighbouring cells meet without a step);
       variant 4 keeps the app's terraces and gives them bevelled lips, stone risers, tea rows, rice terraces and cedar plantation.
       Every other mountain cell (PIN: a tunnel's hill, a paddy, a grove) keeps the app's block in the variant's colours, and the field around it is
       drawn up to at least its top, so it reads as a cutting into the slope. Trees, shrubs and rocks are emitted as plain triangles, grouped by colour
       (one merged mesh per colour, like the rest of the town), each standing on the lowest point of the ground under its foot. */
    const MV=T.ter==='山あい'?(window.__MV|0):0,MSET=new Set(),SEA=T.season;let mtnFlush=null;
    /* options inside a design: MO = forest drawing of 1 (a-d) or height of 3 (a-c); MW = winter look of 3 (1 or 2) */
    const MO=String(window.__MO||'a'),MW=(window.__MW|0)===2?2:1;
    const MTN=T.ter==='山あい'?L.all.filter(c=>c.e>=3&&!isW(c)&&c.t!=='road'):[];
    {const LSC=new Set();LSTAIR.forEach(({c,a,b})=>{LSC.add(c);const n=C[c.i+a]?.[c.j+b];if(n)LSC.add(n)});
      MTN.forEach(c=>{if(c.t==='grass'&&!c.wet&&!c.pond&&!c.fld&&!c.bsn&&!c.grv&&!c.rail&&!c.fallc&&!TUN.has(c)&&!STAIRS.has(c)&&!LSC.has(c)&&!notchOf(c)&&(!c.o||c.o.k==='t'))MSET.add(c)})}
    const PIN=MTN.filter(c=>!MSET.has(c));
    /* the camera presets: the same for every variant (from the app's own levels) */
    {const cs=MTN;if(cs.length){let sx=0,sz=0,top=0;cs.forEach(c=>{sx+=WX(c.i)+.5;sz+=WX(c.j)+.5;top=Math.max(top,topY(c))});const cx=sx/cs.length,cz=sz/cs.length,R=Math.sqrt(cs.length)/1.4;
      const dl=Math.hypot(cx,cz)||1,dx=-cx/dl,dz=-cz/dl;let best=null,bs=1e9;L.all.forEach(c=>{if(c.t!=='road')return;const x=WX(c.i)+.5,z=WX(c.j)+.5,d=Math.hypot(x-cx,z-cz)||1,al=((x-cx)*dx+(z-cz)*dz)/d;const s=Math.abs(d-(R+3.2))-al*2;if(s<bs){bs=s;best=c}});
      window.__mtInfo={cx,cz,cy:top*.45,top,dx,dz,R,lx:best?WX(best.i)+.5:cx+dx*(R+3),ly:best?topY(best):.3,lz:best?WX(best.j)+.5:cz+dz*(R+3)}}else window.__mtInfo=null}
    window.__mtObjs=[];window.__mtScan=[];window.__mtN=N;
    /* for the checks: what stands where (houses, landmarks, roads, tunnel hills, flights) */window.__layKey=()=>({b:L.all.filter(c=>c.o&&(c.o.k==='b'||c.o.k==='lm')).map(c=>[c.i,c.j,c.e,c.o.k,c.door?c.door.d:null]),r:L.all.filter(c=>c.t==='road').map(c=>[c.i,c.j,c.e]),tun:[...TUN.keys()].map(c=>[c.i,c.j,c.e]),st:LSTAIR.map(({c,a,b})=>[c.i,c.j,a,b]),ST:[...STAIRS.keys()].filter(c=>typeof c==='object').map(c=>[c.i,c.j])});
window.__mtCells=[...MSET].map(c=>[c.i,c.j]);
    const MCOL=new Map(),mq=(c)=>{let a=MCOL.get(c);if(!a){a=[];MCOL.set(c,a)}return a};
    const V3=THREE.Vector3,_a=new V3(),_b=new V3(),_n=new V3();
    /* one triangle into its colour's list, turned so its face looks along want (a rough direction) */
    /* with VCM on (or a colour per corner), the triangle goes to the cell's one vertex-coloured mesh instead: many shades, one draw call */
    const LC=new Map(),lin=h=>{let v=LC.get(h);if(!v){const c=new THREE.Color(h);v=[c.r,c.g,c.b];LC.set(h,v)}return v};let VCM=false;const VP=[],VC=[];
    const tri=(col,p,q,r,want)=>{_a.set(q[0]-p[0],q[1]-p[1],q[2]-p[2]);_b.set(r[0]-p[0],r[1]-p[1],r[2]-p[2]);_n.crossVectors(_a,_b);if(_n.lengthSq()<1e-12)return;
      const arr=Array.isArray(col);let cs=arr?col:null;if(want&&_n.x*want[0]+_n.y*want[1]+_n.z*want[2]<0){const t=q;q=r;r=t;if(arr)cs=[col[0],col[2],col[1]]}
      if(VCM||arr){const k=cs||[col,col,col];VP.push(...p,...q,...r);VC.push(...lin(k[0]),...lin(k[1]),...lin(k[2]))}else mq(col).push(...p,...q,...r)};
    const quad=(col,p,q,r,s,want)=>{tri(col,p,q,r,want);tri(col,p,r,s,want)};
    const h01=(a,b)=>{const v=Math.sin(a*127.1+b*311.7)*43758.5453;return v-Math.floor(v)};
    const vn=(x,z)=>{const i=Math.floor(x),j=Math.floor(z);let fx=x-i,fz=z-j;fx=fx*fx*(3-2*fx);fz=fz*fz*(3-2*fz);const a=h01(i,j)+(h01(i+1,j)-h01(i,j))*fx,b=h01(i,j+1)+(h01(i+1,j+1)-h01(i,j+1))*fx;return a+(b-a)*fz};
    const mix=(c1,c2,t)=>{const A=new THREE.Color(c1),B=new THREE.Color(c2);return '#'+A.lerp(B,t).getHexString()};
    const cl=(v,a,b)=>Math.max(a,Math.min(b,v)),ss=(a,b,x)=>{const t=cl((x-a)/(b-a),0,1);return t*t*(3-2*t)};
    /* the app's own levels, smoothed over the mountain cells (cell coordinates: ci = x + N/2) */
    const Eo=(ci,cj,sg)=>{let s=0,w=0;for(let i=Math.floor(ci-3);i<=ci+3;i++)for(let j=Math.floor(cj-3);j<=cj+3;j++){const c=C[i]?.[j];if(!c||c.e<3||isW(c)||c.t==='road')continue;const d2=(i+.5-ci)**2+(j+.5-cj)**2,k=Math.exp(-d2/(2*sg*sg));s+=k*topY(c);w+=k}return w?s/w:.9};
    const dRect=(ci,cj,c)=>Math.hypot(Math.max(c.i-ci,0,ci-c.i-1),Math.max(c.j-cj,0,cj-c.j-1));
    const SEAS={春:0,夏:1,秋:2,冬:3}[SEA];
    /* ---- the variants' shapes (y at a point in cell coordinates) ---- */
    const DG=N*.9;/* the foot line of the app's mountain: ci + cj = DG */
    /* 富士山型 heights: 3a the first height, 3b about 1.5x, 3c about 2x. The island's corner fixes the foot's radius, so a taller cone is a steeper one:
       the profile is made a little less hollow as it grows (exponent 1.8 -> 1.45), else the top would turn into a spike */
    const FJ=(()=>{const k={a:[3.55,1.8,.55,.24],b:[5.3,1.6,.62,.3],c:[7.1,1.45,.68,.36]}[MO]||[3.55,1.8,.55,.24],c0=1.35;return {c0,Rf:(DG-2*c0)/Math.SQRT2+.4,Hp:k[0],ex:k[1],cr:k[2],cd:k[3]}})();
    const shape=(ci,cj)=>{
      if(MV===1){/* 里山: the app's own hills, rounded and lowered a little, with soft swells */const e=Eo(ci,cj,1.15),up=cl((e-.9)/1.5,0,1);return .9+(e-.9)*.86+(vn(ci*.55+3,cj*.55+7)-.5)*.5*up}
      if(MV===2){/* 北アルプス: a ridge along the two back edges, peaks and cols, falling steeply to the valley */
        const foot=.9+(Eo(ci,cj,1)-.9)*.55,P=[[.55,DG*.78],[.55,.55],[DG*.78,.55]];let best=1e9,tt=0,acc=0;
        for(let k=0;k<2;k++){const [ax,az]=P[k],[bx,bz]=P[k+1],L2=(bx-ax)**2+(bz-az)**2,t=cl(((ci-ax)*(bx-ax)+(cj-az)*(bz-az))/L2,0,1),d=Math.hypot(ci-ax-t*(bx-ax),cj-az-t*(bz-az));if(d<best){best=d;tt=(k+t)/2}}
        const pk=Math.max(0,1-Math.abs(tt-.24)/.17)**.8*.5+Math.max(0,1-Math.abs(tt-.62)/.14)**.8*.36+Math.max(0,1-Math.abs(tt-.86)/.1)**.8*.2,taper=ss(1,.78,tt)*ss(0,.12,tt)*.6+.4;
        const Hr=(2.55+1.3*pk)*taper,W=DG*.62,f=cl(1-best/W,0,1),r=.9+(Hr-.9)*f**1.35;
        const jag=(vn(ci*1.9,cj*1.9)-.5)*.32*ss(1.9,2.8,r);return Math.max(foot,r+jag)}
      if(MV===3){/* 富士山型: one concave cone with a crater, gullies down its flanks */
        const c0=FJ.c0,r=Math.hypot(ci-c0,cj-c0),Rf=FJ.Rf,Hp=FJ.Hp,th=Math.atan2(cj-c0,ci-c0);
        let y=.95+(Hp-.95)*Math.max(0,1-r/Rf)**FJ.ex;if(r<FJ.cr)y-=FJ.cd*(1-(r/FJ.cr)**2);y+=.045*Math.sin(th*13)*ss(.6,1.4,r)*ss(Rf,Rf*.45,r);
        return Math.max(.9+(Eo(ci,cj,1)-.9)*.3,y)}
      return Eo(ci,cj,.8)};
    /* how far a point is from the town's ground (every land cell that is not mountain): the slopes come down to the foot there */
    /* 1c: the forest as one bumpy mantle over the ground, lifted .2 and lumpy, coming down to the ground where the open mountain ends (so the sides still meet) */
    const NONM=L.all.filter(c=>!MSET.has(c)),dNM=(ci,cj)=>{let m=9;NONM.forEach(c=>{const d=dRect(ci,cj,c);if(d<m)m=d});return m};
    const mantle=(ci,cj)=>{const t=ss(0,.45,dNM(ci,cj));if(t<=0)return 0;return t*(.17+.13*vn(ci*3.1+5,cj*3.1+9)+.06*vn(ci*6.3,cj*6.3))};
    const TOWNC=L.all.filter(c=>!isW(c)&&c.e<3),dT=(ci,cj)=>{let m=9;TOWNC.forEach(c=>{const d=dRect(ci,cj,c);if(d<m)m=d});return m};
    /* ---- the lattice (variants 1-3) ---- */
    const RS=MV===1?(MO==='c'?5:2):MV===3?4:3,NV=N*RS+1,G=new Float32Array(NV*NV).fill(NaN);let GMAX=0;
    const gH=(u,v)=>{const k=u*NV+v;if(!isNaN(G[k]))return G[k];const ci=u/RS,cj=v/RS;let y=shape(ci,cj);y=.9+(y-.9)*ss(MV===1?-.4:-.15,MV===1?1.5:2.1,dT(ci,cj));
      /* near a kept block (a tunnel's hill, a paddy) the ground goes back to the app's level, and never lower than that block where it touches it */
      let wp=0;PIN.forEach(p=>{wp=Math.max(wp,cl(1.5-dRect(ci,cj,p),0,1))});if(wp>0)y=y+(Math.max(Eo(ci,cj,.6),.9)-y)*ss(0,1,wp);
      const ti=[Math.ceil(ci-1e-6)-1,Math.floor(ci+1e-6)],tj=[Math.ceil(cj-1e-6)-1,Math.floor(cj+1e-6)];let lo=.9;
      ti.forEach(i=>tj.forEach(j=>{const c=C[i]?.[j];if(!c||MSET.has(c)||isW(c))return;if(c.e>=3)lo=Math.max(lo,topY(c));else lo=Math.max(lo,topY(c)+.3)}));
      y=Math.max(y,lo);if(MV===1&&MO==='c')y+=mantle(ci,cj);G[k]=y;GMAX=Math.max(GMAX,y);return y};
    if(MV&&MV<4)MSET.forEach(c=>{for(let a=0;a<=RS;a++)for(let b=0;b<=RS;b++)gH(c.i*RS+a,c.j*RS+b)});
    const diag=(u,v)=>(u+v)%2===0;
    /* the ground's height at a point, exactly on the drawn triangles */
    const surfY=(x,z)=>{const fu=(x+N/2)*RS,fv=(z+N/2)*RS,u=Math.min(NV-2,Math.max(0,Math.floor(fu))),v=Math.min(NV-2,Math.max(0,Math.floor(fv))),s=fu-u,t=fv-v;
      const h00=gH(u,v),h10=gH(u+1,v),h01=gH(u,v+1),h11=gH(u+1,v+1);
      if(diag(u,v)){return t>s?h00+(h11-h01)*s+(h01-h00)*t:h00+(h10-h00)*s+(h11-h10)*t}
      return s+t<1?h00+(h10-h00)*s+(h01-h00)*t:h11+(h01-h11)*(1-s)+(h10-h11)*(1-t)};
    /* ---- colours ---- */
    const SNOW='#f4f7fa',GRASS=GR[SEA];
    const PALS={
      crown:[['#a8d46a','#8fca5e','#c4de7e'],['#4f9a4a','#3f8a44','#5fa852'],['#d9683a','#e3a33b','#c9452f','#d8c04a'],['#a39282','#8f7e70']][SEAS],
      cedar:['#466e44','#2f5e3b','#355d3c','#2f553a'][SEAS],
      floor:['#7fb456','#4f8c42','#a08a4a',SNOW][SEAS]};
    /* ---- emitters: everything sits on the lowest ground under its foot ---- */
    const footY=(x,z,r)=>{let m=surfY(x,z);for(let k=0;k<6;k++){const a=k*Math.PI/3;m=Math.min(m,surfY(x+Math.cos(a)*r,z+Math.sin(a)*r))}return m};
    /* how uneven the ground under a foot is (top minus bottom): nothing that would be buried deep on its uphill side is placed */
    const relief=(x,z,r)=>{let m=1e9,M=-1e9;for(let k=0;k<=6;k++){const a=k*Math.PI/3,h=k?surfY(x+Math.cos(a)*r,z+Math.sin(a)*r):surfY(x,z);m=Math.min(m,h);M=Math.max(M,h)}return M-m};
    const rec=(x,z,y,r,k)=>window.__mtObjs.push([+x.toFixed(4),+z.toFixed(4),+y.toFixed(4),+r.toFixed(4),k]);
    const ring=(x,y,z,r,n,ph,jit,q)=>Array.from({length:n},(_,k)=>{const a=ph+k*2*Math.PI/n,rr=r*(1+(q?(q()-.5)*jit:0));return [x+Math.cos(a)*rr,y,z+Math.sin(a)*rr]});
    /* a closed solid's side faces are turned outward from its axis */
    const solid=(col,rings,apex,x,z,tip)=>{for(let r=0;r+1<rings.length;r++){const A=rings[r],B=rings[r+1],n=A.length;for(let k=0;k<n;k++){const k2=(k+1)%n,mx=(A[k][0]+A[k2][0])/2-x,mz=(A[k][2]+A[k2][2])/2-z;tri(col,A[k],A[k2],B[k2],[mx,0,mz]);tri(col,A[k],B[k2],B[k],[mx,0,mz])}}
      if(apex){const A=rings[rings.length-1],n=A.length;for(let k=0;k<n;k++){const k2=(k+1)%n,mx=(A[k][0]+A[k2][0])/2-x,mz=(A[k][2]+A[k2][2])/2-z;tri(tip?[col,col,tip]:col,A[k],A[k2],apex,[mx,.4,mz])}}};
    /* 杉 / fir: a narrow faceted cone (two tiers for the bigger ones) */
    const conifer=(x,z,h,r,col,q,y0,tip)=>{if(y0==null&&relief(x,z,r)>.15)return null;const y=y0!=null?y0:footY(x,z,r)-.012;rec(x,z,y,r,'con');const ph=q()*6.28;
      if(h>.42){solid(col,[ring(x,y,z,r,6,ph),ring(x,y+h*.42,z,r*.42,6,ph+.5)],null,x,z);solid(col,[ring(x,y+h*.36,z,r*.78,6,ph+.5)],[x,y+h,z],x,z,tip)}
      else solid(col,[ring(x,y,z,r,6,ph)],[x,y+h,z],x,z,tip);return y};
    /* a small spire for the dense plantations: one six-sided cone, its tip a colour of its own (snow in winter) */
    const spire=(x,z,h,r,col,q,tip)=>{if(relief(x,z,r)>.15)return null;const y=footY(x,z,r)-.012;rec(x,z,y,r,'con');solid(col,[ring(x,y,z,r,5,q()*6.28)],[x,y+h,z],x,z,tip);return y};
    /* a small round crown for the fine canopy: four-sided, two rings and a top (12 triangles) */
    const crownS=(x,z,h,r,col,q,tip)=>{if(relief(x,z,r*.7)>.15)return null;const y=footY(x,z,r*.7)-.012;rec(x,z,y,r*.7,'crn');const ph=q()*6.28;solid(col,[ring(x,y,z,r*.7,4,ph,.2,q),ring(x,y+h*.5,z,r,4,ph+.78,.2,q)],[x+(q()-.5)*r*.3,y+h,z+(q()-.5)*r*.3],x,z,tip);return y};
    /* a broadleaf crown: a faceted, slightly lumpy dome sitting on the slope (no trunk shows in a forest canopy) */
    const crown=(x,z,h,r,col,q,tip)=>{if(relief(x,z,r*.7)>.15)return null;const y=footY(x,z,r*.7)-.012;rec(x,z,y,r*.7,'crn');const ph=q()*6.28;solid(col,[ring(x,y,z,r*.7,5,ph,.2,q),ring(x,y+h*.45,z,r,5,ph+.63,.25,q)],[x+(q()-.5)*r*.3,y+h,z+(q()-.5)*r*.3],x,z,tip);return y};
    /* ハイマツ: low, wide, dark mats */
    const mat_=(x,z,r,col,q)=>{if(relief(x,z,r*.9)>.18)return null;const y=footY(x,z,r*.9)-.01;rec(x,z,y,r*.9,'mat');const ph=q()*6.28;solid(col,[ring(x,y,z,r*.9,5,ph,.2,q),ring(x,y+r*.22,z,r*.75,5,ph+.6,.2,q)],[x,y+r*.34,z],x,z)};
    /* a rock: an irregular low pyramid, its foot a little into the ground */
    const rock=(x,z,r,col,q)=>{if(relief(x,z,r)>.22)return null;const y=footY(x,z,r)-.03;rec(x,z,y,r,'rock');const ph=q()*6.28;solid(col,[ring(x,y,z,r,5,ph,.35,q),ring(x,y+r*.55,z,r*.62,5,ph+.5,.3,q)],[x+(q()-.5)*r*.4,y+r*(.8+q()*.4),z+(q()-.5)*r*.4],x,z)};
    /* ---- ground colour of a triangle: by height y, steepness ny (normal's y), place ---- */
    const groundCol=(y,ny,x,z)=>{
      const top=GMAX||3,hi=y/top,nz=vn(x*1.3+11,z*1.3+5);
      if(MV===1){if(SEAS===3)return ny>.55?SNOW:'#8f7f6c';if(MO==='b'||MO==='d')return ny<.5?'#6f5a46':['#6f9e4c','#3f7a3a','#8a7a44'][SEAS];if(SEAS===0&&y>top-.22&&ny>.75&&top>2.2)return SNOW;return ny<.5?'#8a7258':PALS.floor}
      if(MV===2){const [tl,rk]=alpsZ(x,z),mt=vn(x*3.1,z*3.1)<.5;
        if(SEAS===3){if(y>1.1&&ny>.6)return SNOW;return y>rk-.3?'#8c8680':ny<.6?'#8c8680':SNOW}
        if(SEAS===0&&ny>.55&&(y>top-.55+(nz-.5)*.3||y>rk&&ny>.82))return SNOW;/* 残雪: the tops and the gentler hollows above the rocks */
        if(y>rk)return ny<.68?'#5c5550':ny<.82?'#a39a8e':(mt?'#7a7068':'#857b72');/* crag, scree, rock */
        if(y>tl)return ny<.6?'#7a7068':(mt?['#98bb62','#6f9a4e','#c49a48',SNOW]:['#8db25a','#668f48','#b88c40',SNOW])[SEAS];/* the alpine meadow (草紅葉 in autumn) */
        return ny<.5?'#7a6a58':(mt?['#7fb45a','#4f8a45','#9c8a4a',SNOW]:['#76aa52','#4a8240','#94824a',SNOW])[SEAS]}
      if(MV===3){const sl=1.55+(nz-.5)*.25,tl=2.05+.22*Math.sin(Math.atan2(z-(1.35-N/2),x-(1.35-N/2))*13);
        if(SEAS===3){if(y>sl&&ny>.5)return SNOW;if(y>tl)return '#6e5450';return ny>.6?SNOW:'#7c6b5c'}
        if(SEAS===0&&y>2.75+.12*Math.sin(Math.atan2(z-(1.35-N/2),x-(1.35-N/2))*13))return SNOW;
        if(y>tl)return y>2.9?'#5e4744':(Math.floor(Math.atan2(z-(1.35-N/2),x-(1.35-N/2))*13/Math.PI)%2?'#6e534c':'#7a5d54');/* bare scoria, faint stripes */
        if(y>1.5)return ['#9cc46a','#6f9a50','#b39a50',SNOW][SEAS];return ['#8cc35e','#4f8f45','#a8904a',SNOW][SEAS]}
      return GRASS};
    const sideCol=y=>MV===1?'#8a6a4a':MV===2?'#7d746a':MV===3?(y>2?'#6e5450':'#7c6b5c'):'#b3a894';
    /* pinned blocks of the app (tunnel hills, paddies, groves) in the variant's colours */
    const mtnFlat=c=>MV===4?(SEAS===3?SNOW:GRASS):groundCol(topY(c),1,WX(c.i)+.5,WX(c.j)+.5),mtnSide=c=>sideCol(topY(c));
    const flushCell=()=>{MCOL.forEach((a,col)=>{if(!a.length)return;const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(a,3));g.computeVertexNormals();
      if(window.__SCAN)window.__mtScan.push({k:col,p:a.slice()});put(g,col)});MCOL.clear();
      if(VP.length){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(VP,3));g.setAttribute('color',new THREE.Float32BufferAttribute(VC,3));g.computeVertexNormals();
        if(window.__SCAN)window.__mtScan.push({k:'vc',p:VP.slice()});put(g,'#ffffff',{vertexColors:true});VP.length=0;VC.length=0}};
    /* ---- variant 4: the app's terraces, bevelled; the cell's own grid is [0, b, 1-b, 1] ---- */
    const BV=.08,BD=.07,F4=[0,BV,1-BV,1];
    const lowSide=(c,a,b)=>{const n=C[c.i+a]?.[c.j+b];return !n||isW(n)||topY(n)<topY(c)-.05};
    const h4=(c,p,q)=>{const ty=topY(c),sx=p===0?lowSide(c,-1,0):p===3?lowSide(c,1,0):false,sz=q===0?lowSide(c,0,-1):q===3?lowSide(c,0,1):false;return sx||sz?ty-BD:ty};
    /* the height of cell c's ground at its k-th point along side (a,b), the points in order of the other coordinate */
    const edgeH=(c,a,b,k)=>{if(MV===4){const p=a?(a>0?3:0):k,q=b?(b>0?3:0):k;return h4(c,p,q)}const u=c.i*RS+(a?(a>0?RS:0):k),v=c.j*RS+(b?(b>0?RS:0):k);return gH(u,v)};
    const edgeP=(c,a,b,k)=>{const x0=WX(c.i),z0=WX(c.j),f=MV===4?F4[k]:k/RS;return a?[x0+(a>0?1:0),z0+f]:[x0+f,z0+(b>0?1:0)]};
    function mtnCell(c,x0,z0){const q=rng(c.i*977+c.j*131+MV*7919),K=MV===4?3:RS;
      /* the top */
      if(MV<4){for(let a=0;a<RS;a++)for(let b=0;b<RS;b++){const u=c.i*RS+a,v=c.j*RS+b,P=(du,dv)=>[(u+du)/RS-N/2,gH(u+du,v+dv),(v+dv)/RS-N/2];
          const p00=P(0,0),p10=P(1,0),p01=P(0,1),p11=P(1,1),T2=diag(u,v)?[[p00,p01,p11],[p00,p11,p10]]:[[p00,p01,p10],[p10,p01,p11]];
          T2.forEach(([A,B,Cc])=>{_a.set(B[0]-A[0],B[1]-A[1],B[2]-A[2]);_b.set(Cc[0]-A[0],Cc[1]-A[1],Cc[2]-A[2]);_n.crossVectors(_a,_b).normalize();if(_n.y<0)_n.negate();const nn=[_n.x,_n.y,_n.z];
            if(MV===3){/* one colour per facet (crisp, like the rest of the town), taken at the facet's middle */const fc=fujiCol((A[0]+B[0]+Cc[0])/3,(A[1]+B[1]+Cc[1])/3,(A[2]+B[2]+Cc[2])/3,nn);tri([fc,fc,fc],A,B,Cc,[0,1,0]);return}
            if(MV===1&&MO==='c'){const cx=(A[0]+B[0]+Cc[0])/3,cz=(A[2]+B[2]+Cc[2])/3;{const mc=mantleCol(cx,(A[1]+B[1]+Cc[1])/3,cz,nn);tri([mc,mc,mc],A,B,Cc,[0,1,0])};return}
            tri(groundCol((A[1]+B[1]+Cc[1])/3,_n.y,(A[0]+B[0]+Cc[0])/3,(A[2]+B[2]+Cc[2])/3),A,B,Cc,[0,1,0])})}}
      else{const xs=F4.map(f=>WX(c.i)+f),zs=F4.map(f=>WX(c.j)+f),top=cellTop4(c);for(let p=0;p<3;p++)for(let r=0;r<3;r++){const P=(a,b)=>[xs[a],h4(c,a,b),zs[b]],inner=p===1&&r===1;
          const col=inner?top:(SEAS===3?SNOW:mix(GRASS,'#5f8a4a',.15));quad(col,P(p,r),P(p,r+1),P(p+1,r+1),P(p+1,r),[0,1,0])}}
      /* the sides: down to the lower neighbour's edge, or to the island's body (-.3) where the neighbour is drawn by the app */
      [[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{const n=C[c.i+a]?.[c.j+b],mine=MSET.has(n);for(let k=0;k<K;k++){const t0=edgeH(c,a,b,k),t1=edgeH(c,a,b,k+1),o0=mine?Math.min(t0,edgeH(n,-a,-b,k)):-.3,o1=mine?Math.min(t1,edgeH(n,-a,-b,k+1)):-.3;
          if(t0-o0<1e-4&&t1-o1<1e-4)continue;const [x0_,z0_]=edgeP(c,a,b,k),[x1_,z1_]=edgeP(c,a,b,k+1),col=MV===4?(c.e<=4?'#b3a894':'#8f7f6c'):sideCol((t0+t1)/2);
          quad(col,[x0_,o0,z0_],[x1_,o1,z1_],[x1_,t1,z1_],[x0_,t0,z0_],[a,0,b])}});
      /* what grows on it */
      if(MV===1)(MO==='a'?satoyama:MO==='b'?satoB:MO==='c'?satoC:satoD)(c,q);else if(MV===2)alps(c,q);else if(MV===3)fuji(c,q);else terrace(c,q);
      flushCell()}
    /* ---- 1 里山: a closed canopy of oak and beech crowns, cedar plantation in patches, cherries in spring ---- */
    function satoyama(c,q){const plant=((c.i*3+c.j*5)%7)<2;/* 植林: some cells are cedar plantation */
      const n=plant?9:8;for(let k=0;k<n;k++){const u=(k%3+.5)/3+(q()-.5)*.2,v=(Math.floor(k/3)+.5)/3+(q()-.5)*.2,x=WX(c.i)+cl(u,.16,.84),z=WX(c.j)+cl(v,.16,.84);
        const y=surfY(x,z);if(plant){conifer(x,z,.5+q()*.14,.13,PALS.cedar,q);continue}
        const pal=PALS.crown;let col=pal[Math.floor(q()*pal.length)];if(SEAS===0&&q()<.16)col='#f1c6d3';/* 山桜 */if(SEAS===2&&q()<.12)col=PALS.cedar;/* evergreens among the colours */
        if(SEAS===3&&q()<.3){conifer(x,z,.46,.13,PALS.cedar,q);continue}
        crown(x,z,.28+q()*.12,.19+q()*.05,col,q)}}
    /* ---- 1: the canopy's colours, tree by tree. Autumn and spring come in patches (a slow noise over the hill), as on a real hillside ---- */
    const canC=(x,z,q)=>{const S=SEAS,pk=vn(x*.7+3,z*.7+8),jit=c=>mix(c,q()<.5?'#ffffff':'#1d3020',q()*.12);
      if(S===0){if(q()<.1)return '#f3cdd8';/* 山桜 */return jit(pk<.45?['#a8d46a','#bcdc7a','#93c95c'][Math.floor(q()*3)]:['#8cc85a','#7fb85a','#a2cf66'][Math.floor(q()*3)])}
      if(S===1)return jit(['#4f9a4a','#3f8a44','#5fa852','#468f45','#5a9e4e'][Math.floor(q()*5)]);
      if(S===2){if(q()<.12)return mix(PALS.cedar,'#000000',.1);return jit(pk<.38?['#c9452f','#d65a35','#b8402c'][Math.floor(q()*3)]:pk<.62?['#e3a33b','#d8c04a','#e08a3a'][Math.floor(q()*3)]:['#8a9a4a','#a39a45','#6f8f45'][Math.floor(q()*3)])}
      return jit(['#a39282','#8f7e70','#9b8a7b'][Math.floor(q()*3)])};
    const CED=['#3f6a44','#2f5e3b','#335a3c','#2c503a'][SEAS],ever=q=>mix(CED,'#16261b',q()*.25);
    /* 1b: a fine canopy: many small crowns, each its own shade (one vertex-coloured mesh) */
    function satoB(c,q){VCM=true;const plant=((c.i*3+c.j*5)%7)<2,W=SEAS===3;for(let k=0;k<16;k++){const x=WX(c.i)+cl(((k%4)+.5)/4+(q()-.5)*.16,.1,.9),z=WX(c.j)+cl((Math.floor(k/4)+.5)/4+(q()-.5)*.16,.1,.9);
        if(plant||(W&&q()<.25)){spire(x,z,.36+q()*.1,.09,ever(q),q,W?'#eef2f6':null);continue}crownS(x,z,.2+q()*.08,.14+q()*.03,canC(x,z,q),q,W?'#eef2f6':null)}VCM=false}
    /* 1c: the forest is the ground itself (a lumpy mantle, coloured facet by facet); single trees only at the forest's edge and along the top */
    const mantleCol=(x,y,z,n)=>{const q=rng(Math.floor((x+50)*97)*7919+Math.floor((z+50)*97)),S=SEAS;
      if(S===3){const ev=vn(x*.9+2,z*.9+6)<.3;if(n[1]>.78)return ev?'#dfe6ec':'#f2f5f8';return ev?ever(q):mix('#9b8a7b','#6f6055',q()*.4)}
      if(vn(x*.9+2,z*.9+6)<.25)return ever(q);let c=canC(x,z,q);if(n[1]<.72)c=mix(c,'#1d3020',.12);return c};
    function satoC(c,q){VCM=true;const W=SEAS===3,edge=[[1,0],[-1,0],[0,1],[0,-1]].filter(([a,b])=>!MSET.has(C[c.i+a]?.[c.j+b]));
      edge.forEach(([a,b])=>{for(let k=0;k<3;k++){const t=(k+.5)/3+(q()-.5)*.15,x=WX(c.i)+(a?(a>0?.86:.14):t),z=WX(c.j)+(b?(b>0?.86:.14):t);if(q()<.3)conifer(x,z,.44,.12,ever(q),q,null,W?'#eef2f6':null);else crown(x,z,.3,.18,canC(x,z,q),q,W?'#eef2f6':null)}});
      for(let k=0;k<3;k++){const x=WX(c.i)+.2+q()*.6,z=WX(c.j)+.2+q()*.6;if(surfY(x,z)>GMAX-.35)crown(x,z,.3,.17,canC(x,z,q),q,W?'#eef2f6':null)}VCM=false}
    /* 1d: 杉・檜 plantation in stripes down the lower slopes (dark spires in rows), broadleaf above, the season's colour in patches */
    function satoD(c,q){VCM=true;const W=SEAS===3,lowY=.9+(GMAX-.9)*.5;for(let a=0;a<4;a++)for(let b=0;b<4;b++){const x=WX(c.i)+.125+a*.25,z=WX(c.j)+.125+b*.25,ci=x+N/2,cj=z+N/2,y=surfY(x,z);
        const band=((Math.floor((ci-cj)*1.25+100+vn(ci*.5,cj*.5)*.6))%2)===0;
        if(y<lowY&&band){spire(x+(q()-.5)*.04,z+(q()-.5)*.04,.42+q()*.08,.095,ever(q),q,W?'#eef2f6':null);continue}
        if((a+b)%2&&q()<.6)continue;crown(x+(q()-.5)*.08,z+(q()-.5)*.08,.26+q()*.1,.17+q()*.04,canC(x,z,q),q,W?'#eef2f6':null)}VCM=false}
    /* ---- 2 北アルプス: fir and birch forest, then ハイマツ, then bare rock, crags and scree ---- */
    const alpsZ=(x,z)=>{const nz=vn(x*1.3+11,z*1.3+5),t=GMAX||3.6;return [t*.56+(nz-.5)*.3,t*.75+(nz-.5)*.3]};
    function alps(c,q){for(let k=0;k<10;k++){const x=WX(c.i)+.17+q()*.66,z=WX(c.j)+.17+q()*.66,y=surfY(x,z),[tl,rk]=alpsZ(x,z);
        /* steepness here */const sl=Math.hypot(surfY(x+.05,z)-surfY(x-.05,z),surfY(x,z+.05)-surfY(x,z-.05))/.1;
        if(y<tl-.1){if(q()<.75)conifer(x,z,.38+q()*.16,.12,['#3f6b47','#2d5a3b','#305a3e','#2b4f3a'][SEAS],q);else crown(x,z,.26,.15,['#b8d87a','#8fbf62','#e2b640','#b0a294'][SEAS],q)}
        else if(y<rk-.05){if(q()<.8)mat_(x,z,.2+q()*.07,['#3f6a44','#335e3c','#3a5e3e','#3a5a44'][SEAS],q);else if(SEAS===2)mat_(x,z,.12,'#c8402c',q);/* ナナカマド */}
        else if(q()<.3)rock(x,z,.1+q()*.1,'#77726d',q)}}
    /* ---- 3 富士山型: forest skirt, larch above it, bare scoria up to the crater ---- */
    function fuji(c,q){VCM=true;const W=SEAS===3,tipE=W?SNOW:null;for(let k=0;k<8;k++){const x=WX(c.i)+.16+q()*.68,z=WX(c.j)+.16+q()*.68,h=fjH(surfY(x,z));
        if(h<FZ.forest){/* the forest at the foot: dark evergreens (snow on their tops in winter), some broadleaf */
          if(q()<.6||W)conifer(x,z,.42+q()*.12,.13,mix(PALS.cedar,'#1f3a28',q()*.3),q,null,W?(MW===2?'#ffffff':'#e9eef3'):null);else crown(x,z,.28,.19,PALS.crown[Math.floor(q()*PALS.crown.length)],q)}
        else if(h<FZ.larch){/* カラマツ: bright in spring, golden in autumn, bare grey-brown in winter */if(q()<.6)conifer(x,z,.34,.1,['#9ccf6a','#5f9a4f','#e0b03c','#8a7a6c'][SEAS],q,null,W&&MW===2?'#f1f4f7':null)}
        else if(h<FZ.larch+.08&&q()<.25)rock(x,z,.08,'#5e4a46',q)}VCM=false}
    /* ---- 3: colour of the ground at a corner. h = height up the cone (0 foot, 1 summit), g = in a gully (the snow runs further down there) ---- */
    const FZ={forest:.22,larch:.38},fjH=y=>(y-.95)/(FJ.Hp-.95);
    const SUN=(()=>{try{const Li=LIGHT[T.time],el=Li.el*Math.PI/180,az=Li.az*Math.PI/180;return [Math.cos(el)*Math.cos(az),Math.sin(el),Math.cos(el)*Math.sin(az)]}catch(e){return [.5,.7,.5]}})();
    const fujiCol=(x,y,z,n)=>{const ci=x+N/2,cj=z+N/2,h=fjH(y),th=Math.atan2(cj-FJ.c0,ci-FJ.c0),g=Math.pow(.5+.5*Math.sin(th*13+vn(ci*.9,cj*.9)*2.2),3),nz=vn(ci*2.3+4,cj*2.3+1),S=SEAS;
      const lit=n[0]*SUN[0]+n[1]*SUN[1]+n[2]*SUN[2],snow=lit<.35?'#dbe4ef':'#f6f8fb';/* snow in the shade side takes a faint blue */
      const rockC=h>.93?'#5e4744':g>.55?'#5a4440':nz<.5?'#6e534c':'#7a5d54';
      if(S===3){const cap=MW===2?.3-.18*g-.08*(nz-.5):.5-.24*g-.1*(nz-.5);if(h>cap)return snow;
        /* below the snow: the dark evergreen forest of the foot, dusted (the snow lies in the clearings), then the bare grey-brown larch belt */
        const fz=vn(ci*3.7+1,cj*3.7+7);if(h<FZ.forest)return fz<(MW===2?.45:.3)?'#e6ebf0':fz<.6?'#3f5446':'#56695a';
        if(h<FZ.larch)return fz<(MW===2?.7:.4)?'#e6ebf0':'#8a7a6c';return rockC}
      if(S===0&&h>.72-.2*g-.06*(nz-.5))return snow;/* spring: a smaller cap, still streaked down the gullies */
      if(S===2&&h>.9+.05*(nz-.5))return '#e9edf1';/* late autumn: the first snow on the rim */
      if(h<FZ.forest)return ['#7fb456','#4f8f45','#a8904a'][S];if(h<FZ.larch)return ['#9cc46a','#6f9a50','#b39a50'][S];return rockC};
    /* 3, winter B: a thin plume of blown snow off the summit (one see-through ribbon, no shadow) */
    mtnFlush=()=>{if(!(MV===3&&SEAS===3&&MW===2))return;const c0=FJ.c0-N/2,y0=FJ.Hp-.05,d=[.72,-.69],P=[],q=rng(77);for(let k=0;k<5;k++){const t0=k/5,t1=(k+1)/5,w0=.06+t0*.34,w1=.06+t1*.34,L=2.4,yy=t=>y0+.18*Math.sin(t*2.2)-.1*t;
        const a=[c0+d[0]*L*t0,yy(t0),c0+d[1]*L*t0],b=[c0+d[0]*L*t1,yy(t1),c0+d[1]*L*t1];P.push(a[0]-d[1]*w0,a[1],a[2]+d[0]*w0,a[0]+d[1]*w0,a[1],a[2]-d[0]*w0,b[0]+d[1]*w1,b[1],b[2]-d[0]*w1, a[0]-d[1]*w0,a[1],a[2]+d[0]*w0,b[0]+d[1]*w1,b[1],b[2]-d[0]*w1,b[0]-d[1]*w1,b[1],b[2]+d[0]*w1)}
      const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));const al=new Float32Array(P.length/3).map((_,i)=>1-Math.floor(i/6)/5);
      const m=new THREE.Mesh(g,new THREE.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.38,depthWrite:false,side:THREE.DoubleSide}));m.userData.nosnow=1;m.castShadow=false;world.add(m)};
    /* ---- 4 棚田・茶畑と杉林: the terraces stay; the low ones are rice and tea, the high ones cedar plantation in stripes ---- */
    const cellTop4=c=>{const S=SEAS;if(c.e===3)return ['#9cc9ad','#79bd57','#e3bf55',SNOW][S];/* 棚田 */if(c.e===4)return S===3?SNOW:'#6b8f45';/* 茶畑 between the rows */
      if(S===0&&c.e>=MAXE)return SNOW;return S===3?SNOW:['#7aa95a','#4f8a45','#8f8048'][S]};
    const MAXE=Math.max(0,...[...MSET].map(c=>c.e));
    function terrace(c,q){const x0=WX(c.i),z0=WX(c.j),ty=topY(c),i0=BV+.03,i1=1-BV-.03,S=SEAS;
      if(c.e===3){/* rice: low ridges of rice plants (or stubble), the levee is the bevel */const rc=['#86c95a','#68ab48','#d4ac43','#ddd6c8'][S];for(let r=0;r<4;r++){const z=z0+i0+(r+.5)*(i1-i0)/4,w=.045,h=S===0?.02:.04;
          const A=[x0+i0,ty,z-w/2],B=[x0+i1,ty,z-w/2],Cc=[x0+i1,ty,z+w/2],D=[x0+i0,ty,z+w/2],A2=[A[0],ty+h,z],B2=[B[0],ty+h,z];quad(rc,A,B,B2,A2,[0,.5,-1]);quad(rc,D,Cc,B2,A2,[0,.5,1]);tri(rc,A,D,A2,[-1,0,0]);tri(rc,B,Cc,B2,[1,0,0])}
        rec(x0+.5,z0+.5,ty,.4,'paddy');return}
      if(c.e===4){/* 茶畑: rounded hedges in rows along the slope's contour */const tc=['#8cc455','#4e8a3a','#4a7a3a','#46703c'][S],al=(c.i+c.j)%2;for(let r=0;r<3;r++){const m=i0+(r+.5)*(i1-i0)/3,hw=.11,h=.14,L0=i0,L1=i1;
          const P=(l,o,y)=>al?[x0+o,ty+y,z0+l]:[x0+l,ty+y,z0+o],pr=[[-hw,0],[-hw*.9,h*.62],[-hw*.45,h],[hw*.45,h],[hw*.9,h*.62],[hw,0]];
          for(let k=0;k+1<pr.length;k++){const [o0,y0]=pr[k],[o1,y1]=pr[k+1],w=[al?(o0+o1)/2:0,.5,al?0:(o0+o1)/2];const wv=al?[(o0+o1),.6,0]:[0,.6,(o0+o1)];quad(tc,P(L0,m+o0,y0),P(L1,m+o0,y0),P(L1,m+o1,y1),P(L0,m+o1,y1),wv)}
          [L0,L1].forEach((l,e)=>{const wv=al?[0,0,e?1:-1]:[e?1:-1,0,0];for(let k=1;k+1<pr.length;k++)tri(tc,P(l,m+pr[0][0],0),P(l,m+pr[k][0],pr[k][1]),P(l,m+pr[k+1][0],pr[k+1][1]),wv)});
          rec(x0+.5,z0+.5,ty,.1,'tea')}return}
      /* 杉: plantation rows on most cells (stripes down the slope), natural broadleaf on the others */
      const nat=((c.i*5+c.j*3)%4)===0;for(let a=0;a<3;a++)for(let b=0;b<3;b++){if(nat&&(a+b)%2)continue;const x=x0+.2+a*.3+(nat?(q()-.5)*.08:0),z=z0+.2+b*.3+(nat?(q()-.5)*.08:0);
        if(nat){let col=PALS.crown[Math.floor(q()*PALS.crown.length)];if(S===0&&q()<.2)col='#f1c6d3';crownFlat(x,z,ty,.3,.19,col,q)}
        else conifer(x,z,.5+q()*.08,.11,PALS.cedar,q,ty-.012)}}
    const crownFlat=(x,z,ty,h,r,col,q)=>{const y=ty-.012;rec(x,z,y,r*.7,'crn');const ph=q()*6.28;solid(col,[ring(x,y,z,r*.7,5,ph,.2,q),ring(x,y+h*.45,z,r,5,ph+.63,.25,q)],[x,y+h,z],x,z)};
    window.__mtSurf=MV===4?((x,z)=>{const c=C[Math.floor(x+N/2)]?.[Math.floor(z+N/2)];return c?topY(c):0}):MV?surfY:null;window.__mtGMAX=GMAX;window.__mtSC=MV===3&&GMAX>4.5?1.12:.9;window.__mtTop=MV===3?Math.max(window.__mtInfo?window.__mtInfo.top:0,GMAX):(window.__mtInfo?window.__mtInfo.top:0);window.__mtSummit=MV===3?[FJ.c0-N/2,GMAX,FJ.c0-N/2]:null;
