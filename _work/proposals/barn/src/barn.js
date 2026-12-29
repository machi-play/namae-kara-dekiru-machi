const bx=-.66,bz=.6;/* the barn's gable end with the doors faces the sandy pens. Walls: the cross-section pf extruded (so the gable ends are walls); roof: one plate
            8 mm thick bent over pf with its underside 1 mm into the wall tops, over the eaves and both gables; white trim and dark red door panels one mesh each */
          {const W=.24,D=.26,pf=%(pf)s,Hw=pf[0][1],
            nrm=(a,b)=>{const dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy);return [-dy/l,dx/l]},
            off=(L,d)=>L.map((p,i)=>{const n=L.length-1,a=nrm(L[Math.max(0,i-1)],L[Math.max(1,i)]),b=nrm(L[Math.min(i,n-1)],L[Math.min(i+1,n)]),m=[a[0]+b[0],a[1]+b[1]],k=d/(m[0]*a[0]+m[1]*a[1]);return [p[0]+m[0]*k,p[1]+m[1]*k]}),
            ext=(L,e)=>{const n=L.length-1,u=(a,b)=>{const l=Math.hypot(a[0]-b[0],a[1]-b[1]);return [a[0]+(a[0]-b[0])/l*e,a[1]+(a[1]-b[1])/l*e]};return [u(L[0],L[1]),...L.slice(1,n),u(L[n],L[n-1])]},
            band=(L,d0,d1)=>[...off(L,d0),...off(L,d1).reverse()],
            X=(P,z0,z1)=>new THREE.ExtrudeGeometry(new THREE.Shape(P.map(p=>new THREE.Vector2(...p))),{depth:z1-z0,bevelEnabled:false}).translate(0,0,z0),
            Bx=(w,h,d,x,y,z,rz=0)=>new THREE.BoxGeometry(w,h,d).rotateZ(rz).translate(x,y,z).toNonIndexed(),
            /* things on a wall are made facing -z at z=0, then turned onto the front, the back or a long wall */
            FA=[[0,0,-D/2],[Math.PI,0,D/2],[-Math.PI/2,W/2,0],[Math.PI/2,-W/2,0]],wh=[],dk=[],rf=[X(band(ext(pf,.022),-.001,.008),-D/2-.014,D/2+.014)],
            on=(f,q)=>q.rotateY(FA[f][0]).translate(FA[f][1],0,FA[f][2]),
            /* a framed opening of lv leaves: panel 3 mm proud of the wall, X braces 5.8 mm, frame boards 9 mm; corner boards, rake boards (their tops 3 mm into the roof)
               and anything standing on the sand reach 3 mm into it, so no face lies in the plane of a wall's top or foot */
            door=(f,cx,y0,w,h,lv,xb,fw=.008)=>{const yb=y0||-.003/* a door on the sand goes 3 mm into it */;const p0=y0?y0+.0025:-.0055,p1=y0+h-.0025;dk.push(on(f,Bx(w-.005,p1-p0,.007,cx,(p0+p1)/2,.0005)))/* the panel: 2.5 mm in under the frame all round, its back 4 mm into the wall */;
              [[cx-w/2+fw/2,(yb+y0+h)/2,fw,y0+h-yb],[cx+w/2-fw/2,(yb+y0+h)/2,fw,y0+h-yb],[cx,y0+h-fw/2,w-2*fw,fw],[cx,(yb+y0+fw)/2,w-2*fw,y0+fw-yb]].forEach(([x,y,a,b])=>wh.push(on(f,Bx(a,b,.0105,x,y,-.00375))));
              const lw=(w-fw*(lv+1))/lv,ih=h-2*fw;for(let i=0;i<lv;i++){const x0=cx-w/2+fw+i*(lw+fw);if(i)wh.push(on(f,Bx(fw,ih,.0105,x0-fw/2,y0+h/2,-.00375)));
                if(xb){const L=Math.hypot(lw,ih),an=Math.atan2(ih,lw);[an,-an].forEach(r=>wh.push(on(f,Bx(L,.006,.0058,x0+lw/2,y0+h/2,-.0029,r))))}}};
            add(X([[-W/2,0],[W/2,0],...pf.slice().reverse()],-D/2,D/2),'#b8322a',bx,.034,bz);
            door(0,0,0,.1,.115,2,1);door(0,0,%(hl)s,.044,%(hh)s,1,1);[2,3].forEach(f=>[-.065,.065].forEach(u=>door(f,u,.055,.034,.04,1,0)));
            [-1,1].forEach(e=>{wh.push(X(band(pf,-.0135,.003),e<0?-D/2-.0115:D/2-.002,e<0?-D/2+.002:D/2+.0115));[-1,1].forEach(s=>wh.push(Bx(.014,Hw+.003,.014,s*W/2,Hw/2-.0015,e*D/2)))});%(cup)s
            [[rf,'#5d6166'],[wh,'#f2efe6'],[dk,'#7e231d']].forEach(([G,c])=>add(BGU.mergeGeometries(G.map(q=>q.index?q.toNonIndexed():q)),c,bx,.034,bz))}
