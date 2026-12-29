          const SV=__SV__;
          /* [sheep] cute sheep (__REF__): a fleece of round wool puffs over a darker core (the gaps between the puffs read as soft shade), short stubby legs, a big round
             head with small dark eyes that catch the light; the neck pivots inside the chest and the head flexes at the poll inside its own wool, and the ears flick.
             The sheep in the sandy pen eat hay from a low wooden trough (on the sand there is nothing else to eat), the one in the pasture eats its grass, or hay
             set out on the snow in winter; the other looks about. Four meshes a sheep and one for the hay, coloured per vertex (so they keep no snow: white wool is
             snow-coloured already); nothing draws from the town's random stream.
             SV: b fleece [half length, top, belly, half width, height of its centre] (the outer surface of the puffs), p puffs [count, radius], l legs [front x, hind x,
             half track, radius], n neck [pivot x, pivot y, length, radius, angle], h head (A its slope, f face [along, up], r face radii, w wool puffs [along, up, side, radius]
             (a puff off the middle is mirrored), y eyes [elevation, longitude, radius], s spots [elevation, longitude, radius, flatness, colour] (nose, cheeks), eb ear base
             [along, up, side], g head flex per neck swing), e ears [length, width, direction], k colours (f face, l legs, k hooves, e ears), c fleeces */
          const sM=mat('#ffffff',{vertexColors:true,flatShading:false,roughness:.95}),sC=new THREE.Color(),sV=new THREE.Vector3(),
            sH=(i,k)=>{const v=Math.sin(i*127.1+k*311.7)*43758.5453;return v-Math.floor(v)},sS=THREE.MathUtils.smoothstep,
            sPaint=(G,cf)=>{const P=G.attributes.position,A=new Float32Array(P.count*3);for(let i=0;i<P.count;i++){sC.set(cf(P.getX(i),P.getY(i),P.getZ(i),i));A[i*3]=sC.r;A[i*3+1]=sC.g;A[i*3+2]=sC.b}
              G.setAttribute('color',new THREE.BufferAttribute(A,3));return G},
            /* a colour lit from above: its underside a little darker (lo) */
            sSh=(c,lo)=>{const q1=new THREE.Color(c),q0=q1.clone().multiplyScalar(lo);return ny=>sC.copy(q0).lerp(q1,sS(ny,-.7,.6)).getHex()},
            /* a smooth ball at c, radii r, turned by a about z (or set on the basis B), coloured by its normal's height */
            sBall=(c,r,cf,a=0,w=12,hh=9,B)=>{const G=new THREE.SphereGeometry(1,w,hh).deleteAttribute('uv');G.scale(r[0],r[1],r[2]);if(B)G.applyMatrix4(B);else G.rotateZ(a);G.translate(c[0],c[1],c[2]);
              const N=G.attributes.normal;return sPaint(G,(x,y,z,i)=>cf(N.getY(i)))},
            /* a leg: a round post from inside the body down to a little shoe of a hoof sunk 1 mm into the sand */
            sLeg=(x,z,r,y1,cl,ck)=>{const G=[new THREE.CylinderGeometry(r,r*1.06,y1-.003,10).translate(x,(y1+.003)/2,z),new THREE.CylinderGeometry(r*1.12,r*1.22,.0068,10).translate(x,.0026,z)];
              return G.map((q,i)=>sPaint(q.deleteAttribute('uv'),()=>i?ck:cl))},
            /* a point on the ellipsoid (centre c, radii r) at elevation el and longitude lo (from +x toward z), and its normal */
            sOn=(c,r,el,lo)=>{const d=[Math.cos(el)*Math.cos(lo),Math.sin(el),Math.cos(el)*Math.sin(lo)];return [d.map((v,i)=>c[i]+v*r[i]),new THREE.Vector3(d[0]/r[0],d[1]/r[1],d[2]/r[2]).normalize()]},
            /* a basis whose z is n */
            sBz=n=>{const X=new THREE.Vector3(0,1,0).cross(n).normalize(),Y=new THREE.Vector3().crossVectors(n,X);return new THREE.Matrix4().makeBasis(X,Y,n)},
            /* an ear: a flat ellipsoid from its base b out along d (length L, width w), its flat side to the front */
            sEar=(b,d,L,w,c)=>{const D=new THREE.Vector3(...d).normalize(),E=new THREE.Vector3().crossVectors(D,new THREE.Vector3(1,0,0)).normalize(),F=new THREE.Vector3().crossVectors(D,E);
              const G=new THREE.SphereGeometry(1,10,6).deleteAttribute('uv');G.scale(L/2,w/2,w*.3);G.applyMatrix4(new THREE.Matrix4().makeBasis(D,E,F).setPosition(b[0]+D.x*(L/2-.002),b[1]+D.y*(L/2-.002),b[2]+D.z*(L/2-.002)));return sPaint(G,()=>c)},
            sMesh=(gr,G)=>{const m=new THREE.Mesh(G.length>1?BGU.mergeGeometries(G):G[0],sM);m.castShadow=true;gr.add(m);return m},
            /* hay: a heap over a grid (x0..x1, z0..z1) of height f(x,z) with loose straw on top, in hay's own colours */
            sHay=(x0,x1,z0,z1,nx,nz,f,d)=>{const G=new THREE.PlaneGeometry(x1-x0,z1-z0,nx,nz).deleteAttribute('uv').rotateX(-Math.PI/2).translate((x0+x1)/2,0,(z0+z1)/2),P=G.attributes.position;
              for(let i=0;i<P.count;i++){const x=P.getX(i),z=P.getZ(i);P.setY(i,f(x,z)+(sH(d+i,3)-.5)*.0026)}G.computeVertexNormals();
              return sPaint(G,(x,y,z,i)=>['#c9b25c','#b59a4a','#d9c77e','#a8904a','#cdb86a'][Math.floor(sH(d+i,9)*5)])},
            sHeap=(R,H,d)=>sHay(-R*1.25,R*1.25,-R*1.25,R*1.25,12,12,(x,z)=>{const r=Math.hypot(x,z)/R;return r<1?H*(1-r*r)**1.2-.0015:-.0045},d);
          /* the trough: a low box of boards on the sand, heaped with hay a little above its rim; three tufts the sheep have pulled out onto the sand */
__TROUGH__
          const sheep=(F,ry,cl)=>{/* F: where it eats ([x, z, height of the food] under its mouth) or stands ([x, z]); cl its fleece */
            const h=new THREE.Group();h.userData.nosnow=1;h.rotation.y=ry;g.add(h);const V=SV,k=V.k,ph=F[0]*7.1+F[1]*3.3,wl=sSh(cl,.8),ws=sSh(cl,.9),[rx,rt,rb,rz,cy]=V.b,[np,pr]=V.p;
            /* the fleece (puffs on a golden spiral over the ellipsoid, each touching its outer surface; none underneath), its core, the tail and the legs: one mesh */
            const B=[sBall([0,cy+(rt-rb)/2,0],[rx-pr*.9,(rt+rb)/2-pr*.9,rz-pr*.9],sSh(cl,.72),0,12,9)];
            for(let i=0;i<np;i++){const y=1-2*(i+.5)/np,s=Math.sqrt(1-y*y),a=i*2.39996;if(y<-.8)continue;const R=[rx,y>0?rt:rb,rz],[p,n]=sOn([0,cy,0],R,Math.asin(y),Math.atan2(s*Math.sin(a),s*Math.cos(a))),q=pr*(.88+.24*sH(ph,i));
              B.push(sBall([p[0]-n.x*q,p[1]-n.y*q,p[2]-n.z*q],[q,q,q],wl,0,10,7))}
            B.push(sBall([-rx+pr*.45,cy+rt*.35,0],[pr*.62,pr*.62,pr*.62],wl,0,10,8));
            const [fx,hx,tz,lr]=V.l;[fx,hx].forEach(x=>[-1,1].forEach(e=>B.push(...sLeg(x,e*tz,lr,cy,k.l,k.k))));
            const bm=sMesh(h,B);
            /* the neck pivots at P inside the chest; its far end J is the poll, inside the wool at the back of the head */
            const [px,py,nl,nr,na]=V.n,nk=new THREE.Group();nk.position.set(px,py,0);h.add(nk);const J=[Math.cos(na)*nl,Math.sin(na)*nl];
            sMesh(nk,[sBall([J[0]*.5,J[1]*.5,0],[nl*.75,nr,nr*.95],wl,na,12,9)]);
            /* the head, made facing +x and turned down by its slope: a round face, wool on it, eyes with a catch light, the spots (nose, cheeks) */
            const hd=new THREE.Group();hd.position.set(J[0],J[1],0);nk.add(hd);const H=V.h,A=H.A,fc=[H.f[0],H.f[1],0],hG=[sBall(fc,H.r,sSh(k.f,.8),0,16,12)];
            H.w.forEach(([x,y,z,r])=>(z?[-1,1]:[1]).forEach(e=>hG.push(sBall([x,y,e*z],[r,r,r],ws,0,10,8))));
            [-1,1].forEach(e=>{const [el,lo,r]=H.y,[p,n]=sOn(fc,H.r,el,e*lo),c=[p[0]-n.x*r*.35,p[1]-n.y*r*.35,p[2]-n.z*r*.35];hG.push(sBall(c,[r,r,r],()=>'#14100e',0,10,8),
              sBall([c[0]+n.x*r*.62+r*.18,c[1]+n.y*r*.62+r*.32,c[2]+n.z*r*.62],[r*.36,r*.36,r*.36],()=>'#ffffff',0,8,6))});
            H.s.forEach(([el,lo,r,f,c])=>(lo?[-1,1]:[1]).forEach(e=>{const [p,n]=sOn(fc,H.r,el,e*lo);hG.push(sBall([p[0]-n.x*r*f*.3,p[1]-n.y*r*f*.3,p[2]-n.z*r*f*.3],[r,r,r*f],()=>c,0,10,7,sBz(n)))}));
            const hm=sMesh(hd,[BGU.mergeGeometries(hG).rotateZ(A)]);
            /* the ears turn together about the line between their bases (a flick) */
            const er=new THREE.Group(),eb=H.eb;er.position.set(eb[0]*Math.cos(A)-eb[1]*Math.sin(A),eb[0]*Math.sin(A)+eb[1]*Math.cos(A),0);hd.add(er);const [eL,eW,ed]=V.e;
            sMesh(er,[BGU.mergeGeometries([-1,1].map(e=>sEar([0,0,e*eb[2]],[ed[0],ed[1],e*ed[2]],eL,eW,k.e))).rotateZ(A)]).castShadow=false/* thin as a leaf: its flicking shadow would only shimmer */;
            /* grazing: the neck swings down from inside the chest and the head flexes at the poll until the lowest point of the head is 3 mm over the food (lowest: the
               head's own vertices); the sheep is set back from the food by its reach */
            const food=F.length>2?F[2]:null,gh=H.g;let gn=0,mx=0,mz=0;
            if(food!==null){const M=new THREE.Matrix4(),Pv=hm.geometry.attributes.position,low=a=>{nk.rotation.set(0,0,-a);hd.rotation.set(0,0,gh*a);nk.updateMatrix();hd.updateMatrix();
                M.multiplyMatrices(nk.matrix,hd.matrix);let y=1e9;for(let i=0;i<Pv.count;i++){sV.fromBufferAttribute(Pv,i).applyMatrix4(M);if(sV.y<y){y=sV.y;mx=sV.x;mz=sV.z}}return y};
              let a0=0,a1=2;for(let i=0;i<32;i++){const a=(a0+a1)/2;if(low(a)>food+.003)a0=a;else a1=a}gn=a0;low(gn);nk.rotation.set(0,0,0);hd.rotation.set(0,0,0)}
            h.position.set(F[0]-(mx*Math.cos(ry)+mz*Math.sin(ry)),.034,F[1]-(-mx*Math.sin(ry)+mz*Math.cos(ry)));
            /* eat for a while, lift the head to chew and look about, eat again; the ears flick now and then; the fleece swells a little with each breath (so, moving,
               it is not taken for a roof that keeps the snow off the ground under it) */
            const pd=11+(ph*3.7%1)*5,p0=ph*.37%1;h.userData.sheep={gn,gh};
            anim.push(t=>{const T=t*.001,f=(T/pd+p0)%1,s=gn?sS(f,.05,.14)*(1-sS(f,.68,.77)):0,c=(T*.21+p0)%1;
              nk.rotation.set(0,(1-s)*.34*Math.sin(T*.43+ph*2),-gn*s+.035*s*(.5+.5*Math.sin(T*6.3+ph)));hd.rotation.z=gh*gn*s;
              er.rotation.z=(c<.05?-.5*Math.sin(c/.05*Math.PI):0)+.05*Math.sin(T*.8+ph);bm.scale.z=1+.012*Math.sin(T*1.7+ph)})};
          /* the herd: three at the trough, one standing by, one in the pasture; [x, z, height] of the food, or [x, z] where it stands */
          const sF=(x,z)=>[x,z,sHy(x-sTr.x,z-sTr.z)];
          [[sF(.484,-.5295),-Math.PI/2+.04,0],[sF(.599,-.5305),-Math.PI/2-.05,1],[sF(.545,-.5085),Math.PI/2+.1,2],[[.33,-.33],.5,3],[[-.26,.6,winter?.0135:0],-Math.PI/2+.12,4]].forEach(([F,ry,c])=>sheep(F,ry,SV.c[c]));
