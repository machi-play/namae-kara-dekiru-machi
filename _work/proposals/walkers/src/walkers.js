      /* [walkers] people out walking (ref. a Japanese residential street on a weekday): a few figures, as many as the streets give room for (4 to 8),
         walk the pavements, turn at the corners and take the zebra crossings of a signalled junction (ref. 歩行者信号: green, flashing green, red): one waits at the kerb
         and sets out only on the steady green and only if it can be over before red at its crossing pace, and hurries to finish if the light changes; a car waits for anyone
         just in front of it and never drives on to a crossing someone is on.
         The walks form a graph: each pavement run along a street cell (both sides), the corners of a junction (its footway where no street meets it)
         and the crossings. Each walk is a straight line sampled every 1.5 cm, checked against the town as built: the feet stand on the highest surface under
         them that is at most a step (5.6 cm) above the last (a dropped kerb, a flight's steps and a kerb are followed; a drop, water or the island's edge ends
         the walk), and nothing between a step and a head (5.6 to 17 cm over the feet) lies within 3.5 cm. A pavement walk bends round a post on the pavement
         (out toward the buildings, or in toward the kerb but never down it); where nothing passes (a tunnel's mouth) the walk ends there, a dead end. Along each walk
         the room either side is measured too: people meeting step aside to their left (keep left, as in Japan) and pass, shoulder to shoulder where it is just wide enough, overtake a slower one
         on its right; where a stretch between them is too narrow for two, one sees the other coming (80 cm ahead) and the one that gives way waits at a wide spot short of it, stood aside,
         while the other walks by (one already in it backs off to a wider spot, back along the pavements it came by, up to 3 m). They turn round
         only at a dead end (a tunnel's mouth, a bridge -- no pavement on it --, the island's edge), or rarely where it is narrow for longer than that or after waiting long.
         They pop up after the town has come down, like the cars (lift); with reduced motion, or on the opening's demo town, they stand still */
      /* [walkershadow] a walker's shadow is drawn on the ground, not cast into the sun's shadow map: a figure is about one texel of that map across (a leg 1 cm, a texel 1.2 cm),
         so the map's shadow of a figure on the move shimmers and pops at its edges. Drawn as the sun's own shade multiplied onto the ground (veil, as the cars' shadows; so on a lawn as on a road), it moves smoothly at any pace,
         darkens only where the sun reaches (so never again inside a building's shadow) and is cut at the island's edge. It lies on a mesh on a 1.25 cm grid square to the
         streets, each point 1 cm over (3 mm over the cars' own shadows, 6 mm over the road's markings) the highest surface there at most 12 cm over the feet, so it runs over the pavement, down a kerb onto the road, over a crossing's stripes,
         a slope or a flight's steps and a landmark's grounds; it leaves out what is more than 15 cm below the feet (water, a drop).
         Its look (ref. どうぶつの森): a round soft shadow under the feet, as dark as the sun's shade in the sun, half that in a building's shadow and by night (the sky's
         light it keeps from the ground at its feet) */
      //<v2
      /* [walkers 2] (ref. a park and its streets on a weekend afternoon) a front door that opens square onto a street pavement is joined to it, and so is the way in
         of a landmark with a footpath: a few people live in those houses, come out, walk about and go home again; some walkers go up a landmark's footpath and stroll
         about its grounds (to a few spots that a straight walk reaches, a pause at each) before going back the way they came */
      //v2>
      //<v3
      /* [walkers 3] (ref. Japanese seasonal street scenes) dressed for the season: winter coats and scarves, an umbrella while it snows; summer straw hats and
         parasols by day (anyone with a brim keeps to walks 5 cm clear to 25 cm up); in spring some stop under a blossoming cherry by their way and look up at it;
         half as many people at night, three quarters in the evening */
      //v3>
      //<v4
      /* [walkers 4] (ref. 集団登校: schoolchildren walking to school together) on a morning a few children with randoseru and yellow caps walk in a line.
         The line is one walker: the first child leads and decides (where to go, when to cross, when to wait, when to turn round); the others walk its trail,
         each a fixed 8.5 cm behind the one before, so they stop when it stops, cross as it crosses and go out over the edge and back in with it.
         Turning round, the whole line turns where it stands and the last child leads the way back. It crosses only if the last child can be over before red,
         and it moves only if none of the children would walk into anyone.
         Held up a long while it turns round (6 s; at a crossing's kerb 40 s); out on a crossing, or caught between others (turned round twice without getting 50 cm on), it walks on past one standing in its way after 3 s, and going out
         over the edge after 3 s it waits for no one */
      //v4>
      const WK=yield*(function*(){
        const PL=.41,ST=.015,RW=.035,HD=.17,SU=.056,rd=c=>c&&(c.t==='road'||c.t==='bridge'),ok=c=>c&&c.t==='road'&&!c.rail,cOf=(x,z)=>C[Math.floor(x+N/2)]?.[Math.floor(z+N/2)],
          SG=[],cut=new Map(),cuts=(c,u)=>{const l=cut.get(c)||[];if(Math.abs(u)>.44||l.some(v=>Math.abs(v-u)<.05))return false;cut.set(c,[...l,u]);return true};
        /* the zebra crossings: on each street meeting a signalled junction, along the zebra's middle (.64 out from the junction's), from kerb to kerb */
        SIG.forEach(c=>DIR.forEach(([a,b])=>{const n=C[c.i+a]?.[c.j+b];if(!ok(n)||n.dir!==(a?'i':'j'))return;const x0=WX(n.i)+.5,z0=WX(n.j)+.5,u=-(a+b)*.36;cuts(n,u);
          SG.push({p:a?[x0+u,z0-PL]:[x0-PL,z0+u],q:a?[x0+u,z0+PL]:[x0+PL,z0+u],k:'x',ax:a?'j':'i',c:n})}));
        //<v2
        /* a front door (where the house drew it) and a landmark's footpath join the pavement of the street in front, square across it */
        L.all.forEach(c=>{const d=c.wkDoor;if(!d||c.o?.k!=='b')return;const r=C[c.i+d[2]]?.[c.j+d[3]];if(!ok(r)||r.dir!==(d[2]?'j':'i'))return;const xr=WX(r.i)+.5,zr=WX(r.j)+.5;
          if(cuts(r,d[2]?d[1]-zr:d[0]-xr))SG.push({p:[d[0],d[1]],q:d[2]?[xr-d[2]*PL,d[1]]:[d[0],zr-d[3]*PL],k:'d',c:r,y0:topY(c)+.06})});
        APR.forEach(a=>{if(a.fp===undefined)return;const uc=(a.sp2[0]+a.sp2[1])/2,[x,z]=a.W(uc,a.vr+.5-PL),r=cOf(x,z),al=Math.abs(a.sf)<.5;if(!ok(r)||r.dir!==(al?'i':'j'))return;
          /* (one that meets the street within 6 cm of a cell's end joins the pavement there) */
          const u=al?x-WX(r.i)-.5:z-WX(r.j)-.5,end=Math.abs(u)>.44,e=end?Math.sign(u)*.5-u:0;if(end||cuts(r,u))SG.push({p:al?[x+e,z]:[x,z+e],q:a.W(uc,a.fp),k:'l',c:r,lot:a})});
        //v2>
        /* the pavement runs: a straight cell's two sides (split where a crossing leaves them), a junction's corners and its footways */
        L.all.forEach(c=>{if(!ok(c))return;const x0=WX(c.i)+.5,z0=WX(c.j)+.5,P=(a,b)=>[x0+a,z0+b];
          if(c.dir!=='x'){const al=c.dir==='i',us=[-.5,...(cut.get(c)||[]).sort((p,q)=>p-q),.5];[-1,1].forEach(s=>{for(let k=0;k+1<us.length;k++)SG.push({p:al?P(us[k],s*PL):P(s*PL,us[k]),q:al?P(us[k+1],s*PL):P(s*PL,us[k+1]),k:'p',o:al?[0,s]:[s,0],c})});return}
          [[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{const arm=rd(C[c.i+a]?.[c.j+b]);if(a)[-1,1].forEach(s=>{if(arm)SG.push({p:P(a*PL,s*PL),q:P(a*.5,s*PL),k:'p',o:[0,s],c})});else[-1,1].forEach(s=>{if(arm)SG.push({p:P(s*PL,b*PL),q:P(s*PL,b*.5),k:'p',o:[s,0],c})});
            if(!arm)SG.push({p:a?P(a*PL,-PL):P(-PL,b*PL),q:a?P(a*PL,PL):P(PL,b*PL),k:'p',o:[a,b],c})})});
        /* no walk reaches the island's edge: it ends 6 cm short of it */
        const E=N/2-.06;SG.forEach(s=>[s.p,s.q].forEach(v=>{v[0]=Math.max(-E,Math.min(E,v[0]));v[1]=Math.max(-E,Math.min(E,v[1]))}));
        /* [walkershadow] the sunlight in the town's own frame (toward the sun) */
        const SL=sunF().z.applyQuaternion(world.getWorldQuaternion(new THREE.Quaternion()).invert());
        /* where to look: every cell a walk crosses */
        const IC=new Uint8Array(N*N),mk=(x,z)=>{const i=Math.floor(x+N/2),j=Math.floor(z+N/2);if(i>=0&&j>=0&&i<N&&j<N)IC[i*N+j]=1};
        SG.forEach(s=>{const n=Math.ceil(Math.hypot(s.q[0]-s.p[0],s.q[1]-s.p[1])/.25);for(let k=0;k<=n;k++)for(const e of [-.06,.06])for(const f of [-.06,.06])mk(s.p[0]+(s.q[0]-s.p[0])*k/n+e,s.p[1]+(s.q[1]-s.p[1])*k/n+f)/*<v2*/;if(s.lot)for(let u=-s.lot.S/2;u<=s.lot.S/2;u+=.5)for(let v=-s.lot.S/2;v<=s.lot.S/2;v+=.5)mk(...s.lot.W(u,v))/*v2>*/});
        /* the town's triangles near the ground of those cells (not the cars, the birds or anything see-through), listed by quarter cell */
        yield;world.updateMatrixWorld(true);const Wi=world.matrixWorld.clone().invert(),M=new THREE.Matrix4(),IM=new THREE.Matrix4(),bb=new THREE.Box3(),TY=new Float32Array(N*N),tv=[],tb=[],CL=new Map(),
          clear=m=>[].concat(m).every(q=>q.transparent||!q.visible),ms=[],
          Q=4*N,qi=v=>Math.max(0,Math.min(Q-1,Math.floor((v+N/2)*4))),
          near=(x0,x1,z0,z1,y0,y1,f)=>{for(let i=qi(x0);i<=qi(x1);i++)for(let j=qi(z0);j<=qi(z1);j++){const k=(i>>2)*N+(j>>2);if(IC[k]&&y0<TY[k]+.3&&y1>TY[k]-.2)f(i*Q+j)}};
        L.all.forEach(c=>{TY[c.i*N+c.j]=topY(c)});
        world.traverse(o=>{if(!o.isMesh||clear(o.material))return;for(let q=o;q;q=q.parent)if(!q.visible||q.userData.rvCar||q.userData.bird)return;ms.push(o)});
        for(const o of ms){yield;const g=o.geometry,pa=g.attributes.position,ix=g.index;if(!pa)continue;if(!g.boundingBox)g.computeBoundingBox();const V=new Float32Array(pa.count*3);
          for(let n=0;n<(o.isInstancedMesh?o.count:1);n++){M.multiplyMatrices(Wi,o.matrixWorld);if(o.isInstancedMesh){o.getMatrixAt(n,IM);M.multiply(IM)}bb.copy(g.boundingBox).applyMatrix4(M);let hit=false;near(bb.min.x,bb.max.x,bb.min.z,bb.max.z,bb.min.y,bb.max.y,()=>{hit=true});if(!hit)continue;
            const e=M.elements;for(let v=0;v<pa.count;v++){const x=pa.getX(v),y=pa.getY(v),z=pa.getZ(v);V[v*3]=e[0]*x+e[4]*y+e[8]*z+e[12];V[v*3+1]=e[1]*x+e[5]*y+e[9]*z+e[13];V[v*3+2]=e[2]*x+e[6]*y+e[10]*z+e[14]}
            const nt=(ix?ix.count:pa.count)/3;for(let t=0;t<nt;t++){const a=(ix?ix.getX(t*3):t*3)*3,b=(ix?ix.getX(t*3+1):t*3+1)*3,c=(ix?ix.getX(t*3+2):t*3+2)*3,
              x0=Math.min(V[a],V[b],V[c]),x1=Math.max(V[a],V[b],V[c]),z0=Math.min(V[a+2],V[b+2],V[c+2]),z1=Math.max(V[a+2],V[b+2],V[c+2]),y0=Math.min(V[a+1],V[b+1],V[c+1]),y1=Math.max(V[a+1],V[b+1],V[c+1]);let id=-1;
              near(x0,x1,z0,z1,y0,y1,k=>{if(id<0){id=tv.length/9;for(const q of [a,b,c])tv.push(V[q],V[q+1],V[q+2]);tb.push(x0,x1,z0,z1,y0,y1)}if(!CL.has(k))CL.set(k,[]);CL.get(k).push(id)})}}}
        /* the highest surface under (x,z) at most a step above yr (-9: none); and whether nothing between a step and h over the feet (y) lies within r */
        const TV=new Float32Array(tv),TB=new Float32Array(tb),NO=[],
          gy=(x,z,yr)=>{let b=-9;for(const t of CL.get(qi(x)*Q+qi(z))||NO){const q=t*6;if(x<TB[q]||x>TB[q+1]||z<TB[q+2]||z>TB[q+3]||TB[q+4]>yr+SU)continue;
            const o=t*9,ax=TV[o],az=TV[o+2],e0=TV[o+3]-ax,e1=TV[o+5]-az,f0=TV[o+6]-ax,f1=TV[o+8]-az,d=e0*f1-f0*e1;if(Math.abs(d)<1e-10)continue;const px=x-ax,pz=z-az,u=(px*f1-f0*pz)/d,w=(e0*pz-px*e1)/d;
            if(u<-1e-6||w<-1e-6||u+w>1+1e-6)continue;const y=TV[o+1]+u*(TV[o+4]-TV[o+1])+w*(TV[o+7]-TV[o+1]);if(y<=yr+SU&&y>b)b=y}return b},
          sd=(x,z,ax,az,bx,bz)=>{const dx=bx-ax,dz=bz-az,l=dx*dx+dz*dz,s=l?Math.max(0,Math.min(1,((x-ax)*dx+(z-az)*dz)/l)):0,ex=x-ax-s*dx,ez=z-az-s*dz;return ex*ex+ez*ez},
          free=(x,z,y,r=RW,h=HD)=>{for(let i=qi(x-r);i<=qi(x+r);i++)for(let j=qi(z-r);j<=qi(z+r);j++)for(const t of CL.get(i*Q+j)||NO){const q=t*6;
            if(TB[q+5]<y+SU||TB[q+4]>y+h||x<TB[q]-r||x>TB[q+1]+r||z<TB[q+2]-r||z>TB[q+3]+r)continue;const o=t*9,ax=TV[o],az=TV[o+2],e0=TV[o+3]-ax,e1=TV[o+5]-az,f0=TV[o+6]-ax,f1=TV[o+8]-az,d=e0*f1-f0*e1;
            if(Math.abs(d)>1e-10){const px=x-ax,pz=z-az,u=(px*f1-f0*pz)/d,w=(e0*pz-px*e1)/d;if(u>=0&&w>=0&&u+w<=1)return false}
            if(Math.min(sd(x,z,TV[o],TV[o+2],TV[o+3],TV[o+5]),sd(x,z,TV[o+3],TV[o+5],TV[o+6],TV[o+8]),sd(x,z,TV[o+6],TV[o+8],TV[o],TV[o+2]))<r*r)return false}return true};
        /* [walkershadow] the shadows: grid point (i,j) is at gp(i,j) (square to the streets, so a kerb's edge runs along the grid); each walker's shadow is a mesh over the grid points its shadow covers */
        const SHG=new THREE.Group(),GS=.0125,gp=(i,j)=>[i*GS,j*GS],
          /* where it covers: not where a grid point was left out, and only on what is near level (a cell across a step stands steep: one seen behind another would darken twice) */
          FK='float fk=vK*smoothstep(.6,.8,abs(normalize(cross(dFdx(vW),dFdy(vW))).y));',
          DISC='float ao=(1.-smoothstep(uD.z-uD.w,uD.z+uD.w,length(vLP-uD.xy)))*fk;',
          /* the ground at a grid point: the surface there (gy), or the top of anything level within a grid step of it that is higher (a narrow kerb top, a step's nosing, a sill; a kerb's or a stair's top beside it, so the cells across a step lie over its edge, not through it), or one up to 1.2 cm above that, so the
             shadow lies over every level surface under it, never through one or just under one; none on a cell that was not looked at (IC) */
          gtop=(x,z,yr)=>{const i0=Math.floor(x+N/2),j0=Math.floor(z+N/2);if(!IC[i0*N+j0])return -9;let b=gy(x,z,yr),b0;do{b0=b;for(let i=qi(x-GS);i<=qi(x+GS);i++)for(let j=qi(z-GS);j<=qi(z+GS);j++)for(const t of CL.get(i*Q+j)||NO){const q=t*6,y=TB[q+4];
              if(TB[q+5]-y>1e-4||y>Math.max(yr+SU,b+.012)||y<=b||TB[q]>x+GS||TB[q+1]<x-GS||TB[q+2]>z+GS||TB[q+3]<z-GS)continue;const o=t*9,P=[[TV[o]-x,TV[o+2]-z],[TV[o+3]-x,TV[o+5]-z],[TV[o+6]-x,TV[o+8]-z]];
              if([0,1,2].every(e=>{const a=P[e],c=P[(e+1)%3],nx=c[1]-a[1],nz=a[0]-c[0],pa=nx*a[0]+nz*a[1],pb=nx*P[(e+2)%3][0]+nz*P[(e+2)%3][1],r=GS*(Math.abs(nx)+Math.abs(nz));return Math.max(pa,pb)>=-r&&Math.min(pa,pb)<=r}))b=y}}while(b>b0);return b},
          shade=w=>{const D=new THREE.Vector4(),DV='attribute float aK;varying vec2 vLP;varying float vK;varying vec3 vW;',VV='vLP=position.xz;vK=aK;vW=position;',
              DF='varying vec2 vLP;varying float vK;varying vec3 vW;uniform vec4 uD;',U={uD:{value:D}},
              mt=veil(.9,U,'wkshadow',DV,VV,DF,FK+DISC,'opacity*ao*max(getShadowMask(),.5)',true),m=new THREE.Mesh(new THREE.BufferGeometry(),mt);
            mt.side=THREE.DoubleSide;m.receiveShadow=true;m.renderOrder=1;m.frustumCulled=false;m.visible=false;SHG.add(m);w.sh={m,mt,al:mt.opacity,D,hc:new Map(),bx:null}},
          /* where it now is: hidden with the walker, fading in as it pops up; the round shadow and the grid points it covers (only when those change: the ground is kept, by the feet's level) */
          shUp=(w,WI)=>{const h=w.sh,g=w.g;h.m.visible=g.visible&&g.scale.x>.01;if(!h.m.visible)return;h.mt.opacity=h.al*Math.min(1,g.scale.x)*(w.fa??1);const y0=w.y,r=.042*w.sc,e=1.4*r;h.D.set(w.x,w.z,r,.4*r);
            const i0=Math.floor((w.x-e)/GS),i1=Math.ceil((w.x+e)/GS),j0=Math.floor((w.z-e)/GS),j1=Math.ceil((w.z+e)/GS),yq=Math.round(y0*100),yb=yq/100,ni=i1-i0+1,nj=j1-j0+1,n=ni*nj;
            if(h.bx&&h.bx.join()===[i0,i1,j0,j1,yq].join())return;h.bx=[i0,i1,j0,j1,yq];
            if(!h.P||h.P.length<n*3){const c=Math.ceil(n*1.5),gm=new THREE.BufferGeometry();h.P=new Float32Array(c*3);h.K=new Float32Array(c);h.I=new Uint32Array(c*6);
              /* (its normal, for the sun's shadow lookup only, turned to the sun: the lookup is moved toward it by the map's normal bias, clear of the ground's own depth even with the sun low) */gm.setAttribute('normal',new THREE.BufferAttribute(new Float32Array(c*3).map((_,k)=>SL.getComponent(k%3)),3));gm.setAttribute('position',new THREE.BufferAttribute(h.P,3));gm.setAttribute('aK',new THREE.BufferAttribute(h.K,1));gm.setIndex(new THREE.BufferAttribute(h.I,1));h.m.geometry.dispose();h.m.geometry=gm}
            if(h.hy!==yq||h.hc.size>4*n+2000){h.hc.clear();h.hy=yq}
            const Y=[];for(let i=i0;i<=i1;i++)for(let j=j0;j<=j1;j++){const k=i*65536+j;let y=h.hc.get(k);if(y===undefined){const [x,z]=gp(i,j),s=gtop(x,z,yb+.064);y=s>yb-.15?s:null;h.hc.set(k,y)}Y.push(y)}
            let c=0,t=0;for(let i=0;i<ni;i++)for(let j=0;j<nj;j++){const [x,z]=gp(i0+i,j0+j),y=Y[c];
              h.P[c*3]=x;h.P[c*3+1]=(y??yb-.2)+.01;h.P[c*3+2]=z;h.K[c]=y===null?0:1;if(i<ni-1&&j<nj-1){const a=c,b=c+1,d=c+nj;h.I.set([a,b,d,b,d+1,d],t);t+=6}c++}
            const gm=h.m.geometry;gm.attributes.position.needsUpdate=gm.attributes.aK.needsUpdate=gm.index.needsUpdate=true;gm.setDrawRange(0,t)};
        SHG.userData.rvStill=1;SHG.userData.nosnow=1;world.add(SHG);
        /* a walk's samples (x,y,z; null where it cannot go): offsets o (along the normal n, outward) are tried in turn where the straight line is blocked, eased in and out,
           and a pavement walk never steps down off its kerb (yp: the pavement's top) toward the carriageway; where the kerb is cut away (a plaza meeting the street) it may go down to the street's level on its own line or outward of it. part: where nothing passes, the walk ends 3 cm short of it (end: a dead end).
           rg: also the room either side of each sample (lo, hi: how far a walker may step aside, in 1.5 cm steps up to 6 cm (rg 2, a crossing: 12 cm), on the same level and clear, and never in toward the carriageway off the kerb) */
        const walk=(p,q,y0,n,yp,rw=RW,hd=HD,part=false,rg=false)=>{const L0=Math.hypot(q[0]-p[0],q[1]-p[1]),K0=Math.max(2,Math.ceil(L0/ST)+1),O=n?[0,.015,-.015,.03,-.03,.045,.06]:[0],
            at=(k,o)=>[p[0]+(q[0]-p[0])*k/(K0-1)+(n?n[0]*o:0),p[1]+(q[1]-p[1])*k/(K0-1)+(n?n[1]*o:0)],
            fit=(k,o,yr)=>{const [x,z]=at(k,o),y=gy(x,z,yr);return y>yr-SU&&(yp===undefined||y>yp-.03||o>=0&&y>yp-.045)&&free(x,z,y,rw,hd)?y:null},need=[];let K=K0;
          for(let k=0;k<K0;k++){const o=O.find(o=>fit(k,o,yp??y0)!==null);if(o===undefined){if(part&&k>=10){K=k-2;break}return null}need.push(o)}
          /* each offset eased in and out over its neighbours (6 mm a sample), on the side it is on */
          const ez=need.slice(0,K).map((_,k)=>{let a=0,b=0;for(let j=0;j<K;j++){const d=Math.abs(k-j)*.006,o=need[j];if(o>0)a=Math.max(a,o-d);else if(o<0)b=Math.min(b,o+d)}return a>0&&b<0?need[k]:a||b});
          for(const off of [ez,need]){const out=[];let yr=y0;
            for(let k=0;k<K&&out.length===k*3;k++){const y=fit(k,off[k],yr);if(y===null)break;const [x,z]=at(k,off[k]);out.push(x,y,z);yr=y}
            if(out.length<K*3)continue;
            /* at a step the feet go up to the higher level 2 cm before the edge (a toe on the kerb): the body never overhangs a kerb or a stair below its own level */
            const f=new Float32Array(out),up=[];for(let k=0;k+1<K;k++){const y0=out[k*3+1],y1=out[k*3+4];if(Math.abs(y1-y0)<=.008)continue;const hi=Math.max(y0,y1);let a=0,b=1;
              for(let n=0;n<6;n++){const m=(a+b)/2,y=gy(out[k*3]+(out[k*3+3]-out[k*3])*m,out[k*3+2]+(out[k*3+5]-out[k*3+2])*m,hi);if((y>hi-.004)===(y1>y0))b=m;else a=m}
              up.push([out[k*3]+(out[k*3+3]-out[k*3])*a,out[k*3+2]+(out[k*3+5]-out[k*3+2])*a,hi])}
            up.forEach(([ex,ez,hi])=>{for(let j=0;j<K;j++)if(f[j*3+1]<hi&&Math.hypot(f[j*3]-ex,f[j*3+2]-ez)<.02)f[j*3+1]=hi});
            const nn=n||[-(q[1]-p[1])/L0,(q[0]-p[0])/L0],lo=new Float32Array(K),hi=new Float32Array(K);
            /* the room to either side (4 steps of 1.5 cm, a crossing's 8): level ground, free of anything; at a kerb or a stair the side may be on either of its levels (it runs on alongside), or on the ground under the step's foot (a toe on the kerb) -- on a crossing only its own level (it is wide: a lane beside a kerb would hang over it) */
            if(rg)for(let k=0;k<K;k++){const y0=gy(f[k*3],f[k*3+2],f[k*3+1]+.004);for(const e of [-1,1]){let m=0;for(let st=1;st<=(rg===2?8:4);st++){const o=st*.015*e,x=f[k*3]+nn[0]*o,z=f[k*3+2]+nn[1]*o,y=gy(x,z,f[k*3+1]+.004);
              if((Math.abs(y-f[k*3+1])<.004||rg!==2&&(Math.abs(y-y0)<.006||k>0&&Math.abs(y-f[k*3-2])<.004||k+1<K&&Math.abs(y-f[k*3+4])<.004))&&(yp===undefined||e>0||y>yp-.03)&&free(x,z,y,rw,hd))m=o;else break}if(e<0)lo[k]=m;else hi[k]=m}}
            return {f,K,len:L0*(K-1)/(K0-1),nn,lo,hi,end:K<K0?at(K-1,0):null}}return null};
        const nodes=[],nodeAt=(x,z,y)=>{let m=nodes.find(m=>Math.abs(m.x-x)<1e-4&&Math.abs(m.z-z)<1e-4&&Math.abs(m.y-y)<.03);if(!m)nodes.push(m={x,z,y,e:[]});return m},WS=[];
        for(const s of SG){yield;const yp=topY(s.c)+.035;let w=walk(s.p,s.q,/*<v2*/s.y0??/*v2>*/yp,s.o,s.k==='p'?yp:undefined,RW,HD,s.k==='p',s.k==='x'?2:true);
          /* a pavement blocked at its start (a tunnel's far mouth) is walked from its other end up to the block */if(!w&&s.k==='p'&&(w=walk(s.q,s.p,yp,s.o,yp,RW,HD,true,true))){if(!w.end)continue;s.p=s.q}if(!w)continue;Object.assign(s,w);if(s.end)s.q=s.end;const f=s.f,K=s.K;/*<v3*/s.wd=true;for(let k=0;k<K&&s.wd;k+=2)s.wd=free(f[k*3],f[k*3+2],f[k*3+1],.05,.25);/*v3>*/
          s.A=nodeAt(s.p[0],s.p[1],f[1]);s.B=nodeAt(s.q[0],s.q[1],f[K*3-2]);s.A.e.push(s);s.B.e.push(s);WS.push(s)}
        /* the ways out and in: where a pavement runs square off the island's edge (cut 6 cm short of it), out: the way out */
        const EX=nodes.filter(m=>{if(m.e.length!==1||m.e[0].k!=='p'||Math.abs(m.x)<E-1e-6&&Math.abs(m.z)<E-1e-6)return false;const s=m.e[0],o=s.A===m?s.B:s.A,l=Math.hypot(m.x-o.x,m.z-o.z);m.out=[(m.x-o.x)/l,(m.z-o.z)/l];
          if(Math.abs(m.x)>=E-1e-6&&Math.abs(m.out[0])>.99||Math.abs(m.z)>=E-1e-6&&Math.abs(m.out[1])>.99)return true;m.out=null;return false});
        /* [leaving] what each meeting point of walks is: a corner (two pavements meeting at an angle), a junction (three or more ways, or a crossing), an end (no way on), a way out,
           or a middle (two pavements in line, cut at a door, a footpath or a tree): turning back is for corners, junctions and ends, not middles (nor anywhere at a crossing: kz), and going out of the scene for a few steps past a bend away from crossings */
        nodes.forEach(m=>{const pe=m.e.filter(e=>e.k==='p'||e.k==='x');if(m.out)m.kd='edge';else if(pe.length<=1)m.kd='end';else if(pe.length>2||pe.some(e=>e.k==='x'))m.kd='junc';
          else{const d=pe.map(e=>{const o=e.A===m?e.q:e.p,a=e.A===m?e.p:e.q,l=Math.hypot(o[0]-a[0],o[1]-a[1]);return [(o[0]-a[0])/l,(o[1]-a[1])/l]});m.kd=d[0][0]*d[1][0]+d[0][1]*d[1][1]<-.87?'mid':'corner'}});
        const CN=nodes.filter(m=>(m.kd==='corner'||m.kd==='junc')&&m.e.some(e=>e.k==='p'));
        //<v3
        /* a pavement's run from corner to corner (through its middles) is wide enough for a hat or a parasol (wr) only if it is all along: one with one chooses only those at a corner, so it does not meet a narrow stretch in a middle and turn back there */
        for(const s of WS)if(s.k==='p'&&s.wr===undefined){const r=[s];for(let k=0;k<r.length;k++)for(const m of [r[k].A,r[k].B])if(m.kd==='mid')for(const e of m.e)if(e.k==='p'&&!r.includes(e))r.push(e);const ok=r.every(e=>e.wd);r.forEach(e=>e.wr=ok)}
        //v3>
        const pv=WS.filter(s=>s.k==='p'),tot=pv.reduce((a,s)=>a+s.len,0),R=rng(T.seed^0x5a17),
          nW=tot<2?0:Math.round(Math.max(4,Math.min(8,Math.round(tot/4)))/*<v3*/*(T.time==='夜'?.5:T.time==='夕方'?.75:1)/*v3>*/);
        /* the figures: the app's person (two legs, a capsule body, a round head, in the landmarks' scale) with the legs and two short arms hung from the hips and shoulders, so they swing */
        const CM=new Map(),clipM=m=>{let c=CM.get(m);if(!c){c=m.clone();c.clippingPlanes=CLIP;CM.set(m,c)}return c},
          //<v3
          /* [parasol] a summer parasol (日傘; ref. the lace parasols of 明治・大正, as in 竹久夢二's 美人画) in one mesh, one draw (its colours in its vertices): a domed canopy on N ribs, the cloth between two ribs lying a little
             under them and its edge cut in a curve from tip to tip, a paler lining under it, a tip, a thin shaft and a crook handle; its foot (y 0) is the hand, the rim
             Y0 over it, at a figure's scale 1 (R: the canopy's radius, H: its rise, SG: the cloth's sag, SC: how far the edge curves in between tips, F: the lace frill's depth) */
          PC=new Map(),PM=mat('#ffffff',{vertexColors:true,flatShading:false}),PAR=c=>{let g=PC.get(c);if(g)return g;
            const N=8,R=.055,H=.026,PW=1.7,SG=.0035,SC=.05,Y0=.1575,
              F=.009,LN=mix(c,'#ffffff',.6),
              /* a point of the canopy at angle a, t of the way out: ph is where it is between two ribs (0 at one, 1 at the next) */
              cp=(a,t,dy=0)=>{const ph=a/(2*Math.PI)*N%1,sg=Math.sin(Math.PI*ph),r=R*t*(1-SC*sg*t**6);return [r*Math.sin(a),Y0+H*(1-t**PW)-SG*sg*Math.sin(Math.PI*t*.9)+dy,r*Math.cos(a)]},
              /* a grid of rows (ring by ring) round the axis, wrapped, in the colour col gives it; under: its faces turned down */
              grid=(M,rows,f,col,under)=>{const p=[],cl=[],ix=[];rows.forEach((t,i)=>{const C=new THREE.Color(col(t));for(let j=0;j<M;j++){p.push(...f(j/M*2*Math.PI,t));cl.push(C.r,C.g,C.b)}
                  if(i)for(let j=0;j<M;j++){const a=(i-1)*M+j,b=(i-1)*M+(j+1)%M,d=i*M+j,e=i*M+(j+1)%M;ix.push(...(under?[a,b,d,b,e,d]:[a,d,b,b,d,e]))}});
                const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('color',new THREE.Float32BufferAttribute(cl,3));g.setIndex(ix);g.computeVertexNormals();return g.toNonIndexed()},
              /* a plain piece in one colour */
              one=(g,cc,x,y,z)=>{g.deleteAttribute('uv');g.translate(x,y,z);const C=new THREE.Color(cc),n=g.attributes.position.count;g.setAttribute('color',new THREE.Float32BufferAttribute(Array.from({length:n*3},(_,k)=>[C.r,C.g,C.b][k%3]),3));return g.index?g.toNonIndexed():g},
              T=[0,.25,.5,.7,.85,.95,1],M=N*6,
              parts=[grid(M,T,cp,()=>c),grid(M,T,(a,t)=>cp(a,t,-.0012),()=>LN,true),
                one(new THREE.ConeGeometry(.0022,.01,6),'#d9d4cb',0,Y0+H+.004,0),one(new THREE.CylinderGeometry(.0015,.0015,Y0+H,5),'#d9d4cb',0,(Y0+H)/2,0),
                one(new THREE.TorusGeometry(.0065,.0017,4,8,Math.PI).rotateZ(Math.PI),'#f4efe6',.0065,0,0)];
            /* the lace: a frill hanging from the rim, its foot in three small scallops between two ribs, white both sides */
            {const L='#fbf8f2',fr=(a,t,o)=>{const e=cp(a,1),k=1+.04*t,ph=a/(2*Math.PI)*N*3%1;return [e[0]*k*(1-o),e[1]-t*F*(.6+.4*Math.sin(Math.PI*ph)),e[2]*k*(1-o)]};
              parts.push(grid(N*12,[0,1],(a,t)=>fr(a,t,0),()=>L),grid(N*12,[0,1],(a,t)=>fr(a,t,.015),()=>L,true))}
            g=BGU.mergeGeometries(parts);PC.set(c,g);return g},
          //v3>
          CC=['#e07a5f','#3d78b0','#e86f9a','#ffb400','#69db7c','#4dabf7','#7a8a9a','#2b4a7a','#d9a441','#ff922b'],
          fig=(col,sc/*<v3*/,o={}/*v3>*/)=>{const g=new THREE.Group();g.userData.person=1;/*<v3*/g.rotation.order='YXZ';/*v3>*/const lg=mat(mix(col,'#2b2e36',.55)),cm=mat(col),
              part=(geo,m,x,y,z=0,p=g)=>{const l=new THREE.Mesh(geo,m);l.position.set(x,y,z);p.add(l);return l},
              limb=(geo,m,x,y,dy)=>{const p=new THREE.Group();p.position.set(x,y,0);part(geo,m,0,dy,0,p);g.add(p);return p};
            const legs=[-1,1].map(e=>limb(new THREE.CylinderGeometry(.011*sc,.012*sc,.05*sc,6),lg,e*.014*sc,.05*sc,-.025*sc)),arms=[-1,1].map(e=>limb(new THREE.CapsuleGeometry(.009*sc,.034*sc,2,6),cm,e*.036*sc,.122*sc,-.024*sc));
            part(new THREE.CapsuleGeometry(.033*sc,.045*sc,3,8),cm,0,.085*sc);part(SPH(.032*sc,10,8),mat('#f1c9a5'),0,.17*sc);
            //<v3
            /* a winter coat down to the knees and a scarf; a brim (a straw hat, a parasol or an umbrella held up in the right hand) */
            if(o.coat){part(new THREE.CapsuleGeometry(.036*sc,.06*sc,3,8),cm,0,.078*sc);part(new THREE.TorusGeometry(.021*sc,.008*sc,5,12).rotateX(Math.PI/2),mat(o.coat),0,.137*sc)}
            if(o.hat){part(new THREE.CylinderGeometry(.046*sc,.046*sc,.005*sc,14),mat('#e9d6a0'),0,.188*sc);part(new THREE.CylinderGeometry(.026*sc,.03*sc,.026*sc,12),mat('#e9d6a0'),0,.2*sc);part(new THREE.CylinderGeometry(.0305*sc,.0305*sc,.006*sc,12),mat('#c8553d'),0,.193*sc)}
            if(o.umb){g.userData.umb=1;arms[1].rotation.x=-.75;
              /* a summer parasol in the hand, leant back and out a little over the shoulder */
              if(o.par){const m=part(PAR(o.umb),PM,.03*sc,.08*sc,.03*sc);m.scale.setScalar(sc);m.rotation.set(-.18,0,-.08)}else
              {part(new THREE.CylinderGeometry(.0025*sc,.0025*sc,.2*sc,5),mat('#5b5f66'),.03*sc,.17*sc,.03*sc);part(new THREE.ConeGeometry(o.r*sc,.035*sc,10,1,true),mat(o.umb,{side:THREE.DoubleSide}),.03*sc,.255*sc,.03*sc)}}
            //v3>
            //<v4
            /* a schoolchild's randoseru and yellow cap */
            if(o.kid){part(new THREE.BoxGeometry(.05*sc,.056*sc,.03*sc),mat(o.kid),0,.1*sc,-.044*sc);const cp=mat('#ffd43b');part(new THREE.SphereGeometry(.034*sc,12,6,0,Math.PI*2,0,Math.PI/2),cp,0,.175*sc);part(new THREE.CylinderGeometry(.026*sc,.026*sc,.004*sc,10,1,false,-Math.PI/2,Math.PI),cp,0,.177*sc,.012*sc)}
            //v4>
            /* clipped at the island's edge, like the cars, so one going out over it is cut off there */g.traverse(o=>{if(o.isMesh)o.material=clipM(o.material)});
            world.add(g);return {g,legs,arms,sc}};
        /* a point along a walk (u from its start): between two samples a slope is followed, a step (a kerb, a stair) is taken halfway */
        const P=[],pos=(s,u,o)=>{const k=Math.max(0,Math.min(s.K-1.001,u/s.len*(s.K-1))),i=Math.floor(k),f=k-i,a=s.f;for(let c=0;c<3;c++)o[c]=a[i*3+c]+(a[i*3+3+c]-a[i*3+c])*f;if(Math.abs(a[i*3+4]-a[i*3+1])>.008)o[1]=a[i*3+(f<.5?1:4)];return o},
          add=(s,u,d,F,v)=>{const q=pos(s,u,[0,0,0]);const w={...F,s,u,d,x:q[0],y:q[1],z:q[2],v,cv:0,ox:0,oz:0,ovx:0,ovz:0,hs:[],yaw:Math.atan2((s.q[0]-s.p[0])*d,(s.q[1]-s.p[1])*d),ph:R()*6,amp:0,st:0,pz:0,m:'net'};P.push(w);shade(w);return w},
          room=(q,r)=>!P.some(w=>w.g.visible&&Math.hypot(w.x-q[0],w.z-q[2])<r);
        //<v3
        const S=T.season,day=T.time==='朝'||T.time==='昼',CW=['#3b4a6b','#6b4a3a','#4a4f57','#8a6d4b','#7a2f3a','#2f5a4a'],dress=()=>S==='冬'?{coat:['#d84a3a','#f2efe6','#e8c34a','#5a8ac0'][Math.floor(R()*4)],umb:T.fx.has('snow')&&R()<.6?['#e9eef2','#d84a3a','#3d6fb0','#f2c94c'][Math.floor(R()*4)]:null,r:.06}
            :S==='夏'&&day?(R()<.35?{hat:1}:R()<.45?{umb:['#ffffff','#f2c4d2','#cddff0','#f4e2ad'][Math.floor(R()*4)],par:1}:{}):{};
        //v3>
        /* the pace: 12.75-16.5 cm a second (a figure is 16 cm tall, so 1.3-1.65 m/s: a brisk, natural walk; was two thirds of it) */
        for(let k=0,tries=0;k<nW&&tries<200;tries++){/*<v3*/const o=dress(),ps=o.hat||o.umb?pv.filter(s=>s.wd):pv;if(!ps.length)continue;/*v3>*/const sl=/*<v3*/ps||/*v3>*/pv,s=sl[Math.floor(R()*sl.length)],u=R()*s.len;/* (spread out: 60 cm from anyone, after many tries 20 cm) */if(!room(pos(s,u,[0,0,0]),tries<150?.6:.2))continue;
          const sc=.76+R()*.08,w=add(s,u,R()<.5?1:-1,fig(/*<v3*/o.coat?CW[Math.floor(R()*CW.length)]:/*v3>*/CC[Math.floor(R()*CC.length)],sc/*<v3*/,o/*v3>*/),(.1275+R()*.0375)/1000);/*<v3*/w.wide=o.hat||o.umb;/*v3>*/k++}
        //<v2
        /* the people who live behind the joined front doors (up to three): indoors at first, out for 12-30 s at a time */
        WS.filter(s=>s.k==='d').slice(0,3).forEach(h=>{/*<v3*/const o=dress();/*v3>*/const w=add(h,0,1,fig(CC[Math.floor(R()*CC.length)],.76+R()*.08/*<v3*/,o/*v3>*/),(.1275+R()*.0375)/1000);
          w.home=h;w.m='in';w.tin=R()*6000;w.g.visible=false;/*<v3*/w.wide=o.hat||o.umb;/*v3>*/});
        /* and a visitor on the way up each landmark's footpath (up to two) */
        WS.filter(s=>s.k==='l').slice(0,2).forEach(l=>{/*<v3*/const o=dress();/*v3>*/const w=add(l,l.len*.3,1,fig(/*<v3*/o.coat?CW[Math.floor(R()*CW.length)]:/*v3>*/CC[Math.floor(R()*CC.length)],.76+R()*.08/*<v3*/,o/*v3>*/),(.1275+R()*.0375)/1000);/*<v3*/w.wide=o.hat||o.umb;/*v3>*/});
        //v2>
        //<v4
        /* on a morning: three or four schoolchildren in a line, the first one leading */
        const SCH=[];if(T.time==='朝'){const ps=pv.filter(s=>s.len>.3);for(let tries=0;tries<30&&ps.length;tries++){const s=ps[Math.floor(R()*ps.length)],d=R()<.5?1:-1,n=3+Math.floor(R()*2);
          const us=Array.from({length:n},(_,k)=>(d>0?s.len-.02:.02)-d*k*.085);if(us.some(u=>u<0||u>s.len)||!us.every(u=>room(pos(s,u,[0,0,0]),.15)))continue;
          /* G: the line (m: the children, first the one leading; tr: the leader's trail, oldest first, L its length so far; id: how long it has not got on (not counting waiting at a kerb for the lights); rv: how many times it has turned round without getting 50 cm on) */
          const G={m:[],tr:[],L:0,gap:.085,id:0,rv:0};us.forEach(u=>{const w=add(s,u,d,fig(CC[Math.floor(R()*CC.length)],.56+R()*.06,{kid:R()<.5?'#c0392b':'#2b2b30'}),.135/1000);w.G=G;G.m.push(w)});SCH.push(G);break}}
        //v4>
        //<v3
        /* the cherries in blossom (in spring, the pink-crowned trees: the town's own, instanced, and a landmark's), and on a street walk the point nearest each within 60 cm of its trunk */
        const CK=[],ckAdd=(x,z)=>{if(!CK.some(c=>Math.hypot(c[0]-x,c[1]-z)<.05))CK.push([x,z])};if(S==='春'){const pk=new Set([...LEAF['春'].slice(0,2),'#f38db3'].map(c=>c.slice(1))),v=new THREE.Vector3(),sc=new THREE.Vector3(),qq=new THREE.Quaternion();
          for(const o of ms){if(!o.isMesh||![].concat(o.material).some(q=>q.color&&pk.has(q.color.getHexString())))continue;let t=o;while(t&&!t.userData.tree)t=t.parent;
            if(t){t.getWorldPosition(v).applyMatrix4(Wi);ckAdd(v.x,v.z)}else if(o.isInstancedMesh){const g=o.geometry;for(let n=0;n<o.count;n++){o.getMatrixAt(n,IM);M.multiplyMatrices(Wi,o.matrixWorld).multiply(IM).decompose(v,qq,sc);
              /* a tree, not a bush */if(g.boundingBox.max.y*sc.y>.25)ckAdd(v.x,v.z)}}}
          pv.forEach(s=>CK.forEach(([x,z])=>{let b=null;for(let k=0;k<s.K;k++){const d=Math.hypot(s.f[k*3]-x,s.f[k*3+2]-z);if(d<.6&&(!b||d<b.d))b={d,u:k/(s.K-1)*s.len,x,z}}if(b)(s.ck=s.ck||[]).push(b)}))}
        //v3>
        /* a crossing is set out on only on its steady green (sig: the junction's signals), when the walker can be over it before red at its crossing pace
           (XV: a quarter faster than it strolls) with a second to spare, and with no car on it (a car's middle within 30 cm of its line: one waiting at
           the stop line is not) */
        const XV=1.25,
          xOK=(s,t,w)=>{const g=sig(s.ax,t%SC);if(g.ped!=='g'||(s.len/*<v4*/+(w.G?(w.G.m.length-1)*w.G.gap:0)/*v4>*/)/(w.v*XV)>g.left-1000)return false;return !CARS.some(o=>o.car.visible&&sd(o.p.x,o.p.z,s.p[0],s.p[1],s.q[0],s.q[1])<.3*.3)},
          dOf=(s,n)=>s.A===n?1:-1,
          /* a lane on a crossing (3.5 or 12 cm to the left of its way: two abreast 8.5 cm apart, and 7 cm from the other way's): the inner one, else the outer one, if nobody setting out that way at that end holds it */
          lane=(w,s,d)=>{const h=P.filter(o=>o!==w&&o.s===s&&o.d===d&&(d>0?o.u:s.len-o.u)<.25).map(o=>o.qo);return [.035,.12].find(v=>!h.includes(v))??.035},
          //<v4
          /* the line's trail: tp adds where the leader w now is; at(G,D) is the point D along it (s, u, d: the walk there) */
          tp=(G,w)=>{const l=G.tr[G.tr.length-1],e=l?Math.hypot(w.x-l.x,w.z-l.z):0;G.L+=e;if(e>1e-4)G.id=0;G.tr.push({x:w.x,y:w.y,z:w.z,s:w.s,u:w.u,d:w.d,off:w.m!=='net',L:G.L});
            while(G.tr.length>2&&G.tr[1].L<G.L-(G.m.length-1)*G.gap-.05)G.tr.shift()},
          at=(G,D)=>{const T=G.tr;if(D<=T[0].L)return T[0];for(let i=1;i<T.length;i++){const b=T[i];if(b.L<D)continue;const a=T[i-1],f=b.L>a.L?(D-a.L)/(b.L-a.L):1,n=f<.5?a:b;
              return {x:a.x+(b.x-a.x)*f,y:a.y+(b.y-a.y)*f,z:a.z+(b.z-a.z)*f,s:n.s,u:a.s===b.s?a.u+(b.u-a.u)*f:n.u,d:n.d,off:a.off||b.off,L:D}}return T[T.length-1]},
          /* held up 3 s out on a crossing, or caught between others (turned round twice without getting on), the line asks one standing still in its way to make room:
             that one stands aside for it (2.5 s) and the children squeeze by it, never through it (only one by the line, within 15 cm of a child: not everyone standing anywhere in the town) */
          xs=(G,o)=>{const L=G.m[0];if(G.id>3000&&!o.cv&&!o.G&&!(o.yd>0)&&(L.s.k==='x'&&!L.xw||G.rv>1)&&G.m.some(c=>Math.hypot(c.x-o.x,c.z-o.z)<.15)){o.sq=L;o.yd=2500}return false},
          /* the first child the leader's step to q would walk into anyone (as a walker's own step, 7.5 cm ahead, 6.6 cm beside; one squeezing past the line, or waiting aside for it: their bodies and 6 mm), or null */
          gB=(G,q)=>{const l=G.tr[G.tr.length-1],dl=Math.hypot(q[0]-l.x,q[2]-l.z);for(let k=1;k<G.m.length;k++){const c=G.m[k],D=G.L+dl-k*G.gap;
              const p=D>G.L?{x:l.x+(q[0]-l.x)*(D-G.L)/dl,z:l.z+(q[2]-l.z)*(D-G.L)/dl}:at(G,D),fx=p.x-c.x,fz=p.z-c.z;
              const o=P.find(o=>{if(o.G===G||!o.g.visible||xs(G,o))return false;const d=Math.hypot(o.x-p.x,o.z-p.z),ah=(o.x-c.x)*fx+(o.z-c.z)*fz;return d<Math.hypot(o.x-c.x,o.z-c.z)&&(o.sq&&o.sq.G===G||o.yf===G.m[0]?d<.03*(c.sc+o.sc)+.006:ah>0?d<.075:ah<0?d<.036*(c.sc+o.sc):d<.066)});if(o)return o}return null},
          /* the whole line turns round where it stands: its trail is walked back the other way, and the last child leads (not while the last one is still coming in over the edge) */
          rev=G=>{const n=G.m.length,D0=G.L-(n-1)*G.gap;if(G.tr[0].L>D0+1e-6)return false;const t=at(G,D0);if(t.off||!t.s)return false;G.rv=D0<.5?G.rv+1:0;
            const T=[G.tr[G.tr.length-1],...G.tr.filter(p=>p.L>D0&&p.L<G.L).reverse(),t];G.tr=T.map(p=>({...p,d:-p.d,L:G.L-p.L}));G.L=G.L-D0;G.m.reverse();
            const w=G.m[0],q=pos(t.s,t.u,[0,0,0]);Object.assign(w,{s:t.s,u:t.u,d:-t.d,x:t.x,y:t.y,z:t.z,ox:t.x-q[0],oz:t.z-q[2],ovx:0,ovz:0,hs:[],yb:undefined,gb:null,xw:false,st:0,pz:0,m:'net',qo:.035});return true},
          /* the others in the line, on the trail behind the leader, each facing along the trail */
          fol=(G,dt)=>{const L=G.m[0];G.id=L.xw&&!(L.st>0)?0:G.id+dt;for(let k=1;k<G.m.length;k++){const w=G.m[k];w.g.visible=L.g.visible;w.m=L.m==='off'?'off':'net';if(!w.g.visible)continue;
            const p=at(G,G.L-k*G.gap),b=at(G,p.L+G.gap),a=at(G,p.L-G.gap),st=Math.hypot(p.x-w.x,p.z-w.z);Object.assign(w,{x:p.x,y:p.y,z:p.z,s:p.s,u:p.u,d:p.d,xw:false,st:L.st});
            /* (it faces along the trail from the one behind to the one ahead: round a bend it faces halfway, and where the trail doubles back a little, at a kerb, not back at the one ahead) */if(Math.hypot(b.x-a.x,b.z-a.z)>.02){let dy=Math.atan2(b.x-a.x,b.z-a.z)-w.yaw;dy=Math.atan2(Math.sin(dy),Math.cos(dy));w.yaw+=Math.sign(dy)*Math.min(Math.abs(dy),.006*dt)}
            w.ph+=st/(.03*w.sc);w.cv=dt?st/dt:0;pose(w,dt)}},
          //v4>
          //<v2
          /* the way home: the walks from node n to the house's front door, fewest first (pavements and crossings only), not back along ex if there is another way */
          route=(n,h,ex)=>{const pr=new Map([[n,null]]),q=[n];for(let k=0;k<q.length;k++){const m=q[k];if(m===h.B){const r=[h];for(let x=m;pr.get(x);x=pr.get(x)[0])r.unshift(pr.get(x)[1]);return r}
            for(const s of m.e){if(s.k!=='p'&&s.k!=='x'||s===ex&&m===n)continue;const o=s.A===m?s.B:s.A;if(!pr.has(o)){pr.set(o,[m,s]);q.push(o)}}}return null},
          //v2>
          /* at a walk's end: on along another (a crossing every other time, and always where only a crossing goes on), or null for a dead end */
          /* de: the pavement e, from node n, runs on (straight on through middle nodes) only to a dead end */
          de=(e,n)=>{for(let k=0;k<64&&e;k++){const t=e.A===n?e.B:e.A;if(!t||t.kd!=='mid')return !!t&&t.kd==='end';n=t;e=t.e.find(x=>x!==e&&x.k==='p')}return false},
          next=(w,n)=>{
            //<v2
            /* (the way home is never back the way it came, unless it came up a dead end: else it walks on and looks again at the next corner) */if(w.home&&w.out<=0&&!w.rt)w.rt=route(n,w.home,w.s)||(n.e.some(e=>e!==w.s&&e.k!=='d'&&e!==w.home)?null:route(n,w.home));if(w.rt){const s=w.rt[0];if(n.e.includes(s)){w.rt.shift();if(!w.rt.length)w.rt=null;return s}w.rt=null}
            //v2>
            const ok=(s,n)=>s.k!=='d'/*<v4*/&&!(w.G&&s.k==='l')/*v4>*//*<v3*/&&(!w.wide||(s.k==='p'?s.wr||n.kd==='mid':s.wd))/*v3>*/,o0=n.e.filter(s=>s!==w.s&&ok(s,n));
            /* never back over the crossing it came over (in the last 20 s), nor over a crossing to a kerb with no way on for it but a pavement that only ends (de): unless there is no other way; one with a hat or a parasol with no wide way on takes a narrow pavement rather than turn back */
            let o=o0.filter(s=>!(s===w.lxs&&w.lxc>0)&&(s.k!=='x'||(f=>f.e.some(e=>e!==s&&e.k!=='x'&&ok(e,f)&&!de(e,f)))(s.A===n?s.B:s.A)));if(!o.length)o=o0;/*<v3*/if(!o.length&&w.wide)o=n.e.filter(s=>s!==w.s&&s.k==='p');/*v3>*/if(!o.length)return null;
            const x=o.filter(s=>s.k==='x');
            const p0=o.filter(s=>s.k!=='x'/*<v2*/&&(s.k!=='l'||!w.home&&R()<.4)/*v2>*/),
              /* (a pavement with two on it already is passed over if there is another) */busy=s=>P.filter(q=>q!==w&&q.s===s&&q.g.visible).length,p=p0.some(s=>busy(s)<2)?p0.filter(s=>busy(s)<2):p0;
            if(x.length&&(!p.length||R()<.5))return x[Math.floor(R()*x.length)];
            return p.length?p[Math.floor(R()*p.length)]:null},
          //<v2
          /* in a landmark's grounds: on to a spot a straight walk reaches (up to six tries; in spring most go to one of its cherries first), else back the way it came;
             at the entrance, back down the footpath. Under a cherry one stops longer and looks up at it */
          stroll=w=>{if(!w.bk&&w.nt-->0){const a=w.lot/*<v3*/,m=a.W(0,0),ck=CK.filter(c=>Math.hypot(c[0]-m[0],c[1]-m[1])<a.S*.6)/*v3>*/;for(let k=0;k<6;k++){let g=a.W((R()-.5)*(a.S-.3),(R()-.5)*(a.S-.3));
              /*<v3*/if(k<3&&ck.length&&R()<.8){const c=ck[Math.floor(R()*ck.length)],e=Math.atan2(m[0]-c[0],m[1]-c[1])+(R()-.5)*1.6;g=[c[0]+.18*Math.sin(e),c[1]+.18*Math.cos(e)]}/*v3>*/const s=walk([w.x,w.z],g,w.y,null,undefined/*<v3*/,w.wide?.05:RW,w.wide?.25:HD/*v3>*/);
              if(s&&s.len>.1){s.p=[w.x,w.z];s.q=[s.f[s.K*3-3],s.f[s.K*3-1]];w.ox=w.oz=w.ovx=w.ovz=0;w.stk.push(s);w.s=s;w.d=1;w.u=0;w.pz=800+R()*1700;
                /*<v3*/const c=CK.find(c=>Math.hypot(c[0]-w.x,c[1]-w.z)<.3);if(c){w.pz=2500+R()*2500;w.lk=Math.atan2(c[0]-w.x,c[1]-w.z)}/*v3>*/return}}}
            w.bk=true;if(w.d>0&&w.s.k!=='l'){w.d=-1;return}if(w.s.k!=='l')w.stk.pop();const s=w.stk[w.stk.length-1];if(s){w.s=s;w.d=-1;w.u=s.len}else{w.s=w.lot.s;w.d=-1;w.u=w.s.len;w.m='net'}},
          //v2>
          q=[0,0,0];
        /* the room to step aside at u along s (lo<0<hi; none on a stroll's own walk) */
        //<v4
        /* each line's trail to begin with: where its children stand */
        SCH.forEach(G=>[...G.m].reverse().forEach(w=>tp(G,w)));
        //v4>
        /* [leaving] fading out (v -1) or in (v 1) over 0.8 s, as it walks: its own copies of its materials, see-through for the while (and its shadow with it); faded out, it is away a while (3-12 s) */
        const fade=(w,v)=>{if(!w.fm){w.fm=[];w.g.traverse(o=>{if(o.isMesh){w.fm.push([o,o.material]);o.material=o.material.clone();o.material.transparent=true}})}w.fv=v;w.fa=v>0?0:w.fa??1},
          fd=(w,dt)=>{w.fa=Math.max(0,Math.min(1,w.fa+w.fv*dt/800));for(const [o] of w.fm)o.material.opacity=w.fa;
            if(w.fa===0||w.fa===1){for(const [o,m] of w.fm){o.material.dispose();o.material=m}w.fm=null;w.fv=0;if(!w.fa){w.m='gone';w.xw=false;w.sq=null;w.g.visible=false;w.tin=3000+R()*9000;w.fa=1}}},
          /* in the middle of a pavement (over 10 cm from a corner, a junction or an end) */
          mb=w=>{const s=w.s;return !!s.A&&!(s.A.kd!=='mid'&&w.u<.1||s.B.kd!=='mid'&&s.len-w.u<.1)},
          /* near a crossing: within 30 cm of its line, kerb to kerb (half as much again as a crossing's width: its zebra, its kerbs' waiting room and a few steps on) */
          XW=WS.filter(s=>s.k==='x'),xn=(x,z)=>XW.some(s=>{const ax=s.p[0],az=s.p[1],bx=s.q[0]-ax,bz=s.q[1]-az,t=Math.max(0,Math.min(1,((x-ax)*bx+(z-az)*bz)/(bx*bx+bz*bz)));return Math.hypot(x-ax-bx*t,z-az-bz*t)<.3}),
          /* at a crossing: on it, or on a pavement within 15 cm of a node with one (its kerb's waiting room): there nobody turns back, it waits its turn */
          kz=w=>{const s=w.s;return s.k==='x'||!!s.A&&(w.u<.15&&s.A.e.some(e=>e.k==='x')||s.len-w.u<.15&&s.B.e.some(e=>e.k==='x'))}/*<v2*/,DR=WS.filter(s=>s.k==='d')/*v2>*/;
        /* (on a crossing the kerb's own line, where the level changes, has none of its own: there it is the room just either side of it, so one keeps to its lane over it and two going opposite ways pass there) */
        const room2=(s,u)=>{if(!s.lo)return [0,0];const k=Math.max(0,Math.min(s.K-1,Math.round(u/s.len*(s.K-1))));if(s.k!=='x'||s.lo[k]||s.hi[k])return [s.lo[k],s.hi[k]];
          let lo=0,hi=0;for(let j=Math.max(0,k-3);j<=Math.min(s.K-1,k+3);j++){lo=Math.min(lo,s.lo[j]);hi=Math.max(hi,s.hi[j])}return [lo,hi]},
          /* a spot behind (against d, at least 12 cm back, at most 1.6 m) where two fit side by side (each steps up to 6 cm aside, 8 cm between them; at most 3 m back), on this walk or back
             along the pavements it came by (hs: the last ones, with the way it went): the way back, [{s,d,u}] with u the spot on the last (null: on through it) */
          wide=w=>{let s=w.s,d=w.d,u0=w.u,dist=0;const path=[];
            for(let j=0;j<=w.hs.length;j++){const K=s.K,k0=Math.round(u0/s.len*(K-1));
              for(let k=k0;k>=0&&k<K;k-=d){const b=dist+Math.abs(k-k0)*s.len/(K-1);if(b>3)return null;if(b>=.12&&Math.min(-s.lo[k],.06)+Math.min(s.hi[k],.06)>=.079){path.push({s,d,u:k/(K-1)*s.len});return path}}
              path.push({s,d,u:null});dist+=d>0?u0:s.len-u0;const h=w.hs[w.hs.length-1-j];if(!h||h.s.k!=='p')return null;s=h.s;d=h.d;u0=d>0?s.len:0}return null};
        /* who gives way, face to face: never one on a crossing (it has to be over by red); else the shorter line (one does not turn a line round); else the first */
        /* line: w and the walkers close behind it one after another going its way (up to 20 cm apart, the schoolchildren only with one of theirs) */
        const line=w=>{const l=[w];for(let k=0;k<l.length;k++){const a=l[k],hx=Math.sin(a.yaw),hz=Math.cos(a.yaw);for(const o of P){if(l.includes(o)||!o.g.visible||o.m!=='net'/*<v4*/||!o.G!==!w.G/*v4>*/)continue;const dx=o.x-a.x,dz=o.z-a.z,ah=dx*hx+dz*hz;
            if(ah<0&&ah>-.2&&Math.abs(dx*hz-dz*hx)<.12&&Math.sin(o.yaw)*hx+Math.cos(o.yaw)*hz>.5)l.push(o)}}return l},
          gw=(w,o)=>{if((w.s.k==='x')!==(o.s.k==='x'))return o.s.k==='x';if(!(w.lxc>0)!==!(o.lxc>0))return o.lxc>0;const a=/*<v4*/w.G?w.G.m.length:/*v4>*/line(w).length,b=/*<v4*/o.G?o.G.m.length:/*v4>*/line(o).length;return a!==b?a<b:P.indexOf(w)<P.indexOf(o)},
          /* [yield] (ref. people meeting on a narrow 歩道, or where a 電柱 narrows it) one sees the other coming well before they meet, and where they cannot pass the one who gives way
             waits at a wide spot short of the narrow bit, stood aside and turned a little toward the other, and the other walks by without stopping.
             ki: the sample of s at u; YL: how far ahead one looks (80 cm: about 3 s before two walking at each other meet); way: w's way ahead, along its pavement and on
             straight through middles, in pieces {s,d,u0,u1,t0} (t0: how far ahead the piece starts); onc: how far ahead along it o is, coming the other way (-1: it is not) */
          ki=(s,u)=>Math.max(0,Math.min(s.K-1,Math.round(u/s.len*(s.K-1)))),YL=.8,
          way=w=>{const r=[];let s=w.s,d=w.d,u=w.u,t=0;for(let i=0;i<8;i++){const l=Math.min(d>0?s.len-u:u,YL-t);r.push({s,d,u0:u,u1:u+d*l,t0:t});t+=l;const n=d>0?s.B:s.A;if(t>=YL||!n||n.kd!=='mid')break;
            const x=n.e.find(e=>e!==s&&e.k==='p'&&e.lo);if(!x)break;s=x;d=dOf(x,n);u=d>0?0:x.len}return r},
          onc=(W,o)=>{for(const p of W){if(o.s!==p.s||o.d===p.d)continue;const a=(o.u-p.u0)*p.d;if(a>=0&&a<=Math.abs(p.u1-p.u0))return p.t0+a}return -1},
          /* the room two need side by side to pass each other: their bodies and 6 mm (way B: brushing past, .7 of their bodies); pd: as close as they may come passing (B: .7 only where it is that narrow) */
          nw=(w,o)=>.03*(w.sc+o.sc)/*<nB*/*.7/*nB>*/+.006,
          pd=(w,o)=>.03*(w.sc+o.sc)*(/*<nB*/(([lo,hi])=>hi-lo<.03*(w.sc+o.sc)+.006)(room2(w.s,w.u))?.7:/*nB>*/1)+.006,
          /* w's view of meeting o, t ahead: where the stretch between them too narrow for the two begins (a, from w; null: there is none), and the spot short of it by 3 to 25 cm where w
             would wait (sp {s,u,t,L,sep}): where it can stand aside (L, to its left if there is room, else its right; across its way, to its left) and leave o, coming out of the narrow bit
             along its middle, room to pass (sep); 案C the last such spot (the narrow bit's near end), 案A the widest one (a driveway's mouth, a gateway, the wide side of a post; the same: the later) */
          plan=(w,o,t)=>{const n=nw(w,o),S=[];let a=-1,cn=0;
            for(const p of way(w)){const s=p.s,K=s.K,f=(s.q[0]-s.p[0])*p.d,g=(s.q[1]-s.p[1])*p.d,c=(g*s.nn[0]-f*s.nn[1])/Math.hypot(f,g);
              for(let k=ki(s,p.u0),k1=ki(s,p.u1);;k+=p.d){const tk=p.t0+Math.abs(k/(K-1)*s.len-p.u0);if(tk>t||a>=0)break;const lo=Math.min(s.lo[k]*c,s.hi[k]*c),hi=Math.max(s.lo[k]*c,s.hi[k]*c);
                if(hi-lo<n){a=tk;cn=(lo+hi)/2}else S.push({s,u:k/(K-1)*s.len,t:tk,lo,hi});if(k===k1)break}if(a>=0)break}
            if(a<0)return null;let sp=null;
            for(const q of S){if(q.t>a-.03||q.t<a-.25)continue;const lf=q.hi-cn,rt=cn-q.lo,L=lf>=n+.006?q.hi:rt>=n+.006?q.lo:null;if(L===null)continue;const sep=Math.max(lf,rt);
              /*<nA*/if(sp&&Math.round(sep*200)<Math.round(sp.sep*200))continue;/*nA>*/sp={s:q.s,u:q.u,t:q.t,L,sep}}
            return {a,sp}},
          /* the figure where it stands, its legs and arms swinging with its steps (cv: how far it went this frame) */
          pose=(w,dt)=>{w.amp+=((w.cv>0?.55:0)-w.amp)*Math.min(1,dt/120);const a=w.amp*Math.sin(w.ph),L=.05*w.sc;
            w.legs[0].rotation.x=a;w.legs[1].rotation.x=-a;w.arms[0].rotation.x=-a*.8;/*<v3*/if(!w.g.userData.umb)/*v3>*/w.arms[1].rotation.x=a*.8;
            /* the legs swing up to .55 rad (31 deg) each way at full pace; the body rides low by as much as the swinging legs lift it, so both feet stay on the ground */w.g.position.set(w.x,w.y-L*(1-Math.cos(a)),w.z);w.g.rotation.y=w.yaw+(w.gl||0);/*<v3*/w.g.rotation.x=w.pz>0&&w.lk!==undefined?-.12:0;/*v3>*/};
        let last=0;anim.push(t=>{const dt=last?Math.max(0,Math.min(60,t-last)):0;last=t;const m=t%SC;
          for(const w of P){/*<v4*/if(w.G&&w.G.m[0]!==w)continue;/*v4>*/
            //<v2
            if(w.m==='in'){if((w.tin-=dt)<=0&&room(w.home.p,.12)){w.m='net';w.g.visible=true;w.s=w.home;w.d=1;w.u=0;w.ox=w.oz=w.ovx=w.ovz=0;w.out=12000+R()*18000;/* (one who only went in for a while does not live there) */if(w.dv)w.home=w.dv=null}else continue}if(w.home)w.out-=dt;
            //v2>
            /* out over the island's edge (cut off there, like the cars) and away a while (6-14 s), then back in at a way in, when there is room there
               (a schoolchild after the first of its line, at the same one) */
            if(w.m==='off'){if((w.tin-=dt)>0)continue;const en=EX[Math.floor(R()*EX.length)];if(!en||!room([en.x,0,en.z],.15))continue;
              w.en=en;w.m='enter';w.eu=.14;w.g.visible=true;w.yaw=Math.atan2(-en.out[0],-en.out[1]);/*<v4*/if(w.G){const G=w.G;G.tr=[];G.L=0;for(let k=G.m.length-1;k>=0;k--){const e=.14+k*G.gap;tp(G,{x:en.x+en.out[0]*e,y:en.y,z:en.z+en.out[1]*e,s:en.e[0],u:0,d:1,m:'enter'})}}/*v4>*/}
            /* [leaving] fading; away, then back: in at a door (as one who lives there) or fading in a few steps along a pavement from a corner, where there is room and no crossing near */
            if(w.fv)fd(w,dt);if(w.lxc>0)w.lxc-=dt;
            if(w.m==='gone'){if((w.tin-=dt)>0)continue;/*<v2*/if(DR.length&&R()<.5){w.home=DR[Math.floor(R()*DR.length)];w.dv=1;w.m='in';w.tin=0;w.er=undefined;continue}/*v2>*/
              /* (it fades in a few steps along a pavement from a corner, a plain bend mostly, never near a crossing) */const C2=CN.filter(n=>n.kd==='corner'),CL=C2.length&&R()<.8?C2:CN,n=CL[Math.floor(R()*CL.length)],e=n?n.e.filter(e=>e.k==='p'/*<v3*/&&(!w.wide||e.wr)/*v3>*/):[];if(!e.length)continue;const s=e[Math.floor(R()*e.length)],d=dOf(s,n),a=Math.min(.15,s.len/2),u=d>0?a:s.len-a;pos(s,u,q);if(!room(q,.15)||xn(q[0],q[2]))continue;
              Object.assign(w,{s,d,u,hs:[],xw:false,ox:0,oz:0,ovx:0,ovz:0,st:0,pz:0,yb:undefined,gb:null,sq:null,er:undefined,lv:0,m:'net'});w.x=q[0];w.y=q[1];w.z=q[2];
              w.yaw=Math.atan2((s.q[0]-s.p[0])*w.d,(s.q[1]-s.p[1])*w.d);w.g.visible=true;fade(w,1)}
            /* its errand: 0.5-2.5 min out (set from its number and how many times it has been out, not the town's dice, so the rest of the town goes on as it would have), then it leaves (see [leaving]; one who lives here goes home instead; the schoolchildren go on to school): a few steps past the bend, away from crossings, it fades */
            if(w.sq&&(!w.sq.g.visible||Math.hypot(w.sq.x-w.x,w.sq.z-w.z)>.2))w.sq=null;
            if(w.m==='net'&&!w.G&&!w.home)w.er=(w.er??30000+(P.indexOf(w)*7919+(w.nr=(w.nr||0)+1)*104729)%120000)-dt;
            if(w.lv&&!w.fv&&w.m==='net'&&w.s.k==='p'&&(w.d>0?w.u:w.s.len-w.u)>.12&&!xn(w.x,w.z)){w.lv=0;fade(w,-1)}
            if(w.m==='exit'||w.m==='enter'){const e=w.en,eu=w.eu+(w.m==='exit'?1:-1)*w.v*dt,nx=e.x+e.out[0]*eu,nz=e.z+e.out[1]*eu,
                /* (a step that brings it within 7.5 cm of anyone is not taken: it waits, up to 1.5 s, then goes on through, so one going out and one coming in never stand there for good) */bk=P.some(o=>o!==w&&o.g.visible/*<v4*/&&!(w.G&&(o.G===w.G||w.G.id>3000))/*v4>*/&&Math.hypot(o.x-nx,o.z-nz)<.075&&Math.hypot(o.x-nx,o.z-nz)<Math.hypot(o.x-w.x,o.z-w.z)),st=bk&&!(w.est>1500)?0:w.v*dt;
              w.est=bk?(w.est||0)+dt:0;if(st){w.eu=eu;w.x=nx;w.z=nz/*<v4*/;if(w.G)tp(w.G,w)/*v4>*/}w.y=e.y;w.ph+=st/(.03*w.sc);w.cv=dt?st/dt:0;
              if(w.m==='exit'&&w.eu>.14/*<v4*/+(w.G?(w.G.m.length-1)*w.G.gap:0)/*v4>*/){w.m='off';w.g.visible=false;w.tin=6000+R()*8000;w.en=null}
              else if(w.m==='enter'&&w.eu<=0){const s=e.e[0];w.m='net';w.s=s;w.d=dOf(s,e);w.u=w.d>0?0:s.len;w.hs=[];w.xw=false;w.ox=w.oz=w.ovx=w.ovz=0}
              pose(w,dt);continue}
            //<v4
            /* a line held up a long while (6 s; in the middle of a pavement 8 s; at a crossing, on it or by its kerb, 20 s) turns round */
            if(w.G&&w.G.id>(kz(w)?20000:mb(w)?8000:6000)){w.G.id=0;rev(w.G)}
            //v4>
            let go=dt>0;if(w.pz>0){w.pz-=dt;go=false}/*<v3*/else w.lk=undefined;/*v3>*/const ty=/*<v3*/w.pz>0&&w.lk!==undefined?w.lk:/*v3>*/Math.atan2((w.s.q[0]-w.s.p[0])*w.d,(w.s.q[1]-w.s.p[1])*w.d);/* (stepping aside, it turns a little toward where it goes: half the angle of its sideways pace to its pace on) */const ln=go?.5*Math.atan2((w.ovx||0)*Math.cos(ty)-(w.ovz||0)*Math.sin(ty),w.v):0;let dy=ty+ln-w.yaw;dy=Math.atan2(Math.sin(dy),Math.cos(dy));w.yaw+=Math.sign(dy)*Math.min(Math.abs(dy),.006*dt);if(Math.abs(dy-ln)>1.2)go=false;
            /* keep left: someone coming the other way, or one behind who is quicker, and both step to their left (up to 6 cm, as far as there is room); a slower one ahead is passed on its right
               (each keeps to its side until the other is 12 cm past) */
            const hx=Math.sin(w.yaw),hz=Math.cos(w.yaw);let lg=0;
            for(const o of P){if(o===w||!o.g.visible/*<v4*/||w.G&&o.G===w.G/*v4>*/)continue;const dx=o.x-w.x,dz=o.z-w.z;if(Math.abs(dx*hz-dz*hx)>.12||Math.hypot(dx,dz)>.5)continue;const ah=dx*hx+dz*hz,co=Math.sin(o.yaw)*hx+Math.cos(o.yaw)*hz;
              if(ah>-.12&&co<-.3||co>.5&&ah<.12&&ah>-.3&&o.v>w.v*1.05)lg=1;else if(co>.5&&ah>-.12&&ah<.3&&o.cv<w.v*dt*.95&&!lg)lg=-1;
              /* and one standing across the way just ahead (waiting at a crossing's kerb, looking up at a cherry) is walked round on the side away from it */else if(!lg&&o.cv===0&&co>=-.3&&co<=.5&&ah>0&&ah<.3)lg=dx*hz-dz*hx>0?-1:1}
            /* a reason to step aside holds 0.9 s after it last held, and the other side is taken only after 0.6 s with none (so it does not flicker from side to side as others come by) */
            if(lg&&(lg===w.lg||!(w.lgt>300))){w.lg=lg;w.lgt=900}else if(w.lgt>0){w.lgt-=dt;lg=w.lgt>0?w.lg:0}
            /* (none on a walk without measured room, a stroll's own: it keeps to the line checked clear) */if(!w.s.lo)lg=0;
            /* [yield] who gives way, decided once and early: the nearest one coming the other way along its pavement (and on through middles) within 80 cm with a stretch between them too
               narrow for the two: never a line of schoolchildren (one alone gives way to it); one with a spot to wait at short of the narrow bit rather than one with none (one in it already);
               else 案C the one that would get to the narrow bit later, 案A the one with the wider spot (the same: the later); the same again: the higher number. One giving way with no spot
               short of it backs off at once to a wider spot behind it (as when two meet face to face, but before they do). The one giving way (yf: to whom; ys: its spot; yw: how long it
               has stood) walks on to its spot, stops there stood aside and waits until the other (all of a line) has gone by it, or 8 s; yp: the one waiting for w, which w walks by */
            let yp=null;{const wl=Math.hypot(w.s.q[0]-w.s.p[0],w.s.q[1]-w.s.p[1]),wx=(w.s.q[0]-w.s.p[0])*w.d/wl,wz=(w.s.q[1]-w.s.p[1])*w.d/wl;
              if(w.yf){const o=w.yf;if(w.s.k!=='p'||!o.g.visible||o.m!=='net'||w.yw>8000||!(/*<v4*/o.G?o.G.m:/*v4>*/[o]).some(c=>{const pr=(c.x-w.x)*wx+(c.z-w.z)*wz;return pr>-.05&&pr<YL+.2&&Math.sin(c.yaw)*wx+Math.cos(c.yaw)*wz<-.3}))w.yf=w.ys=null;else if(!(w.cv>0))w.yw+=dt}
              if(!w.yf&&!w.sq&&w.m==='net'&&w.s.k==='p'&&w.s.lo){const Wy=way(w),Cs=[];for(const o of P){if(o===w||!o.g.visible||o.m!=='net'/*<v4*/||o.G&&o.G.m[0]!==o||w.G&&o.G===w.G/*v4>*/)continue;const t=onc(Wy,o);if(t>=0)Cs.push([t,o])}
                Cs.sort((p,q)=>p[0]-q[0]);
                for(const [t,o] of Cs){if(o.yf===w){yp=o;break}if(o.yf/*<v4*/||w.G&&o.G/*v4>*/)continue;const pw=plan(w,o,t);if(!pw)continue;const po=plan(o,w,t),
                    me=/*<v4*/!w.G&&(!!o.G||/*v4>*/!po||(!pw.sp!==!po.sp?!!pw.sp:/*<nA*/pw.sp&&Math.round(pw.sp.sep*200)!==Math.round(po.sp.sep*200)?pw.sp.sep>po.sp.sep:/*nA>*/Math.abs(pw.a-po.a)>.01?pw.a>po.a:P.indexOf(w)>P.indexOf(o))/*<v4*/)/*v4>*/;
                  if(me){if(pw.sp){w.yf=o;w.ys=pw.sp;w.yw=0}else if(w.yb===undefined&&!(w.gb&&w.gb.length)&&!kz(w)&&line(w).length===1){const y=wide(w);w.st=0;w.d=-w.d;if(y){w.yb=y[0].u??undefined;w.gb=y.slice(1)}else w.hs=[]}}break}}}
            /* on a crossing, and waiting at its kerb: in its lane (qo), on its own left half of the zebra; so a waiting group stands abreast, sets out together, and meets the other way's on the other half */
            /* the step aside eases in and out: its sideways pace rises over 0.3 s to at most half its pace on (7-9 cm/s) and falls again to stop where it aims, never a snap;
               squeezing past someone it aims 7 cm aside (standing aside for another, 8 cm) (from one going its way, to the side away from it, so two side by side part rather than both stepping the same way; else to its left), else it aims (to the left of the walk's way) within the room there and 12 cm on (on along any pavement going on its way from the walk's end too),
               so the room's edge does not stop it short */
            const ox0=w.ox,oz0=w.oz;let vin=1;{const s=w.s,ta=Math.atan2((s.q[0]-s.p[0])*w.d,(s.q[1]-s.p[1])*w.d),lx=Math.cos(ta),lz=-Math.sin(ta);const o=w.sq,pl=o&&(w.yd>0||Math.sin(o.yaw)*hx+Math.cos(o.yaw)*hz>.3)?(o.x-w.x)*lx+(o.z-w.z)*lz:0;let L=o?(pl?(pl>0?-1:1)*(w.yd>0?.08:.07):lg<0?-.07:.07):w.yf?w.ys.L:yp?Math.sign(yp.ys.L)*.06:s.k==='x'?w.qo:lg*.06;
              if(s.lo&&s.nn){let a=-1,b=1;const bd=(e,u0,u1)=>{const c=lx*e.nn[0]+lz*e.nn[1],k=v=>Math.max(0,Math.min(e.K-1,Math.round(v/e.len*(e.K-1))));for(let i=Math.min(k(u0),k(u1));i<=Math.max(k(u0),k(u1));i++){if(e.k==='x'&&!e.lo[i]&&!e.hi[i])continue;const p=e.lo[i]*c,q=e.hi[i]*c;a=Math.max(a,Math.min(p,q));b=Math.min(b,Math.max(p,q))}};
                /* (one giving way: the room where it is, not the narrow bit ahead) */bd(s,w.u,w.u+(w.yf?0:w.d*.12));const r=w.d>0?s.len-w.u:w.u,n=w.d>0?s.B:s.A;
                if(r<.12&&n&&!w.yf)for(const e of n.e)if(e!==s&&e.k==='p'&&e.lo&&e.nn&&Math.abs(lx*e.nn[0]+lz*e.nn[1])>.9){const f=e.A===n;bd(e,f?0:e.len,f?.12-r:e.len-.12+r)}
                if(a>b){a=-1;b=1;bd(s,w.u,w.u)}L=Math.max(a,Math.min(b,L));
                /* [yield] (stood further aside than there is room just ahead, as one that has waited aside: it steps back in before it walks on, slowing to a stop 2 cm out) */const cu=w.ox*lx+w.oz*lz;vin=Math.max(0,1-Math.max(0,cu-b,a-cu)/.02)}
              /* (pausing, it stays where it is beside the way too: it is drawn there, and would jump aside when it goes on) */if(w.pz>0)L=w.ox*lx+w.oz*lz;
              const VM=.55*w.v,AM=VM/300,tx=lx*L,tz=lz*L,ex=tx-w.ox,ez=tz-w.oz,el=Math.hypot(ex,ez);let vx=w.ovx||0,vz=w.ovz||0;
              if(el>0){const vd=Math.min(VM,Math.sqrt(2*AM*el)),dx=ex/el*vd-vx,dz=ez/el*vd-vz,dl=Math.hypot(dx,dz),ac=Math.min(dl,AM*dt);if(dl>0){vx+=dx/dl*ac;vz+=dz/dl*ac}}
              if((vx*ex+vz*ez)*dt>=el*el||el<3e-4&&Math.hypot(vx,vz)<AM*33){w.ox=tx;w.oz=tz;vx=vz=0}else{w.ox+=vx*dt;w.oz+=vz*dt}w.ovx=vx;w.ovz=vz}
            /* on a crossing: its pace, and quicker (up to 1.2 times, about a jog) if the light is about to change, so it is over by red (never slower: at the far kerb with the light about to change it stood still) */
            let xf=1;if(w.s.k==='x'){const g=sig(w.s.ax,m),nd=((w.d>0?w.s.len-w.u:w.u)/*<v4*/+(w.G?(w.G.m.length-1)*w.G.gap:0)/*v4>*/)/(w.v*XV);xf=XV*(g.ped==='g'||nd<g.left-300?1:Math.min(1.2,Math.max(1,nd/Math.max(300,g.left-300))))}
            /* at a crossing's kerb it waits, 3 cm on (still on the pavement, off the corner for others), until it may set out */
            if(w.xw&&xOK(w.s,t,w))w.xw=false;
            /* one that set out but is still on the kerb (held up there) waits again if it may no longer set out */
            else if(!w.xw&&w.s.k==='x'&&(w.d>0?w.u:w.s.len-w.u)<.04&&!xOK(w.s,t,w))w.xw=true;
            /* following someone going its way, straight ahead: it keeps a gap of 9-14 cm (1-1.5 m at full size; the children's a quarter less), slowing to their pace or stopping, unless it gets past (not on a crossing: there it keeps up) */
            let vf=1;if(w.s.k!=='x')for(const o of P){if(o===w||!o.g.visible||w.sq===o)continue;const dx=o.x-w.x,dz=o.z-w.z,ah=dx*hx+dz*hz,sd=Math.abs(dx*hz-dz*hx);/* (one more beside than ahead is not followed: two side by side would each wait for the other for good) */if(ah<=0||ah>.15||sd>.07||ah<sd/2||Math.sin(o.yaw)*hx+Math.cos(o.yaw)*hz<.5)continue;
              const k=(w.sc+o.sc)/1.6;vf=Math.min(vf,Math.max(0,Math.min(1,(ah-.09*k)/(.05*k))))}
            /* one coming at it (not going its way) whose line is closer to its own than they may pass (pd), not yet stepped aside from: it slows early, from 24 cm to under a third of its pace at 9 cm, while the two step aside (then, if still in the way, the two stop and squeeze by as above);
               and its pace eases up and down (none to full in 0.3 s), so it never jolts to a stop or off */
            let va=1;for(const o of P){if(o===w||!o.g.visible/*<v4*/||w.G&&o.G===w.G/*v4>*/)continue;const dx=o.x-w.x,dz=o.z-w.z,ah=dx*hx+dz*hz;if(ah<=0||ah>.3||Math.sin(o.yaw)*hx+Math.cos(o.yaw)*hz>.5||Math.abs(dx*hz-dz*hx)>pd(w,o))continue;va=Math.min(va,Math.max(.3,Math.min(1,.3+.7*(ah-.09)/.15)))}
            /* [yield] the one giving way eases to a stop at its spot (slowing over its last 6 cm, as one braking evenly) */
            if(w.yf){let r=0;for(const p of way(w))if(p.s===w.ys.s){r=Math.max(0,p.t0+(w.ys.u-p.u0)*p.d);break}va=Math.min(va,Math.sqrt(Math.max(0,Math.min(1,(r-.002)/.06))))}
            /* [considerate] two whose ways cross (round a corner, at a kerb, over a crossing; not one coming straight at it, kept to the left above, nor one going its way) look 1.5 s ahead:
               where they would come within their bodies and 2 cm of each other, the one that would get there later eases off (to a stop 0.3 s short) and lets the other by first,
               glancing at it; one standing still is gone round as above, and one out on a crossing keeps going (the others wait for it) */
            let gz=null;if(!(w.s.k==='x'&&!w.xw&&(w.d>0?w.u:w.s.len-w.u)>.06)){const sw=w.v*(w.vk??1);for(const o of P){if(o===w||!o.g.visible||!(o.cv>0)/*<v4*/||w.G&&o.G===w.G/*v4>*/)continue;const rx=o.x-w.x,rz=o.z-w.z,co=Math.sin(o.yaw)*hx+Math.cos(o.yaw)*hz;if(rx*rx+rz*rz>.16||co<-.7||co>.7)continue;
              const vox=Math.sin(o.yaw)*o.cv,voz=Math.cos(o.yaw)*o.cv,dvx=vox-hx*sw,dvz=voz-hz*sw,d2=dvx*dvx+dvz*dvz;if(d2<1e-12)continue;const tc=Math.min(1500,-(rx*dvx+rz*dvz)/d2);if(tc<=0||Math.hypot(rx+dvx*tc,rz+dvz*tc)>=.03*(w.sc+o.sc)+.02)continue;
              const cx=(hx*sw*tc+rx+vox*tc)/2,cz=(hz*sw*tc+rz+voz*tc)/2,tw=Math.hypot(cx,cz)/Math.max(sw,1e-6),to=Math.hypot(cx-rx,cz-rz)/o.cv;
              if(to<tw-150||Math.abs(to-tw)<=150&&P.indexOf(o)<P.indexOf(w)){va=Math.min(va,Math.max(0,Math.min(1,(tw-300)/900)));gz=o}}}
            /* [yield] one waiting for another to come by turns toward it as it comes (within 50 cm; its back to the wall or the kerb), and two passing close (their lines within 8 cm,
               13 cm apart) turn a little toward each other, a shoulder first */
            if(!gz){if(w.yf&&Math.hypot(w.yf.x-w.x,w.yf.z-w.z)<.5)gz=w.yf;else for(const o of P){if(o===w||!o.g.visible||Math.sin(o.yaw)*hx+Math.cos(o.yaw)*hz>-.3)continue;const dx=o.x-w.x,dz=o.z-w.z;
              if(Math.hypot(dx,dz)<.13&&Math.abs(dx*hz-dz*hx)<.08&&dx*hx+dz*hz>-.03){gz=o;break}}}
            /* (the glance: its body turns toward the one it lets by, at most 0.4 rad (waiting for one to come by, 0.7), easing in and out at 1 rad a second) */{let ga=0;if(gz){const gm=gz===w.yf?.7:.4;ga=Math.atan2(gz.x-w.x,gz.z-w.z)-w.yaw;ga=Math.max(-gm,Math.min(gm,Math.atan2(Math.sin(ga),Math.cos(ga))))}w.gl=(w.gl||0)+Math.max(-dt/1000,Math.min(dt/1000,ga-(w.gl||0)))}
            const vt=Math.min(vf,va,vin);w.vk=(w.vk??1)+Math.max(-dt/300,Math.min(dt/300,vt-(w.vk??1)));
            let u=w.u+w.d*w.v*xf*w.vk*(w.yd>0?0:1)*dt;if(w.xw&&(w.d>0?u:w.s.len-u)>.03){u=w.d>0?.03:w.s.len-.03;if(Math.abs(u-w.u)<1e-6)go=false}
            /* backing off to a wider spot: there, it turns to face the way it was going and waits a moment, to one side */
            if(w.yb!==undefined&&(w.yb-w.u)*(w.yb-u)<=0){u=w.yb;w.yb=undefined;w.gb=null;w.d=-w.d;w.pz=1200}
            /* backing off past a walk's end: on back along the one before */
            if(go&&w.gb&&w.gb.length&&(u<0||u>w.s.len)){const h=w.gb.shift();w.hs.pop();w.s=h.s;w.d=-h.d;u=w.u=h.d>0?h.s.len:0;if(h.u!==null)w.yb=h.u}
            if(go&&(u<0||u>w.s.len)){let n=u<0?w.s.A:w.s.B;go=false;
              /* at a way out: on out over the edge */if(n?.out/*<v2*/&&!w.home/*v2>*/){w.m='exit';w.en=n;w.eu=0;w.xw=false;w.yaw=Math.atan2(n.out[0],n.out[1]);continue}
              //<v2
              if(w.s.k==='d'&&n===w.s.A){/* (one going in for a while, its errand done, or one turned back on a door's path) */if(!w.home||w.dv){w.home=w.s;w.dv=1;w.er=undefined}w.m='in';w.g.visible=false;w.tin=4000+R()*8000;w.rt=null;continue}
              if(w.m==='lot'||w.s.k==='l'&&n===w.s.B){if(w.m!=='lot'){w.m='lot';w.lot=w.s.lot;w.lot.s=w.s;w.stk=[];w.nt=2+Math.floor(R()*3);w.bk=false}stroll(w);n=null}
              if(n){
              //v2>
              /* [leaving] its errand done: at a door it goes in; round a plain bend (or, a minute later still, a junction) it walks on a few steps and fades away there, never near a crossing */
              if(w.er<=0&&!w.fv){/*<v2*/const dr=n.e.find(e=>e.k==='d'&&e.B===n);if(dr&&R()<.4){Object.assign(w,{s:dr,d:-1,u:dr.len,home:dr,dv:1,hs:[],xw:false,yb:undefined,gb:null,lv:0});continue}/*v2>*/if(n.kd==='corner'||n.kd==='junc'&&w.er<-60000)w.lv=1}
              const s=next(w,n);{w.yb=undefined;w.gb=null;if(s===null){/*<v4*/if(w.G)rev(w.G);else/*v4>*/{w.d=-w.d;w.hs=[]}}else{w.hs.push({s:w.s,d:w.d});if(w.hs.length>6)w.hs.shift();if(w.s.k==='x'){w.lxs=w.s;w.lxc=20000}w.s=s;w.xw=s.k==='x';if(w.xw)w.qo=lane(w,s,dOf(s,n));w.d=dOf(s,n);/* it starts the new walk as far along it as it already stands (so as not to step back toward anyone behind) */const e=w.d*((w.x-n.x)*(s.q[0]-s.p[0])+(w.z-n.z)*(s.q[1]-s.p[1]))/s.len,a=Math.max(0,Math.min(.06,e));w.u=w.d>0?a:s.len-a}}
              /*<v2*/}/*v2>*/}
            //<v3
            /* under a cherry in blossom: most stop to look up at it */
            if(go&&w.s.ck/*<v4*/&&!w.G/*v4>*/)for(const c of w.s.ck)if(w.ckd!==c&&(c.u-w.u)*(c.u-u)<=0){w.ckd=c;if(R()<.7){go=false;w.pz=2500+R()*2500;w.lk=Math.atan2(c.x-w.x,c.z-w.z)}}
            //v3>
            /* the step aside, kept within the room there (and any of it along the way, left from a turn, fades) */
            const cl=(ox,oz)=>{const s=w.s,[lo,hi]=room2(s,go?u:w.u),nx=s.nn?s.nn[0]:0,nz=s.nn?s.nn[1]:0,l=ox*nx+oz*nz,lc=Math.max(lo,Math.min(hi,l)),ax=ox-nx*l,az=oz-nz*l,f=1-Math.min(1,dt/300);
              /* (held at the room's edge, it stops going that way) */if(lc!==l){const vn=w.ovx*nx+w.ovz*nz;w.ovx-=vn*nx;w.ovz-=vn*nz}return [nx*lc+ax*f,nz*lc+az*f]};[w.ox,w.oz]=cl(w.ox,w.oz);
            w.cv=0;
            if(go||dt>0&&w.pz<=0){pos(w.s,go?u:w.u,q);const bx=q[0],bz=q[2];q[0]+=w.ox;q[2]+=w.oz;/* nobody walks into anyone: a step that brings it closer than 7.5 cm to someone ahead of it (6.6 cm to one beside it, to one behind as close as their bodies), or (on a crossing) any part of a car within 5 cm, is not taken (a car stays stopped while anyone is on the crossing before it: after 2 s it goes on) */
              const fx=(w.s.q[0]-w.s.p[0])*w.d,fz=(w.s.q[1]-w.s.p[1])*w.d,near=(x,z)=>P.find(o=>{if(o===w||!o.g.visible)return false;/*<v4*/if(w.G&&(o.G===w.G||xs(w.G,o)))return false;/*v4>*/const d=Math.hypot(o.x-x,o.z-z);/* (two squeezing past each other, or one past a line of schoolchildren: closer than usual, but never touching: their bodies (3 cm each at full size) and 6 mm) */if(w.sq===o||o.sq===w||o.G&&w.sq&&w.sq.G===o.G)return d<pd(w,o)&&d<Math.hypot(o.x-w.x,o.z-w.z);/* (the other way on the same crossing: shoulder by shoulder) */if(w.s.k==='x'&&o.s===w.s&&o.d!==w.d)return d<.036*(w.sc+o.sc)+.004&&d<Math.hypot(o.x-w.x,o.z-w.z);const ah=(o.x-w.x)*fx+(o.z-w.z)*fz,fl=Math.hypot(fx,fz);/* [yield] (one coming the other way: only where their bodies would meet (pd), or just ahead (7.5 cm) with their lines closer than that: so two whose lines are far enough apart pass shoulder to shoulder without stopping) */if(Math.sin(o.yaw)*fx+Math.cos(o.yaw)*fz<-.3*fl){const n=pd(w,o);return d<Math.hypot(o.x-w.x,o.z-w.z)&&(d<n||ah>0&&d<.075&&Math.abs((o.x-x)*fz-(o.z-z)*fx)/fl<n)}/* (one behind it holds it back only where their bodies would meet: never a step on, away from it) */return d<Math.hypot(o.x-w.x,o.z-w.z)&&(ah>0?d<.075:ah<0?d<.036*(w.sc+o.sc):d<.066)});let bo=near(q[0],q[2]);
              /* a step aside that would bring it nearer someone is not made: it keeps to where it was beside the way and steps on so (blocked either way, it keeps that too, but squeezing past goes on stepping aside) */
              if(bo){const a=cl(ox0,oz0);if(!near(bx+a[0],bz+a[1])){bo=null;q[0]=bx+a[0];q[2]=bz+a[1];[w.ox,w.oz]=a}else if(!w.sq)[w.ox,w.oz]=a}
              const car=w.s.k==='x'&&w.st<2000&&CARS.some(o=>{if(!o.car.visible)return false;const dx=q[0]-o.p.x,dz=q[2]-o.p.z;return Math.abs(dx*o.p.hx+dz*o.p.hz)<.23&&Math.abs(dx*o.p.hz-dz*o.p.hx)<.135});/*<v4*/if(!bo&&!car&&go&&w.G)bo=gB(w.G,q);/*v4>*/
              /* (held up, it keeps to where it was beside the way too, so it does not jump aside when it goes on; squeezing past, it goes on stepping aside) */
              if(bo||car){if(go)w.st+=dt;if(!w.sq){[w.ox,w.oz]=cl(ox0,oz0);w.ovx=w.ovz=0}
                /* held up just short of a dead end (another walk passes close by its end): it turns round there */const nE=w.d>0?w.s.B:w.s.A;if(bo&&go&&w.st>600&&nE&&nE.e.length===1&&!nE.out&&(w.d>0?w.s.len-w.u:w.u)<.1){w.st=0;/*<v4*/if(w.G)rev(w.G);else/*v4>*/{w.d=-w.d;w.hs=[];w.yb=undefined;w.gb=null}}
                /* held up a moment (0.6 s) by one who stands (face to face, or one stopped ahead, one waiting at a kerb, or a schoolchild; on a pavement or a crossing): the two squeeze past each other, each stepped aside as far as there is room
                   (one going its way: each to the side away from the other), as close as 3 cm, instead of standing there */
                const ff=bo&&w.s.k!=='x'&&Math.sin(bo.yaw)*hx+Math.cos(bo.yaw)*hz<-.3,m2=mb(w);if(bo&&w.st>600&&(bo.st>600||bo.cv===0||bo.G)){w.sq=bo;if(!bo.sq)bo.sq=w}
                /* where even so two cannot pass (never on a crossing; by its kerb (kz) only one alone that has not just crossed, and only back to a wider spot from which it goes on again (one that has just crossed never gives way); in the middle of a pavement only after 3 s): the one that gives way (gw) backs off (with others close behind it, they all turn round) to a wider spot behind it, back along the pavements it came by if need be (none within 1.6 m: turns back);
                   held up long (4 s; in the middle of a pavement 6 s; not at a crossing, nor within 20 s of crossing one), turns back; one that turned back in the middle of a pavement leaves at the next corner or door it comes to */
                if(ff&&w.st>(m2?3000:1200)&&bo.st>1200&&w.yb===undefined&&!(w.gb&&w.gb.length)&&gw(w,bo)&&Math.sin(bo.yaw)*hx+Math.cos(bo.yaw)*hz<-.3){const l=line(w);/* (by a crossing, only one alone that has not just crossed backs off, and only to a wider spot; not when any of those behind is at a crossing) */if(kz(w)){const y=l.length===1&&w.s.k==='p'&&!(w.lxc>0)&&wide(w);if(y){w.st=0;w.d=-w.d;w.yb=y[0].u??undefined;w.gb=y.slice(1)}}else if(l.some(kz)){}else /*<v4*/if(w.G){w.st=0;rev(w.G)}else /*v4>*/if(l.length>1){l.forEach(o=>{o.st=0;o.d=-o.d;o.hs=[];o.yb=undefined;o.gb=null;o.xw=false})}else{const y=wide(w);w.st=0;w.d=-w.d;if(y){w.yb=y[0].u??undefined;w.gb=y.slice(1)}else w.hs=[]}}
                if(w.st>(m2?6000:4000)&&!kz(w)&&!(w.lxc>0)){w.st=0;if(m2/*<v4*/&&!w.G/*v4>*/)w.er=0;/*<v2*/if(w.m==='lot'){if(!w.bk){w.nt=0;stroll(w)}}else /*v2>*//*<v4*/if(w.G)rev(w.G);else/*v4>*/{w.d=-w.d;w.hs=[];w.yb=undefined;w.gb=null}}}
              else if(go){w.st=0;const st=Math.hypot(q[0]-w.x,q[2]-w.z);w.u=u;w.ph+=st/(.03*w.sc)/* a step every 9.4 cm at full size, about two a second at its pace */;w.cv=st/dt;w.x=q[0];w.y=q[1];w.z=q[2]/*<v4*/;if(w.G)tp(w.G,w)/*v4>*/}
              else{w.x=q[0];w.z=q[2]}}
            /* the last way out of a knot of walkers, never through them: one that has got no further than 3 cm along its walk for 8 s (at a crossing or within 20 s of crossing one, 6 s; not waiting at a kerb, pausing or waiting aside for one to come by) stands aside, as far as there is room, from the nearest one (not one ahead going its way)
               for 2.5 s (for a line of schoolchildren, until the last of them is by, at most 6 s) and lets it squeeze by; at a crossing (on it or by its kerb), or just over one, it does so again and again, and only after the third time (18 s) turns back if it can (not on the crossing itself);
               elsewhere it turns back at once; one that turns back so leaves at the next bend or door */
            if(w.yd>0){w.yd-=dt;if(w.yd>500&&w.sq&&w.sq.G&&!w.sq.G.m.some(c=>Math.hypot(c.x-w.x,c.z-w.z)<.15))w.yd=500}
            if(!w.xw&&!(w.pz>0)&&!w.yf&&w.s===w.ss&&Math.abs(w.u-w.su)<.03){const kx=kz(w)||w.lxc>0;if((w.sd+=dt)>(kx?6000:8000)){w.sd=0;w.yc=(w.yc||0)+1;let o=null,dm=.2;const yx=Math.sin(w.yaw),yz=Math.cos(w.yaw);for(const q of P)if(q!==w&&q.g.visible/*<v4*/&&!(w.G&&q.G===w.G)/*v4>*/&&!((q.x-w.x)*yx+(q.z-w.z)*yz>0&&Math.sin(q.yaw)*yx+Math.cos(q.yaw)*yz>.3)&&Math.hypot(q.x-w.x,q.z-w.z)<dm){dm=Math.hypot(q.x-w.x,q.z-w.z);o=q}
              if(o&&kx&&(w.yc<3||w.s.k==='x')/*<v4*/&&!w.G/*v4>*/){w.sq=o;if(!o.sq)o.sq=w;w.yd=o.G?6000:2500}else if(w.s.k==='p'/*<v4*/&&!w.G/*v4>*/){w.d=-w.d;w.hs=[];w.yb=undefined;w.gb=null;w.er=0;w.yc=0;w.su=w.u}}}else{w.sd=0;w.yc=0;w.ss=w.s;w.su=w.u}
            pose(w,dt)}/*<v4*/SCH.forEach(G=>fol(G,dt))/*v4>*/});
        /* [walkershadow] each walker's shadow where it now stands */
        {const WI=new THREE.Matrix4();anim.push(()=>{WI.copy(world.matrixWorld).invert();for(const w of P)shUp(w,WI)})}
        /* a car stops for anyone just in front of it, and short of a crossing someone is on: it does not move while its front, or a point 23 cm on, is over the
           crossing's band (12 cm either side of its line, whichever way the car is heading, a turning one too) */
        return {stop:p=>P.some(w=>{if(!w.g.visible)return false;const dx=w.x-p.x,dz=w.z-p.z,al=dx*p.hx+dz*p.hz;if(al>0&&al<.36&&Math.abs(dx*p.hz-dz*p.hx)<.14)return true;if(w.s.k!=='x'||w.xw)return false;
          const s=w.s,ex=(s.q[0]-s.p[0])/s.len,ez=(s.q[1]-s.p[1])/s.len,cx=(s.p[0]+s.q[0])/2,cz=(s.p[1]+s.q[1])/2;
          return [[.19,.09],[.19,-.09],[.42,.09],[.42,-.09],[.42,0]].some(([a,b])=>{const x=p.x+p.hx*a+p.hz*b-cx,z=p.z+p.hz*a-p.hx*b-cz;return Math.abs(x*ex+z*ez)<s.len/2+.02&&Math.abs(z*ex-x*ez)<.12})})}})();
