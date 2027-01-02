/* [barn2] the barn at the animals' scale: a horse's withers (130 cm) stand .138 high here, so 1 m is about .106. /*@WHAT@*/
             It stands on the lawn on a concrete footing; the walls are one prism extruded from the cross-section pf (so the gables are walls too); the roof is one plate
             bent over pf, its underside 1 mm into the wall tops, over the eaves (eo) and both gables (go), with standing seams and a cap over every bend.
             Trim, door panels, glass, concrete, timber and iron are one mesh each. Things on a wall are made facing -z at z=0 (u across, y up) and turned onto it with on(). */
          {const bg=new THREE.Group();bg.position.set(BN.x,.03,BN.z);g.add(bg);
            const W=BN.W,D=BN.D,hf=.016,eo=.03,go=.025,rt=.012,/*@CONSTS@*/,Hw=pf[0][1],
              nrm=(a,b)=>{const dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy);return [-dy/l,dx/l]},
              off=(L,d)=>L.map((p,i)=>{const n=L.length-1,a=nrm(L[Math.max(0,i-1)],L[Math.max(1,i)]),b=nrm(L[Math.min(i,n-1)],L[Math.min(i+1,n)]),m=[a[0]+b[0],a[1]+b[1]],k=d/(m[0]*a[0]+m[1]*a[1]);return [p[0]+m[0]*k,p[1]+m[1]*k]}),
              ext=(L,e)=>{const n=L.length-1,u=(a,b)=>{const l=Math.hypot(a[0]-b[0],a[1]-b[1]);return [a[0]+(a[0]-b[0])/l*e,a[1]+(a[1]-b[1])/l*e]};return [u(L[0],L[1]),...L.slice(1,n),u(L[n],L[n-1])]},
              band=(L,d0,d1)=>[...off(L,d0),...off(L,d1).reverse()],
              X=(P,z0,z1)=>new THREE.ExtrudeGeometry(new THREE.Shape(P.map(p=>new THREE.Vector2(...p))),{depth:z1-z0,bevelEnabled:false}).translate(0,0,z0),
              Bx=(w,h,d,x,y,z,rz=0)=>new THREE.BoxGeometry(w,h,d).rotateZ(rz).translate(x,y,z),
              /* the height of a polyline (x rising) at u; a point d along it from point i toward point j */
              hp=(L,u)=>{for(let i=0;;i++)if(u<=L[i+1][0]||i+2===L.length)return L[i][1]+(L[i+1][1]-L[i][1])*(u-L[i][0])/(L[i+1][0]-L[i][0])},
              along=(L,i,j,d)=>{const a=L[i],b=L[j],l=Math.hypot(b[0]-a[0],b[1]-a[1]);return [a[0]+(b[0]-a[0])*d/l,a[1]+(b[1]-a[1])*d/l]},
              /* faces: 0 the back gable (to the path and the horses), 1 the front gable (to the street), 2 the east wall (to the pasture), 3 the west wall */
              FA=[[0,0,-D/2],[Math.PI,0,D/2],[-Math.PI/2,W/2,0],[Math.PI/2,-W/2,0]],on=(f,q)=>q.rotateY(FA[f][0]).translate(FA[f][1],0,FA[f][2]),
              WL=[],TR=[],DP=[],RF=[],GL=[],CN=[],DK=[],WD=[],MT=[],OP=[[],[],[],[]]/* what the siding keeps clear of on each face: [u0,u1,y0,y1] */,
              put=(G,c)=>{const m=new THREE.Mesh(BGU.mergeGeometries(G.map(q=>q.index?q.toNonIndexed():q)),c.isMaterial?c:mat(c));m.castShadow=m.receiveShadow=true;bg.add(m)},
              /* a seam every RS along a roof plate over the line L (its own thickness th), and a cap over each bend */
              seams=(L,th,z0,z1)=>{for(let z=z0+.016;z<z1-.012;z+=RS)RF.push(X(band(ext(L,-.004),th-.002,th+.003),z-.002,z+.002));
                for(let i=1;i+1<L.length;i++)RF.push(X(band([along(L,i,i-1,.028),L[i],along(L,i,i+1,.028)],th-.002,th+.0055),z0-.002,z1+.002))},
              /* a framed door, panel 6 mm thick with its back at z0, frame boards over it; dress() puts its braces on */
              fdoor=(f,cu,y0,w,h,z0)=>{const fw=.011;DP.push(on(f,Bx(w-.004,h-.004,.006,cu,y0+h/2,z0-.003)));
                [[cu-w/2+fw/2,y0+h/2,fw,h],[cu+w/2-fw/2,y0+h/2,fw,h],[cu,y0+fw/2,w-2*fw,fw],[cu,y0+h-fw/2,w-2*fw,fw]].forEach(([x,y,a,b])=>TR.push(on(f,Bx(a,b,.004,x,y,z0-.008))));
                dress(f,cu,y0+fw,w-2*fw,h-2*fw,z0-.0075)},
              /* a concrete ramp from the footing down to the ground before a doorway */
              ramp=(f,cu,w)=>CN.push(on(f,new THREE.ExtrudeGeometry(new THREE.Shape([[0,-.004],[.075,-.004],[.075,.0004],[.008,hf-.0006],[0,hf-.0006]].map(p=>new THREE.Vector2(...p))),{depth:w,bevelEnabled:false}).rotateY(Math.PI/2).translate(cu-w/2,0,0))),
              /* a pair of sliding doors (引き戸) hung from a track twice their width, closed or slid apart onto the wall (the doorway dark behind) */
              sdoor=(f,cu,w,h,open)=>{const lw=w/2;[-1,1].forEach(e=>fdoor(f,cu+e*(lw/2+(open?lw:0)),hf,lw,h,-.003));
                TR.push(on(f,Bx(2*w+.012,.016,.012,cu,hf+h+.01,-.005)),on(f,Bx(2*w+.02,.004,.018,cu,hf+h+.02,-.008)));if(open)DK.push(on(f,Bx(w-.004,h-.002,.002,cu,hf+h/2-.001,-.0005)));ramp(f,cu,w+.03);
                OP[f].push(open?[cu-w-.003,cu+w+.003,0,hf+h]:[cu-lw-.003,cu+lw+.003,0,hf+h],[cu-w-.016,cu+w+.016,hf+h-.002,hf+h+.024])},
              /* a cased opening: side and head boards and a sill */
              cas=(f,u,y0,w,h)=>{const c=.01;[[u-w/2-c/2,y0+h/2,c,h+2*c],[u+w/2+c/2,y0+h/2,c,h+2*c],[u,y0+h+c/2,w,c]].forEach(([x,y,a,b])=>TR.push(on(f,Bx(a,b,.005,x,y,-.0015))));
                TR.push(on(f,Bx(w+2*c+.008,.007,.011,u,y0-.0035,-.0045)));OP[f].push([u-w/2-c-.006,u+w/2+c+.006,y0-.009,y0+h+c+.002])},
              win=(f,u,y0,w,h)=>{GL.push(on(f,Bx(w,h,.002,u,y0+h/2,-.0005)));cas(f,u,y0,w,h);TR.push(on(f,Bx(.003,h,.002,u,y0+h/2,-.002)),on(f,Bx(w,.003,.002,u,y0+h/2,-.002)))},
              /* a louvred vent: a dark opening behind sloping slats */
              louv=(f,u,y0,w,h)=>{DK.push(on(f,Bx(w,h,.002,u,y0+h/2,-.0005)));cas(f,u,y0,w,h);for(let y=y0+.008;y<y0+h-.004;y+=.013)TR.push(on(f,new THREE.BoxGeometry(w,.0035,.009).rotateX(-.5).translate(u,y,-.004)))},
              /* the hay hoist: a beam out of the front gable's peak, past the roof, with a pulley, a rope and a hook */
              hoist=y=>{WD.push(on(1,Bx(.016,.016,.1,0,y,-.03)));MT.push(on(1,new THREE.CylinderGeometry(.009,.009,.005,12).rotateZ(Math.PI/2).translate(0,y-.016,-.068)),
                on(1,new THREE.CylinderGeometry(.0012,.0012,.07,5).translate(0,y-.052,-.077)),on(1,new THREE.TorusGeometry(.0045,.0012,5,8,Math.PI).rotateZ(Math.PI).translate(-.0045,y-.087,-.077)))};
            /* night: the windows glow only a little */
            const gm=night?mat('#5b4a33',{emissive:'#ffb45e',emissiveIntensity:.2}):T.time==='夕方'?mat('#4a4438',{emissive:'#ffb45e',emissiveIntensity:.08}):mat('#2f3a3c',{roughness:.35});
            CN.push(Bx(W+.012,hf+.004,D+.012,0,(hf-.004)/2,0));WL.push(X([[-W/2,hf-.002],[W/2,hf-.002],...pf.slice().reverse()],-D/2,D/2));
            [-1,1].forEach(e=>{TR.push(X(band(pf,-.0135,.003),e<0?-D/2-.0095:D/2-.002,e<0?-D/2+.002:D/2+.0095));[-1,1].forEach(s=>TR.push(Bx(.016,Hw-hf+.001,.016,s*W/2,(Hw+hf-.001)/2,e*D/2)))});
            RF.push(X(band(ext(pf,eo),-.001,rt),-D/2-go,D/2+go));seams(ext(pf,eo),rt,-D/2-go,D/2+go);
/*@PARTS@*/
            siding();
            [[WL,C.wall],[TR,C.trim],[DP,C.door],[RF,C.roof],[CN,'#b3aea4'],[DK,'#2a211b'],[WD,C.wood],[MT,'#34373a'],[GL,gm]].forEach(([G,c])=>put(G,c))}
