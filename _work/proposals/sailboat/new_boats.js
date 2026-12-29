    /* sea boats (animated): small family cruising sloops, after the 20–25 ft boats seen off any Japanese marina (Yamaha 21/25, the Seabird). A lofted hull with a raked, pointed bow, a sheer that lifts to the bow
       and a raked flat transom with a hung rudder and a tiller; a sheer stripe, a dark boot stripe at the waterline and antifouling below it; a deck, a trunk cabin with windows and a companionway,
       a cockpit with coamings; a mast with spreaders, stays and shrouds, a boom. Under way the mainsail and the jib are set: thin cambered sheets with their belly to leeward, trimmed for the wind
       (sheeted in close-hauled, eased right out running) and swung across as the boat tacks or gybes; at anchor they are furled (the main along the boom, the jib rolled round its stay) and the bow lies into the wind.
       @@POLICY@@ On a fireworks night every boat lies at anchor to watch.
       They ride the swell gently: the hull heaves with the water under it, but leans with only a little of its slope and rolls and pitches slowly by a degree or two; a boat under way heels a few degrees to leeward */
    yield;{const HULLC=['#1f3f6e','#b8332b','#f1ede4','#2d6b55'],SS=THREE.MathUtils.smoothstep,WL=.012,fr=v=>v-Math.floor(v);
      /* the hull's lines: u runs from the transom (0) to the stem (1); the sheer rises toward the bow, the bottom sweeps up to the forefoot, the stem and the transom rake */
      const top=u=>.068+.03*u*u,bot=u=>.004-.048*SS(u,0,.3)*(1-.83*SS(u,.62,1)),hw=u=>u<.45?.066+.024*Math.sin(u/.45*Math.PI/2):.09*Math.pow(Math.max(0,1-((u-.45)/.55)**2),.6),
        rows=u=>{const t=top(u),b=bot(u);return [t,t-.008,.028,.008,(.008+b)/2,b]},px=(u,y)=>{const t=top(u),s=(t-y)/(t-bot(u));return -.25+.01*s+u*(.5-.055*s)},
        pt=(u,y,e)=>{const t=top(u),s=(t-y)/(t-bot(u));return [px(u,y),y,e*hw(u)*Math.sqrt(Math.max(0,1-Math.pow(Math.min(1,s),2.4)))]},deckY=x=>top((x+.25)/.5);
      const hullGeo=hc=>{const S=16,band=[hc==='#f1ede4'?'#1f3f6e':'#f1ede4',hc,'#1b222b','#6b2b26','#6b2b26'].map(c=>new THREE.Color(c)),pos=[],col=[],dk=[],
          q=(A,B,C,D,c,o,cl)=>{o.push(...A,...B,...C,...A,...C,...D);if(cl)for(let k=0;k<6;k++)cl.push(c.r,c.g,c.b)};
        for(let k=0;k<S;k++){const u0=k/S,u1=(k+1)/S,r0=rows(u0),r1=rows(u1);
          for(let r=0;r<5;r++)[-1,1].forEach(e=>{const A=pt(u0,r0[r],e),B=pt(u1,r1[r],e),C=pt(u1,r1[r+1],e),D=pt(u0,r0[r+1],e);e<0?q(A,B,C,D,band[r],pos,col):q(A,D,C,B,band[r],pos,col)});
          q(pt(u0,r0[0],1),pt(u1,r1[0],1),pt(u1,r1[0],-1),pt(u0,r0[0],-1),null,dk)}
        {const r0=rows(0);for(let r=0;r<5;r++)q(pt(0,r0[r],-1),pt(0,r0[r+1],-1),pt(0,r0[r+1],1),pt(0,r0[r],1),band[r],pos,col)}/* the transom, its stripes carried round */
        const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));
        const h=BGU.mergeVertices(g,1e-5);h.computeVertexNormals();const d=new THREE.BufferGeometry();d.setAttribute('position',new THREE.Float32BufferAttribute(dk,3));d.computeVertexNormals();return [h,d]};
      /* a sail: a grid from the luff (u 0) to the leech (u 1), foot (v 0) to head (v 1), bellied along +z by about a tenth of its chord, deepest two fifths aft */
      const sailGeo=(lf,lh,cl,hd,roach)=>{const nu=6,nv=8,P=[],I=[];for(let j=0;j<=nv;j++){const v=j/nv,a=new THREE.Vector3().lerpVectors(lf,lh,v),b=new THREE.Vector3().lerpVectors(cl,hd,v);b.x-=roach*Math.sin(Math.PI*v);const ch=a.distanceTo(b);
          for(let i=0;i<=nu;i++){const u=i/nu,p=a.clone().lerp(b,u);p.z=.1*ch*4*u*(1-u)*(1-.3*u)*Math.min(1,.35+v*2.5);P.push(p.x,p.y,p.z)}}
        for(let j=0;j<nv;j++)for(let i=0;i<nu;i++){const a=j*(nu+1)+i,b=a+nu+1;I.push(a,a+1,b+1,a,b+1,b)}
        const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();return g};
      const MX=.035,YB=.158,HEAD=.68,TK=new THREE.Vector3(.238,top(1)+.004,0),FS=new THREE.Vector3(MX+.004,.6,0),JH=TK.clone().lerp(FS,.88),STAY=FS.clone().sub(TK).normalize();
      const merge=(P,par,o={})=>{Object.entries(P).forEach(([c,a])=>{const m=new THREE.Mesh(BGU.mergeGeometries(a.map(clean)),mat(c,o));m.castShadow=true;par.add(m)})},
        line=(par,...p)=>{const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p.flat(),3));par.add(new THREE.LineSegments(g,new THREE.LineBasicMaterial({color:'#7a7f88'})))};
      /* one boat: the hull and its fittings in g (merged by colour), the boom with the main in bm, the jib in jb (turning about the forestay); sails set or furled */
      const mkBoat=(hc,sc,set)=>{const g=new THREE.Group(),P={},add=(c,geo)=>(P[c]||(P[c]=[])).push(geo),bx=(c,w,h,d,x,y,z,rz=0)=>add(c,TR(new THREE.BoxGeometry(w,h,d),x,y,z,0,0,rz));
        const [hg,dg]=hullGeo(hc);g.add(new THREE.Mesh(hg,new THREE.MeshStandardMaterial({vertexColors:true,roughness:.45,metalness:0})),new THREE.Mesh(dg,mat('#d8c7a4')));
        /* the trunk cabin: sloped front, a little narrower at the roof; windows along each side and a companionway in its after end */
        const cx0=-.08,cx1=.1,ra=deckY(cx0)+.042,rf=deckY(.065)+.038,cab=new THREE.BoxGeometry(1,1,1),cp=cab.attributes.position;
        for(let i=0;i<cp.count;i++){const fw=cp.getX(i)>0,up=cp.getY(i)>0,e=Math.sign(cp.getZ(i));cp.setXYZ(i,up?(fw?.065:cx0):(fw?cx1:cx0),up?(fw?rf:ra):deckY(fw?cx1:cx0)-.004,e*(up?(fw?.032:.048):(fw?.036:.052)))}
        cab.computeVertexNormals();add('#f4f1ea',cab);
        const quad=(c,A,B,C,D,off)=>{const n=new THREE.Vector3().subVectors(B,A).cross(new THREE.Vector3().subVectors(D,A)).normalize().multiplyScalar(off),V=[A,B,C,A,C,D].flatMap(p=>p.clone().add(n).toArray()),g2=new THREE.BufferGeometry();
          g2.setAttribute('position',new THREE.Float32BufferAttribute(V,3));g2.computeVertexNormals();add(c,g2)},bil=(a,b,c,d,u,v)=>a.clone().lerp(b,u).lerp(c.clone().lerp(d,u),v);
        [-1,1].forEach(e=>{const a=new THREE.Vector3(cx0,deckY(cx0)-.004,e*.052),b=new THREE.Vector3(cx1,deckY(cx1)-.004,e*.036),c=new THREE.Vector3(cx0,ra,e*.048),d=new THREE.Vector3(.065,rf,e*.032);
          [[.12,.42],[.5,.78]].forEach(([u0,u1])=>{const W=[bil(a,b,c,d,u0,.5),bil(a,b,c,d,u1,.5),bil(a,b,c,d,u1,.82),bil(a,b,c,d,u0,.82)];e>0?quad('#26313d',W[0],W[1],W[2],W[3],.002):quad('#26313d',W[0],W[3],W[2],W[1],.002)})});
        quad('#5b4635',new THREE.Vector3(cx0,deckY(cx0)+.004,.016),new THREE.Vector3(cx0,ra-.006,.016),new THREE.Vector3(cx0,ra-.006,-.016),new THREE.Vector3(cx0,deckY(cx0)+.004,-.016),.003);
        bx('#e3ded4',.05,.006,.04,-.045,ra+.003,0);
        /* the cockpit: a teak sole between low coamings, the tiller over it from the rudder hung on the transom */
        const ky=deckY(-.15);bx('#a87a4c',.13,.004,.084,-.148,ky+.001,0,.024);[-1,1].forEach(e=>bx('#f4f1ea',.14,.014,.005,-.148,ky+.006,e*.046,.024));bx('#f4f1ea',.005,.014,.097,-.218,ky+.006,0);
        bx('#f4f1ea',.034,.125,.006,-.272,.0325,0);bx('#8a6a48',.12,.005,.011,-.21,top(0)+.024,0,-.06);
        /* the mast on the cabin roof, spreaders, a masthead; stays and shrouds */
        const my=ra+(rf-ra)*(MX-cx0)/(.065-cx0);add('#d9d4cc',TR(new THREE.CylinderGeometry(.0045,.0062,HEAD-my,6),MX,(HEAD+my)/2,0));bx('#d9d4cc',.006,.004,.09,MX,.43,0);bx('#b8b3ab',.016,.008,.008,MX-.002,HEAD+.004,0);
        line(g,TK.toArray(),FS.toArray(),[MX,HEAD,0],[-.245,top(0)+.004,0],...[-1,1].flatMap(e=>[[MX,.43,e*.045],[MX,.58,0],[MX,.43,e*.045],[MX+.005,deckY(MX)+.002,e*(hw((MX+.25)/.5)-.004)]]));
        /* navigation lights, subdued: under way red and green sidelights at the bow and a white sternlight; at anchor one white all-round light at the masthead */
        if(lit)(set?[['#ff5a4e',.2,-1],['#5cff8a',.2,1],['#fff4dc',-.245,0]]:[['#fff4dc',MX,0]]).forEach(([c,x,e])=>{const s=new THREE.Mesh(SPH(.007,6,4),mat(c,{emissive:c,emissiveIntensity:night?.9:.6}));
          s.position.set(x,set?(e?deckY(x)+.006:top(0)+.006):HEAD+.015,e*(hw((x+.25)/.5)-.01));g.add(s)});
        merge(P,g);
        const bm=new THREE.Group();bm.position.set(MX,YB,0);g.add(bm);const BP={};(BP['#d9d4cc']=[]).push(TR(new THREE.CylinderGeometry(.0045,.0045,.235,5).rotateZ(Math.PI/2),-.1175,0,0));
        const jb=new THREE.Group();jb.position.copy(TK);g.add(jb);let mb=null,jbb=null;
        if(set){/* the main: luff on the mast, foot on the boom, a little roach in the leech; the jib: luff on the forestay, its clew just abaft the mast */
          mb=new THREE.Group();bm.add(mb);mb.add(new THREE.Mesh(sailGeo(new THREE.Vector3(-.007,.006,0),new THREE.Vector3(-.007,HEAD-.035-YB,0),new THREE.Vector3(-.225,.008,0),new THREE.Vector3(-.016,HEAD-.035-YB,0),.018),mat(sc,{side:THREE.DoubleSide,flatShading:false})));
          jbb=new THREE.Group();jb.add(jbb);const o=TK;jbb.add(new THREE.Mesh(sailGeo(new THREE.Vector3(),JH.clone().sub(o),new THREE.Vector3(MX-.03,.132,0).sub(o),JH.clone().sub(o),0),mat(sc==='#ffffff'?'#f6f3ec':sc,{side:THREE.DoubleSide,flatShading:false})))}
        else{(BP[sc]=[]).push(TR(new THREE.CylinderGeometry(.015,.019,.22,8).rotateZ(Math.PI/2),-.122,.019,0));
          const d=JH.clone().sub(TK),m=new THREE.Mesh(new THREE.CylinderGeometry(.004,.011,d.length(),7),mat(sc==='#ffffff'?'#f2efe8':'#ffffff',{flatShading:false}));m.position.copy(d).multiplyScalar(.5);m.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize());jb.add(m)}
        merge(BP,bm,{flatShading:false});g.traverse(m=>{if(m.isMesh)m.castShadow=true});g.rotation.order='YXZ';g.userData.nosnow=g.userData.rvStill=1;world.add(g);return {g,bm,mb,jb,jbb}};
      /* the gentle motion every boat shares: heave with the swell under it, a little of the water's slope, a slow roll and pitch of a degree or so (less on a 凪 sea) */
      const ride=(B,x,z,yaw,heel,tt,ph)=>{const ca=Math.cos(yaw),sa=Math.sin(yaw),fx=ca*.22,fz=-sa*.22,sx=sa*.08,sz=ca*.08,K=.4+.6*SWAM,g=B.g;
        g.position.set(x,WY-.012+swell(x,z,tt),z);g.rotation.y=yaw;
        g.rotation.z=Math.max(-.012,Math.min(.012,(swell(x+fx,z+fz,tt)-swell(x-fx,z-fz,tt))/.44*.2))+.01*K*Math.sin(tt*.79+ph*1.7);
        g.rotation.x=heel-Math.max(-.012,Math.min(.012,(swell(x+sx,z+sz,tt)-swell(x-sx,z-sz,tt))/.16*.06))+.02*K*Math.sin(tt*.97+ph)};
      /* berths: boats at anchor keep off the shore, in the outer rows of the open sea (the farthest from land and the one inside it), spread apart, on the side of the cell away from the coast */
      const landD=q=>{let d=9;L.all.forEach(o=>{if(!isW(o)||o.t==='bridge'){const e=Math.max(Math.abs(o.i-q.i),Math.abs(o.j-q.j));if(e<d)d=e}});return d},taken=new Set(),seaC=L.all.filter(q=>q.t==='sea');L.sails=[];/* berths, kept for the fireworks' boats to keep clear of */
      const LDC=new Map();seaC.forEach(q=>LDC.set(q,landD(q)));const ldMax=Math.max(1,...LDC.values()),ldMin=Math.max(2,ldMax-1);
      const berth=c=>{const tg=Math.max(ldMin,ldMax-Math.floor(fr(c.o.ph*13.7)*2));let best=null,bs=-1e9;seaC.forEach(q=>{const m=Math.max(Math.abs(q.i-c.i),Math.abs(q.j-c.j));if(taken.has(q))return;const ld=LDC.get(q);if(ld<ldMin)return;let sp=9;taken.forEach(t=>{sp=Math.min(sp,Math.hypot(t.i-q.i,t.j-q.j))});const sc=-Math.abs(ld-tg)*8-m+Math.min(sp,4)*4;if(sc>bs){bs=sc;best=q}});if(!best)best=c;taken.add(best);
        let ax=0,az=0;L.all.forEach(o=>{if(isW(o)&&o.t!=='bridge')return;const dx=best.i-o.i,dz=best.j-o.j,d2=dx*dx+dz*dz;if(d2<=9){ax+=dx/d2;az+=dz/d2}});const al=Math.hypot(ax,az)||1;
        const lim=N/2-.32,cl=v=>Math.max(-lim,Math.min(lim,v));/* the hull and keel stay inside the sea's side wall */return [cl(WX(best.i)+.5+ax/al*.15+(fr(c.o.ph*37.1)-.5)*.5),cl(WX(best.j)+.5+az/al*.15+(fr(c.o.ph*53.3)-.5)*.5)]};
      /* a boats town always shows a few sails: at least 2 and at most 6, whatever the 10% draws gave (extra boats come from fixed sea cells, so the town's other random draws are untouched) */
      if(T.fx.has('boats')){const bt=seaC.filter(q=>q.o?.k==='boat');bt.slice(6).forEach(q=>{q.o=null});for(let k=0;bt.length<2&&k<seaC.length;k++){const q=seaC[Math.floor(seaC.length*(k*.618034%1))];if(q.o)continue;q.o={k:'boat',ph:(q.i*7.31+q.j*3.17)%6,sail:(q.i+q.j)%2?'#ff5a3c':'#ffffff'};bt.push(q)}}
      const boats=L.all.filter(c=>c.o?.k==='boat'),nSail=T.fx.has('fireworks')?0:@@NSAIL@@,crew=boats.slice(0,nSail),moor=boats.slice(nSail);
      /* open water for a boat under way, sampled 8 to the unit: what is left after keeping 1.3 off the shore (and off any river mouth or bridge), .4 inside the sea's side wall, clear of the whale's run and of the boats at anchor (.75) */
      const anch=moor.map(c=>[c,berth(c)]),held=anch.map(a=>a[1]),RES=8,NR=N*RES,FD=new Float32Array(NR*NR),land=L.all.filter(c=>c.t!=='sea'),wr=L.whr,FX=u=>-N/2+(u+.5)/RES;
      for(let v=0;v<NR;v++){if(v%8===7)yield;for(let u=0;u<NR;u++){const x=FX(u),z=FX(v);let d=N/2-Math.max(Math.abs(x),Math.abs(z))-.4;
        for(const c of land){const cx=WX(c.i)+.5,cz=WX(c.j)+.5;d=Math.min(d,Math.hypot(Math.max(Math.abs(x-cx)-.5,0),Math.max(Math.abs(z-cz)-.5,0))-1.3)}
        if(wr){const ca=Math.cos(wr.h),sa=Math.sin(wr.h),a=(x-wr.x)*ca-(z-wr.z)*sa,b=(x-wr.x)*sa+(z-wr.z)*ca;d=Math.min(d,Math.hypot(Math.max(wr.a0-a,0,a-wr.a1),Math.max(Math.abs(b)-wr.hw,0))-.35)}
        for(const [,p] of anch)d=Math.min(d,Math.hypot(x-p[0],z-p[1])-.75);FD[v*NR+u]=d}}
      const fAt=(x,z)=>{const u=Math.floor((x+N/2)*RES),v=Math.floor((z+N/2)*RES);return u<0||v<0||u>=NR||v>=NR?-1:FD[v*NR+u]};
      /* a lane: the longest open stretch of water (up to 2·LH) with room on both sides, sailed as a loop: out along one side and back along the other, turning at the ends.
         A leg that would head within 45° of the wind is beaten up in tacks, close-hauled on each, across the width of the lane */
      const W0=T.wind[0],W1=T.wind[1],LH=@@LHALF@@,lane=()=>{let best=null;
        for(let v=2;v<NR;v+=2)for(let u=2;u<NR;u+=2){const cx=FX(u),cz=FX(v);if(fAt(cx,cz)<.42)continue;
          for(let k=0;k<12;k++){const h=k/12*Math.PI,dx=Math.cos(h),dz=Math.sin(h);
            for(const w of [.42,.34,.26]){const ok=s=>[-w,-w/2,0,w/2,w].every(l=>fAt(cx+dx*s-dz*l,cz+dz*s+dx*l)>=0);if(!ok(0))continue;let a=0,b=0;while(a<LH&&ok(-a-.1))a+=.1;while(b<LH&&ok(b+.1))b+=.1;
              const sc=Math.min(a+b,7)+w*3;if(a+b>=1.6&&(!best||sc>best.sc))best={sc,x:cx-dx*a,z:cz-dz*a,dx,dz,Lc:a+b,w};break}}}
        if(!best)return null;let {x:ox,z:oz,dx,dz,Lc,w}=best;if(Math.abs(Math.atan2(-W0*-dz-W1*dx,-W0*dx-W1*dz))>Math.PI*.75){ox+=dx*Lc;oz+=dz*Lc;dx=-dx;dz=-dz}/* the leg into the wind, if any, is the outward one */
        /* in the lane's own frame (s along, l across): with the wind free of both legs, out along one side and back along the other; with the outward leg within 45° of the wind, it is beaten up in an even number of tacks
           between l -.1w and w (sailed 45° off the wind, or a little freer so the last tack ends at the lane's end), then a reach across and the run back along -w; every turn is clockwise and at most a right angle, but for the tacks */
        const nx=-dz,nz=dx,toW=([s,l])=>[ox+dx*s+nx*l,oz+dz*s+nz*l],phi=Math.atan2(-W0*nx-W1*nz,-W0*dx-W1*dz),lo=-.1*w,D=w-lo;let poly=[[0,w],[Lc,w],[Lc,-w],[0,-w]];
        if(Math.abs(phi)<Math.PI/4){const P=a=>D*(1/Math.tan(phi+a)+1/Math.tan(a-phi)),m=Math.ceil(Lc/P(Math.PI/4));let a0=Math.PI/4,a1=Math.PI/2-Math.abs(phi)-1e-3;for(let n=0;n<40;n++){const a=(a0+a1)/2;if(m*P(a)>Lc)a0=a;else a1=a}
          /* a wind nearly 45° off the lane leaves one long tack that gains little sideways: its width is cut so it still ends at the lane's end */const Dz=Math.min(D,D*Lc/(m*P(a0))),l0=w-Dz;
          let s=0;poly=[[0,l0]];for(let k=0;k<m;k++){s+=Dz/Math.tan(phi+a0);poly.push([s,w]);s+=Dz/Math.tan(a0-phi);poly.push([s,l0])}poly.push([Lc,-w],[0,-w])}
        poly=poly.map(toW).filter((p,i,a)=>{const q=a[(i+a.length-1)%a.length];return Math.hypot(p[0]-q[0],p[1]-q[1])>1e-4});
        /* each corner rounded (a quadratic curve between points set back along both sides), then the loop resampled every .02 */
        const n=poly.length,raw=[];for(let i=0;i<n;i++){const p=poly[(i-1+n)%n],c=poly[i],q=poly[(i+1)%n],l1=Math.hypot(c[0]-p[0],c[1]-p[1]),l2=Math.hypot(q[0]-c[0],q[1]-c[1]);
          const cs=((c[0]-p[0])*(q[0]-c[0])+(c[1]-p[1])*(q[1]-c[1]))/(l1*l2),th=Math.acos(Math.max(-1,Math.min(1,cs))),r=Math.min(.4,.48*Math.min(l1,l2)/Math.max(.05,Math.tan(th/2))),t=Math.min(.48*Math.min(l1,l2),r*Math.tan(th/2));
          const a=[c[0]-(c[0]-p[0])/l1*t,c[1]-(c[1]-p[1])/l1*t],b=[c[0]+(q[0]-c[0])/l2*t,c[1]+(q[1]-c[1])/l2*t];for(let k=0;k<=12;k++){const f=k/12,g1=(1-f)*(1-f),g2=2*f*(1-f),g3=f*f;raw.push([a[0]*g1+c[0]*g2+b[0]*g3,a[1]*g1+c[1]*g2+b[1]*g3])}}
        /* resampled every .02 along the way, then eased three times (each point to the mean of its neighbours within .12), so even a short last tack turns in a smooth curve; easing keeps the way inside its lane */
        const even=R=>{const cum=[0];for(let i=1;i<=R.length;i++){const p=R[i-1],q=R[i%R.length];cum.push(cum[i-1]+Math.hypot(q[0]-p[0],q[1]-p[1]))}const Lt=cum[R.length],M=Math.round(Lt/.02),O=[];
          for(let k=0,i=0;k<M;k++){const s=k/M*Lt;while(cum[i+1]<s)i++;const f=(s-cum[i])/Math.max(1e-9,cum[i+1]-cum[i]),p=R[i],q=R[(i+1)%R.length];O.push([p[0]+(q[0]-p[0])*f,p[1]+(q[1]-p[1])*f])}return O};
        let E=even(raw);for(let n=0;n<3;n++)E=even(E.map((_,k)=>{let x=0,z=0;for(let i=-6;i<=6;i++){const q=E[(k+i+E.length)%E.length];x+=q[0];z+=q[1]}return [x/13,z/13]}));
        const M=E.length,X=E.map(p=>p[0]),Z=E.map(p=>p[1]);let Lt=0;for(let k=0;k<M;k++)Lt+=Math.hypot(X[(k+1)%M]-X[k],Z[(k+1)%M]-Z[k]);
        /* the lane is taken: later lanes keep .75 off it */
        for(let v=0;v<NR;v++)for(let u=0;u<NR;u++){const x=FX(u),z=FX(v);let d=FD[v*NR+u];for(let k=0;k<M;k+=3)d=Math.min(d,Math.hypot(x-X[k],z-Z[k])-.75);FD[v*NR+u]=d}for(let k=0;k<M;k+=3)held.push([X[k],Z[k]]);
        return {X,Z,M,ds:Lt/M}};
      /* trim along the loop: from the angle off the wind β, the boom (and the jib) eased out to leeward from 8° close-hauled to 83° running, the heel to leeward (up to about 3°) and the speed; smoothed over ±.16 of the way, so the boom swings across through a tack or a gybe instead of jumping */
      const trim=(R,v0)=>{const {X,Z,M,ds}=R,H=[],bo=[],he=[],sp=[];for(let k=0;k<M;k++){const p=(k+M-1)%M,q=(k+1)%M,hx=X[q]-X[p],hz=Z[q]-Z[p],hl=Math.hypot(hx,hz),cx=hx/hl,cz=hz/hl,be=Math.acos(Math.max(-1,Math.min(1,-(W0*cx+W1*cz)))),s=Math.sign(W1*cx-W0*cz)||1;
          H.push(Math.atan2(-cz,cx));bo.push(s*Math.max(.14,Math.min(1.45,.55*(be-.52))));he.push(s*.05*Math.sin(be));sp.push(v0*(.75+.25*Math.sin(be)))}
        const sm=A=>A.map((_,k)=>{let t=0;for(let i=-8;i<=8;i++)t+=A[(k+i+M)%M];return t/17}),BO=sm(bo),HE=sm(he),TC=[0];for(let k=0;k<M;k++)TC.push(TC[k]+ds/sp[k]);return {H,BO,HE,TC}};
      boats.forEach((c,k)=>{const hc=HULLC[Math.floor(c.o.ph*7)%4],sc=c.o.sail,ph=c.o.ph,R=k<nSail?lane():null;
        if(R){const B=mkBoat(hc,sc,true),{H,BO,HE,TC}=trim(R,@@SPEED@@),Tl=TC[R.M],t0=fr(ph*.37)*Tl,{X,Z,M}=R;
          /* a faint wake: two thin white arms opening behind the stern (as a Kelvin wake does) and fading, riding the swell */
          const WK=24,WN=5,wp=new Float32Array((WK+1)*WN*3),wc=new Float32Array((WK+1)*WN*4),wi=[];for(let a=0;a<WK;a++)for(let b=0;b<WN-1;b++){const i=a*WN+b;wi.push(i,i+WN,i+1,i+1,i+WN,i+WN+1)}
          for(let a=0;a<=WK;a++)[0,1,.3,1,0].forEach((e,b)=>{const i=(a*WN+b)*4;wc[i]=wc[i+1]=wc[i+2]=1;wc[i+3]=e*.3*Math.pow(1-a/WK,1.5)});
          const wg=new THREE.BufferGeometry();wg.setAttribute('position',new THREE.BufferAttribute(wp,3));wg.setAttribute('color',new THREE.BufferAttribute(wc,4));wg.setAttribute('normal',new THREE.BufferAttribute(new Float32Array(wp.length).map((_,i)=>i%3===1?1:0),3));wg.setIndex(wi);
          const wm=new THREE.Mesh(wg,new THREE.MeshStandardMaterial({vertexColors:true,transparent:true,depthWrite:false,roughness:1,metalness:0,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-4}));wm.renderOrder=1;wm.frustumCulled=false;wm.userData.nosnow=wm.userData.rvStill=1;world.add(wm);
          const at=(A,f)=>{const i=Math.floor(f),g=f-i;return A[i%M]*(1-g)+A[(i+1)%M]*g};
          anim.push(t=>{const tt=t*.001,tm=fr((tt+t0)/Tl)*Tl;let lo=0,hi=M;while(hi-lo>1){const m=(lo+hi)>>1;if(TC[m]<=tm)lo=m;else hi=m}const f=lo+(tm-TC[lo])/(TC[lo+1]-TC[lo]);
            const x=at(X,f),z=at(Z,f),h0=H[lo%M],h1=H[(lo+1)%M],yaw=h0+Math.atan2(Math.sin(h1-h0),Math.cos(h1-h0))*(f-lo),bo=at(BO,f),bl=Math.max(-1,Math.min(1,bo/.12));
            ride(B,x,z,yaw,at(HE,f),tt,ph);B.bm.rotation.y=bo;B.mb.scale.z=bl;B.jb.quaternion.setFromAxisAngle(STAY,bo*.8);B.jbb.scale.z=bl;
            for(let a=0;a<=WK;a++){const ff=(f-(.25+a*.035)/R.ds+M*4)%M,cx=at(X,ff),cz=at(Z,ff),i0=Math.floor(ff),hx=X[(i0+1)%M]-X[i0%M],hz=Z[(i0+1)%M]-Z[i0%M],hl=Math.hypot(hx,hz)||1,w=.035+a*.035*.36;
              for(let b=0;b<WN;b++){const l=[-1,-.72,0,.72,1][b]*w,px2=cx-hz/hl*l,pz2=cz+hx/hl*l,i=(a*WN+b)*3;wp[i]=px2;wp[i+1]=WY+swell(px2,pz2,tt)+.006;wp[i+2]=pz2}}
            wg.attributes.position.needsUpdate=true})}
        else{/* at anchor: on its berth (a boat that found no lane keeps its own berth if that is .45 inside the sea's wall and .8 from every other boat and lane, or else takes the most open water left that is, within .25 of the clearances above; if there is none it stays in harbour), bow into the wind, swinging a little to its anchor */
          let p=anch.find(a=>a[0]===c)?.[1];if(!p){const ok=(x,z)=>Math.max(Math.abs(x),Math.abs(z))<N/2-.45&&held.every(q=>Math.hypot(x-q[0],z-q[1])>.8),b0=berth(c);if(ok(...b0))p=b0;else{let bd=-.25;for(let v=0;v<NR;v++)for(let u=0;u<NR;u++)if(FD[v*NR+u]>bd&&ok(FX(u),FX(v))){bd=FD[v*NR+u];p=[FX(u),FX(v)]}}if(!p)return;held.push(p);for(let v=0;v<NR;v++)for(let u=0;u<NR;u++)FD[v*NR+u]=Math.min(FD[v*NR+u],Math.hypot(FX(u)-p[0],FX(v)-p[1])-.75)}
          L.sails.push(p);const B=mkBoat(hc,sc,false),yaw=Math.atan2(W1,-W0);anim.push(t=>{const tt=t*.001;ride(B,p[0],p[1],yaw+.08*Math.sin(tt*.16+ph),0,tt,ph)})}})}
