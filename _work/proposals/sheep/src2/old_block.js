          const SV={"b":[0.065,0.03,0.029,0.035,0.064],"w":[110,0.012,0.006],"l":[0.036,-0.039,0.0145,1,0.024],"n":[0.032,0.0155],"h":{"A":-0.95,"R":[[-0.004,-0.001,0.0092,0.0088],[0.003,-0.001,0.0108,0.0096],[0.01,-0.001,0.0098,0.0082],[0.017,-0.0006,0.0084,0.0066],[0.023,-0.001,0.0071,0.0055],[0.027,-0.0016,0.006,0.0048]],"c":1,"ey":0.0085,"eb":[0,0.0072,0.0064],"g":0.65},"e":[0.017,0.0068,[-0.2,0.02,0.98]],"k":{"f":"#ece6dc","l":"#e2dbd0","k":"#4a4440","n":"#4a3f3c","e":"#e9e2d6"},"c":["#f3efe6","#eee8db","#f5f1ea","#ebe3d3","#f1ebe0"],"m":["",[]]};
          /* [sheep] sheep after real breeds (SV): a fleece of wool locks (an ellipsoid pushed out into round bobbles, darker in the crevices between them), slender legs
             with dark hooves on the sand, a woolly neck that pivots inside the chest, a head that flexes at the poll inside its own back, and ears that flick.
             The sheep in the sandy pen eat hay from a low wooden trough (on the sand there is nothing else to eat), the one in the pasture eats its grass, or hay
             set out on the snow in winter; the others look about. Four meshes a sheep and one for the hay, coloured per vertex; nothing draws from the town's random stream.
             SV: b fleece [length, top, belly, half width, height], w wool [locks, lock size, lock height], l legs [front x, hind x, half track, thickness, wool down to],
             n neck [half length, radius], h head (A its slope, R rings [along, toward the face, half depth, half width], c wool on it: 1 topknot, 2 the whole face but the muzzle),
             e ears [length, width, direction], k colours (f face, l legs, k hooves, n nose), c fleeces, m the herd's lambs and black ewes */
          const sM=mat('#ffffff',{vertexColors:true,flatShading:false,roughness:.95}),sC=new THREE.Color(),sV=new THREE.Vector3(),
            sH=(i,k)=>{const v=Math.sin(i*127.1+k*311.7)*43758.5453;return v-Math.floor(v)},sS=THREE.MathUtils.smoothstep,
            sPaint=(G,cf)=>{const P=G.attributes.position,A=new Float32Array(P.count*3);for(let i=0;i<P.count;i++){sC.set(cf(P.getX(i),P.getY(i),P.getZ(i),i));A[i*3]=sC.r;A[i*3+1]=sC.g;A[i*3+2]=sC.b}
              G.setAttribute('color',new THREE.BufferAttribute(A,3));return G},
            /* an ellipsoid welded at its seams (so it shades smoothly once pushed out): centre c, radii r [x, y above, y below, z], turned by a about z */
            sEll=(c,r,w,h,a=0)=>{const G=BGU.mergeVertices(new THREE.SphereGeometry(1,w,h).deleteAttribute('uv').deleteAttribute('normal')),P=G.attributes.position,ca=Math.cos(a),sa=Math.sin(a);
              for(let i=0;i<P.count;i++){const x=P.getX(i)*r[0],y=P.getY(i)*(P.getY(i)>0?r[1]:r[2]);P.setXYZ(i,c[0]+x*ca-y*sa,c[1]+x*sa+y*ca,c[2]+P.getZ(i)*r[3])}return G},
            /* wool: push the surface out along its normal into k round locks of size s and height a (seed d); colour from the crevices (c0) to the tops (c1) */
            sWool=(G,k,s,a,d,c0,c1)=>{G.computeVertexNormals();const P=G.attributes.position,N=G.attributes.normal,n=P.count,L=[],W=new Float32Array(n),q0=new THREE.Color(c0),q1=new THREE.Color(c1);
              for(let j=0;j<k;j++){const i=Math.floor(sH(d,j)*n);L.push([P.getX(i),P.getY(i),P.getZ(i),.7+.6*sH(d+5,j)])}
              for(let i=0;i<n;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i);let w=0;for(const [p,q,r,f] of L){const e=((x-p)**2+(y-q)**2+(z-r)**2)/(s*f)**2;if(e<1)w=Math.max(w,(1-e)*f)}W[i]=Math.min(1,w)}
              for(let i=0;i<n;i++)P.setXYZ(i,P.getX(i)+N.getX(i)*a*W[i],P.getY(i)+N.getY(i)*a*W[i],P.getZ(i)+N.getZ(i)*a*W[i]);G.computeVertexNormals();
              return sPaint(G,(x,y,z,i)=>sC.copy(q0).lerp(q1,sS(W[i],0,.55)))},
            /* a tube through points [x, y, r] in the side plane at depth z, rings square to the path, the last end closed flat; cf colours by height (and the hoof flag) */
            sTube=(Q,z,n,cf)=>{const P=[],I=[],m=Q.length,C=[];Q.forEach((p,i)=>{const a=Q[Math.max(0,i-1)],b=Q[Math.min(m-1,i+1)],tx=b[0]-a[0],ty=b[1]-a[1],l=Math.hypot(tx,ty)||1;
                for(let k=0;k<n;k++){const an=k/n*Math.PI*2;P.push(p[0]-ty/l*Math.cos(an)*p[2],p[1]+tx/l*Math.cos(an)*p[2],z+Math.sin(an)*p[2]);C.push(p[3])}});
              for(let i=0;i+1<m;i++)for(let k=0;k<n;k++){const a=i*n+k,b=i*n+(k+1)%n;I.push(a,b,a+n,b,b+n,a+n)}
              const v=P.length/3,e=Q[m-1];P.push(e[0],e[1],z);C.push(e[3]);for(let k=0;k<n;k++){const a=(m-1)*n+k,b=(m-1)*n+(k+1)%n;I.push(v,a,b)}
              const G=new THREE.BufferGeometry();G.setAttribute('position',new THREE.Float32BufferAttribute(P,3));G.setIndex(I);G.computeVertexNormals();return sPaint(G,(x,y,zz,i)=>cf(y,C[i]))},
            /* an ear: a flat ellipsoid from its base b out along d (length L, width w), its flat side to the front */
            sEar=(b,d,L,w,c)=>{const D=new THREE.Vector3(...d).normalize(),E=new THREE.Vector3().crossVectors(D,new THREE.Vector3(1,0,0)).normalize(),F=new THREE.Vector3().crossVectors(D,E);
              const G=new THREE.SphereGeometry(1,10,6).deleteAttribute('uv');G.scale(L/2,w/2,w*.16);G.applyMatrix4(new THREE.Matrix4().makeBasis(D,E,F).setPosition(b[0]+D.x*(L/2-.002),b[1]+D.y*(L/2-.002),b[2]+D.z*(L/2-.002)));return sPaint(G,()=>c)},
            sMesh=(gr,G)=>{const m=new THREE.Mesh(G.length>1?BGU.mergeGeometries(G):G[0],sM);m.castShadow=true;gr.add(m);return m},
            /* hay: a heap over a grid (x0..x1, z0..z1) of height f(x,z) with loose straw on top, in hay's own colours */
            sHay=(x0,x1,z0,z1,nx,nz,f,d)=>{const G=new THREE.PlaneGeometry(x1-x0,z1-z0,nx,nz).deleteAttribute('uv').rotateX(-Math.PI/2).translate((x0+x1)/2,0,(z0+z1)/2),P=G.attributes.position;
              for(let i=0;i<P.count;i++){const x=P.getX(i),z=P.getZ(i);P.setY(i,f(x,z)+(sH(d+i,3)-.5)*.0026)}G.computeVertexNormals();
              return sPaint(G,(x,y,z,i)=>['#c9b25c','#b59a4a','#d9c77e','#a8904a','#cdb86a'][Math.floor(sH(d+i,9)*5)])},
            sHeap=(R,H,d)=>sHay(-R*1.25,R*1.25,-R*1.25,R*1.25,12,12,(x,z)=>{const r=Math.hypot(x,z)/R;return r<1?H*(1-r*r)**1.2-.0015:-.0045},d);
          /* the trough: a low box of boards on the sand, heaped with hay a little above its rim; three tufts the sheep have pulled out onto the sand */
          const sTr={x:.54,z:-.52,L:.15,W:.045,H:.016,t:.004},sHy=(x,z)=>.0105+.0068*Math.max(0,1-(2*x/sTr.L)**4)*Math.sqrt(Math.max(0,1-(2*z/sTr.W)**2));
          {const tr=new THREE.Group();tr.userData.nosnow=1;tr.position.set(sTr.x,.034,sTr.z);g.add(tr);const {L,W,H,t}=sTr,bd=(w,d,x,z)=>sPaint(new THREE.BoxGeometry(w,H,d).deleteAttribute('uv').translate(x,H/2-.001,z),(x,y)=>y>H-.0035?'#9a7a56':'#7d5e40');
            sMesh(tr,[bd(L+2*t,t,0,-(W+t)/2),bd(L+2*t,t,0,(W+t)/2),bd(t,W,-(L+t)/2,0),bd(t,W,(L+t)/2,0),sHay(-L/2-.002,L/2+.002,-W/2-.002,W/2+.002,30,9,(x,z)=>sHy(x,z),11),
              ...[[-.1,-.012,1],[.1,.018,2],[-.065,.052,3]].map(([x,z,d])=>sHeap(.011,.0045,d*40).translate(x,0,z))])}
          const sheep=(F,ry,co,K='')=>{/* F: where it eats ([x, z, height of the food] under its mouth) or stands ([x, z]); co its fleece; K: a lamb, black */
            const h=new THREE.Group();h.userData.nosnow=1;h.rotation.y=ry;g.add(h);const V=SV,lb=K.includes('lamb'),bk=K.includes('black'),sc=lb?.62:1,kl=lb?1.3:1,hs=lb?1.18:1,am=lb?.55:1,ph=F[0]*7.1+F[1]*3.3;h.scale.setScalar(sc);
            const dy=.046*(kl-1),fy=y=>y<.046?y*kl:y+dy,[rx,rt,rb,rz,cy]=V.b,cl=bk?'#2f2b29':co,c0=sC.set(cl).clone().multiplyScalar(.7).getStyle(),k=V.k,fc=bk?'#24201e':k.f;
            /* the fleece, the docked tail and the legs: one mesh */
            const B=[sWool(sEll([0,cy+dy,0],[rx,rt,rb,rz],48,30),V.w[0],V.w[1],V.w[2]*am,ph,c0,cl),sWool(sEll([-rx+.004,cy+dy+.006,0],[.011,.012,.012,.009],12,8),5,.007,.0025,ph+3,c0,cl)];
            const [fx,hx,tz,lt,wd]=V.l,leg=(Q,z)=>B.push(sTube(Q.map(([x,y,r,f])=>[x,fy(y),(y>wd&&wd?r*1.5:r)*lt*(lb?1.25:1),f]),z,8,(y,f)=>f?k.k:y>fy(wd)&&wd?cl:bk?'#24201e':k.l));
            [-1,1].forEach(e=>{leg([[fx-.002,.058,.0085],[fx,.042,.0072],[fx+.001,.026,.006],[fx+.001,.02,.0055],[fx+.002,.009,.0046],[fx+.002,.0062,.0047,1],[fx+.0025,-.0005,.0056,1]],e*tz);
              leg([[hx+.003,.058,.0095],[hx-.002,.044,.008],[hx-.008,.027,.0062],[hx-.007,.02,.0053],[hx-.004,.009,.0046],[hx-.0035,.0062,.0047,1],[hx-.003,-.0005,.0056,1]],e*(tz+.001))});
            const bm=sMesh(h,B);
            /* the neck pivots at P inside the chest; its far end J is the poll, inside the back of the head */
            const P=[rx*.6,cy+dy-.006],nk=new THREE.Group();nk.position.set(P[0],P[1],0);h.add(nk);const [nl,nr]=V.n,na=.62,J=[Math.cos(na)*(nl*.82+.008),Math.sin(na)*(nl*.82+.008)];
            sMesh(nk,[sWool(sEll([Math.cos(na)*.008,Math.sin(na)*.008,0],[nl,nr,nr,nr*.9],18,12,na),14,.009,.003*am,ph+1,c0,cl)]);
            /* the head: rings along its slope from the poll to the muzzle, the face colour (wool on it after the breed), eyes, a dark nose */
            const hd=new THREE.Group();hd.position.set(J[0],J[1],0);nk.add(hd);const A=V.h.A,u=[Math.cos(A),Math.sin(A)],w=[-u[1],u[0]],at=(s,q)=>[(u[0]*s+w[0]*q)*hs,(u[1]*s+w[1]*q)*hs];
            const R=V.h.R,Q=R.map(([s,q,a,b])=>{const [x,y]=at(s,q);return {x,y,a:a*hs,b:b*hs,s}}),hG=[],e1=R[R.length-1][0];
            {const n=12,Pp=[],I=[],S=[];Q.forEach(r=>{for(let j=0;j<n;j++){const an=j/n*Math.PI*2;Pp.push(r.x+w[0]*Math.cos(an)*r.a,r.y+w[1]*Math.cos(an)*r.a,Math.sin(an)*r.b);S.push(r.s)}});
              for(let i=0;i+1<Q.length;i++)for(let j=0;j<n;j++){const a=i*n+j,b=i*n+(j+1)%n;I.push(a,b,a+n,b,b+n,a+n)}
              [[at(R[0][0]-.004,R[0][1]),0],[at(e1+.003,R[R.length-1][1]),Q.length-1]].forEach(([p,i])=>{const v=Pp.length/3;Pp.push(p[0],p[1],0);S.push(i?e1+.003:-1);for(let j=0;j<n;j++){const a=i*n+j,b=i*n+(j+1)%n;i?I.push(v,a,b):I.push(v,b,a)}});
              const G=new THREE.BufferGeometry();G.setAttribute('position',new THREE.Float32BufferAttribute(Pp,3));G.setIndex(I);G.computeVertexNormals();
              hG.push(sPaint(G,(x,y,z,i)=>S[i]>e1-.0035?k.n:fc))}
            if(V.h.c===1)hG.push(sWool(sEll([...at(.001,.0065),0],[.0075*hs,.0055*hs,.004*hs,.0085*hs],12,8,A),6,.0045*hs,.0016,ph+2,c0,cl));
            if(V.h.c===2)hG.push(sWool(sEll([...at(.004,.0012),0],[.0125*hs,.0118*hs,.0118*hs,.0112*hs],16,12,A),12,.0055*hs,.002,ph+2,c0,cl));
            [-1,1].forEach(e=>{const s=V.h.ey,i=R.findIndex(q=>q[0]>=s),r=R[i],dq=(.0034-r[1])/r[2],ez=r[3]*hs*Math.sqrt(Math.max(0,1-dq*dq))-.0008*hs;const G=new THREE.SphereGeometry(.0017*hs,8,6).deleteAttribute('uv');const p=at(s,.0034);G.translate(p[0],p[1],e*(ez+(V.h.c===2?.0022*hs:0)));hG.push(sPaint(G,()=>'#151110'))});
            const hm=sMesh(hd,hG);
            /* the ears turn together about the line between their bases (a flick) */
            const er=new THREE.Group(),eb=at(V.h.eb[0],V.h.eb[1]);er.position.set(eb[0],eb[1],0);hd.add(er);const [eL,eW,ed]=V.e;
            sMesh(er,[-1,1].map(e=>sEar([0,0,e*V.h.eb[2]*hs],[ed[0],ed[1],e*ed[2]],eL*hs,eW*hs,bk?'#24201e':V.k.e))).castShadow=false/* thin as a leaf: its flicking shadow would only shimmer */;
            /* grazing: the neck swings down from inside the chest and the head flexes at the poll until the lowest point of the head is 3 mm over the food (lowest: the
               head's own vertices); the sheep is set back from the food by its reach */
            const food=F.length>2?F[2]:null,gh=V.h.g;let gn=0,mx=0,mz=0;
            if(food!==null){const M=new THREE.Matrix4(),Pv=hm.geometry.attributes.position,low=a=>{nk.rotation.set(0,0,-a);hd.rotation.set(0,0,gh*a);nk.updateMatrix();hd.updateMatrix();
                M.multiplyMatrices(nk.matrix,hd.matrix);let y=1e9;for(let i=0;i<Pv.count;i++){sV.fromBufferAttribute(Pv,i).applyMatrix4(M);if(sV.y<y){y=sV.y;mx=sV.x;mz=sV.z}}return y};
              let a0=0,a1=2;for(let i=0;i<32;i++){const a=(a0+a1)/2;if(low(a)*sc>food+.003)a0=a;else a1=a}gn=a0;low(gn);nk.rotation.set(0,0,0);hd.rotation.set(0,0,0)}
            h.position.set(F[0]-(mx*Math.cos(ry)+mz*Math.sin(ry))*sc,.034,F[1]-(-mx*Math.sin(ry)+mz*Math.cos(ry))*sc);
            /* eat for a while, lift the head to chew and look about, eat again; the ears flick now and then; the barrel swells a little with each breath (so, moving,
               it is not taken for a roof that keeps the snow off the ground under it) */
            const pd=11+(ph*3.7%1)*5,p0=ph*.37%1;h.userData.sheep={gn,gh};
            anim.push(t=>{const T=t*.001,f=(T/pd+p0)%1,s=gn?sS(f,.05,.14)*(1-sS(f,.68,.77)):0,c=(T*.21+p0)%1;
              nk.rotation.set(0,(1-s)*.34*Math.sin(T*.43+ph*2),-gn*s+.035*s*(.5+.5*Math.sin(T*6.3+ph)));hd.rotation.z=gh*gn*s;
              er.rotation.z=(c<.05?-.5*Math.sin(c/.05*Math.PI):0)+.05*Math.sin(T*.8+ph);bm.scale.z=1+.012*Math.sin(T*1.7+ph)})};
          /* the herd: three at the trough, one standing by, one in the pasture (and the lambs of SV.m); [x, z, height] of the food, or [x, z] where it stands */
          const sF=(x,z)=>[x,z,sHy(x-sTr.x,z-sTr.z)];
          [[sF(.484,-.5295),-Math.PI/2+.04,0],[sF(.599,-.5305),-Math.PI/2-.05,1],[sF(.545,-.5085),Math.PI/2+.1,2],[[.33,-.33],.5,3,SV.m[0]],[[-.26,.6,winter?.0135:0],-Math.PI/2+.12,4]].forEach(([F,ry,c,K])=>sheep(F,ry,SV.c[c],K));
          if(SV.m[1])SV.m[1].forEach(([x,z,ry,K])=>sheep([x,z],ry,SV.c[0],K));
