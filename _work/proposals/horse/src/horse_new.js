        /* [horse] horses after real conformation, seen from the side: a deep chest and a round croup with the flank tucked up between and the back dipping
           behind the withers; legs that taper from forearm and gaskin to slim cannons, the hind leg bent at the hock, dark hooves; the neck rises from the withers
           and the chest to a rounded poll and a long head with ears, a mane along the crest, a forelock and a full tail. Grazing swings the neck down from inside
           the chest and opens the head at the poll inside its own jowl, so neck, head and body stay one piece. Four meshes a horse, coloured per vertex.
           HV: the build (kl legs, kd body depth, kw width, kx length, lt bone, nk neck, hs head, mn mane, tl tail; gn/gh the grazing swing of neck and head) */
        const hLoft=(R,cf,n,e0,e1)=>{/* rings {x,y,z,ry,rz,ax,ay} (ry along (ax,ay), rz along z) → one closed, smooth tube; e0/e1 close its ends at a point; cf(x,y,z,ring,cos) colours each vertex */
          const P=[],C=[],I=[],m=R.length,cl=new THREE.Color(),put=(x,y,z,c)=>{P.push(x,y,z);cl.set(c);C.push(cl.r,cl.g,cl.b)};
          R.forEach(r=>{for(let k=0;k<n;k++){const a=k/n*Math.PI*2,cu=Math.cos(a),x=r.x+r.ax*cu*r.ry,y=r.y+r.ay*cu*r.ry,z=r.z+Math.sin(a)*r.rz;put(x,y,z,cf(x,y,z,r,cu))}});
          for(let i=0;i+1<m;i++)for(let k=0;k<n;k++){const a=i*n+k,b=i*n+(k+1)%n;I.push(a,b,a+n,b,b+n,a+n)}
          [[e0,0],[e1,m-1]].forEach(([e,i])=>{if(!e)return;const v=P.length/3;put(e[0],e[1],R[i].z,cf(e[0],e[1],R[i].z,R[i],1));for(let k=0;k<n;k++){const a=i*n+k,b=i*n+(k+1)%n;i?I.push(v,a,b):I.push(v,b,a)}});
          const G=new THREE.BufferGeometry();G.setAttribute('position',new THREE.Float32BufferAttribute(P,3));G.setAttribute('color',new THREE.Float32BufferAttribute(C,3));G.setIndex(I);G.computeVertexNormals();return G};
        /* points [x,y,ry,rz,colour key] along a path in the side plane (at depth z) → rings square to the path; sub>1 smooths the path (Catmull-Rom) first */
        const hPath=(pts,z,sub=1)=>{let Q=pts;if(sub>1){Q=[];const L=pts.length;for(let i=0;i+1<L;i++){const a=pts[Math.max(0,i-1)],b=pts[i],c=pts[i+1],d=pts[Math.min(L-1,i+2)];
            for(let s=0;s<sub;s++){const t=s/sub,t2=t*t,t3=t2*t;Q.push(b.map((v,j)=>typeof v!=='number'?v:.5*(2*v+(-a[j]+c[j])*t+(2*a[j]-5*v+4*c[j]-d[j])*t2+(-a[j]+3*v-3*c[j]+d[j])*t3)))}}Q.push(pts[L-1])}
          return Q.map((p,i)=>{const a=Q[Math.max(0,i-1)],b=Q[Math.min(Q.length-1,i+1)],tx=b[0]-a[0],ty=b[1]-a[1],l=Math.hypot(tx,ty)||1;return {x:p[0],y:p[1],z,ry:p[2],rz:p[3],ax:-ty/l,ay:tx/l,c:p[4]}})};
        const hM=mat('#ffffff',{vertexColors:true,flatShading:false,roughness:.8}),hMesh=(gr,geos,sh=true)=>{const m=new THREE.Mesh(geos.length>1?BGU.mergeGeometries(geos):geos[0],hM);m.castShadow=sh;gr.add(m);return m};
        const horse=(px,pz,ry,co,ph)=>{const h=new THREE.Group();h.userData.nosnow=1;h.position.set(px,.034,pz);h.rotation.y=ry;g.add(h);
          const V=HV,fy=y=>y<.08?y*V.kl:.08*V.kl+(y-.08)*V.kd,X=x=>x*V.kx;
          /* coat: b body, m mane and tail, l lower legs (bay points), k hoof, s white socks [fore, hind] (heights), f face (1 star, 2 blaze), t tobiano patches (phase) */
          const white='#f2efe8',tob=(x,y,z)=>co.t!=null&&(y<.07*V.kl||Math.sin(x*44+co.t)*.6+Math.sin(x*19-y*30+co.t*1.7)*.35+(y-.115)*10>.4);
          const coat=(x,y,z,lg)=>{if(lg!=null&&y<V.kl*co.s[lg])return white;if(tob(x,y,z))return white;if(lg!=null&&co.l&&y<V.kl*.058)return co.l;return co.b};
          /* barrel: [x, top of the back, belly, half width] from the point of the buttock to the point of the shoulder */
          const TR=[[-.0845,.131,.111,.007],[-.081,.137,.101,.0125],[-.074,.142,.092,.019],[-.064,.145,.086,.0235],[-.05,.145,.084,.025],[-.034,.142,.088,.0245],[-.017,.139,.083,.025],[.002,.139,.078,.027],
                    [.02,.142,.0755,.0275],[.036,.148,.077,.026],[.05,.147,.081,.023],[.062,.139,.087,.019],[.071,.128,.093,.0145],[.077,.118,.098,.009],[.0795,.113,.101,.0045]];
          const bR=hPath(TR.map(([x,t,b,w])=>[X(x),(fy(t)+fy(b))/2,(fy(t)-fy(b))/2,w*V.kw]),0,2).map(r=>({...r,ax:0,ay:1}));
          const bG=[hLoft(bR,(x,y,z)=>coat(x,y,z),12,[X(-.0865),fy(.122)],[X(.081),fy(.108)])];
          /* legs: forearm to knee, cannon, fetlock, pastern, then the hoof (a hard edge at the coronet); the hind leg runs back from the stifle to the hock */
          const FL=[[.047,.114,.015,.009],[.049,.092,.0135,.0088],[.0505,.076,.0108,.008],[.051,.064,.009,.0072],[.0515,.05,.0072,.0066],[.0515,.044,.0057,.0052],[.0515,.022,.0052,.0047],[.052,.015,.0062,.0054],[.054,.0085,.0048,.0046],[.0555,.0062,.0049,.0047]],
                HL=[[-.05,.118,.019,.0115],[-.049,.098,.0175,.0105],[-.05,.084,.014,.009],[-.057,.067,.0105,.0072],[-.0655,.052,.0085,.0062],[-.0655,.044,.0058,.0052],[-.064,.022,.0053,.0047],[-.063,.015,.0062,.0054],[-.061,.0085,.0048,.0046],[-.0595,.0062,.0049,.0047]];
          [[FL,.0125,0],[HL,.0135,1]].forEach(([L,z0,lg])=>{const hx=L[L.length-1][0]+.001,lp=L.map(([x,y,a,b])=>[X(x),fy(y),a*V.lt,b*V.lt]).concat([[X(hx),fy(.0062),.006*V.lt,.0056*V.lt,'k'],[X(hx+.001),-.0005,.0072*V.lt,.0064*V.lt,'k']]);
            [-1,1].forEach(e=>{const R=hPath(lp,e*z0*V.kw);R[R.length-1].ax=1;R[R.length-1].ay=0;R[R.length-2].ax=1;R[R.length-2].ay=0;
              bG.push(hLoft(R,(x,y,z,r)=>r.c?co.k:coat(x,y,z,lg),8,null,[R[R.length-1].x,-.0005]))})});
          const bo=hMesh(h,bG);
          /* the neck pivots at P inside the chest: rings between the crest and the throat line, [crest x,y, throat x,y, half width] */
          const P=[X(.056),fy(.114)],nk=new THREE.Group();nk.position.set(P[0],P[1],0);h.add(nk);
          const NK=[[.046,.133,.066,.1,.017],[.062,.146,.08,.111,.0165],[.074,.159,.093,.125,.0145],[.086,.171,.099,.145,.0125],[.097,.182,.105,.163,.0108],[.104,.188,.109,.175,.0095]],
                nP=([x,y])=>[x-.056,fy(y)-P[1]],J=nP([.106,.181]);
          const nR=NK.map(([tx,ty,bx,by,w],i)=>{const T=nP([tx,ty]),B=nP([bx,by]),cx=(T[0]+B[0])/2,cy=(T[1]+B[1])/2,dx=T[0]-cx,dy=T[1]-cy,l=Math.hypot(dx,dy);
            const s=1+(V.nk-1)*Math.min(1,i/2)/* full thickness from the throat up, slimmer where the base turns inside the chest */;return {x:cx,y:cy,z:0,ry:l*s,rz:w*s,ax:dx/l,ay:dy/l,tx:cx+dx*s,ty:cy+dy*s}});
          const nT=[],nG=[hLoft(nR,(x,y,z)=>coat(x+P[0],y+P[1],z),12,[nR[0].x-nR[0].ay*.008,nR[0].y+nR[0].ax*.008],J)];
          /* the mane along the crest, lying down the off side of the neck (mn: how far down, how thick) */
          {const [mL,mT]=V.mn,L=nR[nR.length-1],mR=nR.slice(1).map((r,i)=>{const d=Math.min(mL/2,r.ry*.8)*(i?1:.4);return {x:r.tx-r.ax*d,y:r.ty-r.ay*d,z:.6*r.rz*Math.sqrt(1-(1-d/r.ry)**2),ry:d+.0012,rz:mT,ax:r.ax,ay:r.ay}});
            mR.push({x:J[0]+.002,y:J[1]+.0105*V.hs,z:.001,ry:.003,rz:mT*.8,ax:L.ax,ay:L.ay});nT.push(hLoft(mR,()=>co.m,6,[nR[1].tx-.004,nR[1].ty-.003],[J[0]+.005,J[1]+.011*V.hs]))}
          /* the mane, ears, eyes, forelock and the ever-swinging tail are thinner than a texel of the town's shadow map: their shadows would flicker on the sand, so they cast none */
          hMesh(nk,nG);hMesh(nk,nT,false);
          /* the head flexes at the poll J: rings [s along the head, w toward the face, half depth, half width]; ears, eyes and forelock with it */
          const hd=new THREE.Group();hd.position.set(J[0],J[1],0);nk.add(hd);const A=-1.01,u=[Math.cos(A),Math.sin(A)],w=[-u[1],u[0]],hs=V.hs,
                at=(s,q)=>[(u[0]*s+w[0]*q)*hs,(u[1]*s+w[1]*q)*hs];
          const HD=[[-.005,-.001,.0098,.0088],[.002,-.002,.0122,.0101],[.009,-.0035,.0134,.0105],[.018,-.003,.0118,.0094],[.029,-.0005,.0094,.008],[.04,0,.0085,.0074],[.048,-.0005,.009,.008],[.054,-.001,.0078,.007]];
          const hR=HD.map(([s,q,a,b])=>{const [x,y]=at(s,q);return {x,y,z:0,ry:a*hs,rz:b*hs,ax:w[0],ay:w[1],s,q,a}});
          const face=(r,cu,z)=>co.f&&cu>.55&&Math.abs(z)<.0045*hs&&r.s>(co.f>1?.004:.008)&&r.s<(co.f>1?.06:.02);
          const hT=[],hG=[hLoft(hR,(x,y,z,r,cu)=>face(r,cu,z)?white:co.b,12,at(-.009,-.001),at(.0585,-.0015))];
          [-1,1].forEach(e=>{/* ears: pricked up and a little forward, splayed */const b0=at(-.002,.0085),d=[-.5*u[0]+.86*w[0],-.5*u[1]+.86*w[1]],L=.014*hs;
            hT.push(hLoft([{x:b0[0],y:b0[1],z:e*.0045*hs,ry:.0034*hs,rz:.0022*hs,ax:-d[1],ay:d[0]},{x:b0[0]+d[0]*L*.55,y:b0[1]+d[1]*L*.55,z:e*.0062*hs,ry:.003*hs,rz:.0016*hs,ax:-d[1],ay:d[0]}],
              ()=>co.b,6,[b0[0]-d[0]*.003,b0[1]-d[1]*.003],[b0[0]+d[0]*L,b0[1]+d[1]*L]));
            /* eyes: on the side of the face behind the cheek's widest point */const r=hR[2],q=.0045*hs,zc=r.rz*Math.sqrt(Math.max(0,1-((q-r.q*hs)/r.ry)**2)),ey=at(.012,.0045);
            const eG=new THREE.SphereGeometry(.0019*hs,8,6);eG.deleteAttribute('uv');eG.translate(ey[0],ey[1],e*(zc-.0009*hs));eG.setAttribute('color',new THREE.Float32BufferAttribute(new Array(eG.attributes.position.count*3).fill(.011),3));hT.push(eG)});
          {/* forelock: a tuft from between the ears down the forehead */const a=at(-.003,.0098),b=at(.009,.0118),c=at(.017,.0104);
            hT.push(hLoft(hPath([[a[0],a[1],.0016,.0034],[b[0],b[1],.0017,.0042],[c[0],c[1],.0012,.0032]].map(([x,y,p,q])=>[x,y,p*V.mn[1]/.0028,q*V.mn[1]/.0028]),0),()=>co.m,6,null,[c[0]+u[0]*.004,c[1]+u[1]*.004]))}
          hMesh(hd,hG);hMesh(hd,hT,false);
          /* the tail: a short dock from the top of the croup, then hair falling past the hocks */
          const tl=new THREE.Group();tl.position.set(X(-.081),fy(.131),0);h.add(tl);const tf=V.tl,TL=[[0,0,.0052,.0048],[-.006,-.002,.0056,.0052],[-.01,-.01,.0064*tf,.0058*tf],[-.013,-.024*V.tn,.0082*tf,.0072*tf],[-.0135,-.042*V.tn,.0095*tf,.0082*tf],[-.012,-.06*V.tn,.0085*tf,.0074*tf],[-.009,-.074*V.tn,.0055*tf,.005*tf],[-.007,-.08*V.tn,.003*tf,.0028*tf]];
          hMesh(tl,[hLoft(hPath(TL,0,2),()=>co.m,8,null,[-.006,-.083*V.tn])],false);
          /* it breathes: the barrel widens a little (never narrower), so the body is not taken for a still roof and the snow lies under it as well */
          anim.push(t=>{const s=1-Math.max(0,Math.sin(t*.0012+ph));nk.rotation.z=-V.gn*s;hd.rotation.z=V.gh*s;tl.rotation.x=Math.sin(t*.004+ph)*.4;bo.scale.z=1.004+.004*Math.sin(t*.0021+ph)});
          /* where the muzzle comes down when it grazes (in the farm's frame): the feed trough goes there */
          const rot=([x,y],a)=>[x*Math.cos(a)-y*Math.sin(a),x*Math.sin(a)+y*Math.cos(a)],q=rot(at(.0585,-.0015),V.gh),m=rot([J[0]+q[0],J[1]+q[1]],-V.gn),mx=P[0]+m[0];
          return {x:px+mx*Math.cos(ry),z:pz-mx*Math.sin(ry),ry}};
        /* the horses eat hay from wooden feed troughs (飼い葉桶) on the sand, as at a petting farm, in the sheep trough's wood and hay: two muzzles that come down close
           share one long trough. Board walls (rim .022, lighter along the top) round a lumpy heap of straw (top under .021) whose edges run into them; the grazing
           swing (gn) stops the muzzle 3 mm above the hay. Boards and hay are one mesh coloured per vertex, so it keeps no snow */
        const feed=M=>{const G=[],used=new Set(),W=.032,Hh=.022,th=.004,C=new THREE.Color(),hR=(i,k)=>{const v=Math.sin(i*91.7+k*247.3)*43758.5453;return v-Math.floor(v)},
            tint=(q,f)=>{const P=q.attributes.position,A=[];for(let i=0;i<P.count;i++){C.set(f(P.getY(i),i));A.push(C.r,C.g,C.b)}q.setAttribute('color',new THREE.Float32BufferAttribute(A,3));return q};
          M.forEach((a,i)=>{if(used.has(i))return;used.add(i);const j=M.findIndex((b,k)=>!used.has(k)&&Math.hypot(b.x-a.x,b.z-a.z)<.13);let c,d,L;
            if(j>=0){used.add(j);const b=M[j],l=Math.hypot(b.x-a.x,b.z-a.z);c=[(a.x+b.x)/2,(a.z+b.z)/2];d=[(b.x-a.x)/l,(b.z-a.z)/l];L=l+.06}else{c=[a.x,a.z];d=[Math.sin(a.ry),Math.cos(a.ry)];L=.066}
            const put=(q,x,y,z)=>{q.deleteAttribute('uv');q.translate(x,y,z).rotateY(Math.atan2(-d[1],d[0])).translate(c[0],.034,c[1]);G.push(q.index?q.toNonIndexed():q)},
              bd=(w,dp,x,z)=>put(tint(new THREE.BoxGeometry(w,Hh,dp),y=>y>Hh/2-.0035?'#9a7a56':'#7d5e40'),x,Hh/2,z),Li=L-2*th+.004,Wi=W-2*th+.004;
            [-1,1].forEach(e=>{bd(L,th,0,e*(W-th)/2);bd(th,W-2*th,e*(L-th)/2,0)});
            const hy=new THREE.PlaneGeometry(Li,Wi,Math.round(L/.004),7).rotateX(-Math.PI/2),P=hy.attributes.position;
            for(let k=0;k<P.count;k++){const x=P.getX(k),z=P.getZ(k);P.setY(k,.009+.0105*Math.max(0,1-(2*x/Li)**4)*Math.sqrt(Math.max(0,1-(2*z/Wi)**2))+(hR(i*977+k,3)-.5)*.0026)}
            hy.computeVertexNormals();put(tint(hy,(y,k)=>['#c9b25c','#b59a4a','#d9c77e','#a8904a','#cdb86a'][Math.floor(hR(i*977+k,9)*5)]),0,0,0)});
          const fd=new THREE.Group();fd.userData.nosnow=1;g.add(fd);hMesh(fd,G).receiveShadow=true};
