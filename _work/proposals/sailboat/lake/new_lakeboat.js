      /* rowing boats, after the rental boats (貸しボート) of 井の頭公園 and 千鳥ヶ淵: a cream hull with a pointed, raked bow, a flat transom carrying the boat's number and a sheer that rises to the bow,
         the sides flaring out a little above a narrow vee bottom; a coloured gunwale capping the sheer; floor boards laid inside above the waterline (so the lake never shows inside the boat), three thwarts
         and a pair of oarlocks. A boat out on the water has a rower on the middle thwart, facing the stern: the blades dip and sweep aft as the rower leans back, come out feathered and swing forward again,
         and the boat surges a little on each stroke as it goes round the lake. Moored boats lie side by side, bows to the pier, their oars shipped along the thwarts. They rock only very slightly */
      const RU=[.14,.47,.8],rTop=u=>.034+.02*Math.pow(u,2.2)+.004*Math.pow(1-u,3),rKb=u=>(-.016-.006*SS(u,0,.3))*(1-.8*SS(u,.62,1)),rHw=u=>u<.45?.042+.024*Math.sin(u/.45*Math.PI/2):.066*Math.pow(Math.max(0,1-((u-.45)/.55)**2),.55),
        rX=(u,y)=>-.17+u*(.34-.028*(rTop(u)-y)/(rTop(u)-rKb(u))),rW=(u,y)=>{const t=rTop(u),kb=rKb(u),yc=kb+.006,h=rHw(u);return y>=yc?h*(.72+.28*(y-yc)/(t-yc)):h*.72*Math.max(0,(y-kb)/.006)},
        rP=(u,y,e)=>[rX(u,y),y,e*rW(u,y)],NUMT=new Map(),
        /* the hull, its gunwale cap, the floor boards and the number on the transom, in the boat's frame (bow +x, the waterline at 0) */
        rowHull=(g,col,num,body)=>{const S=14,bc=[col,body,body,'#ddd6c6'].map(c=>new THREE.Color(c)),pos=[],cl=[],cap=[],fl=[],flc=[],
            q=(A,B,C,D,o,c,oc)=>{o.push(...A,...B,...C,...A,...C,...D);if(c)for(let k=0;k<6;k++)oc.push(c.r,c.g,c.b)},rows=u=>{const t=rTop(u),yc=rKb(u)+.006;return [t,t-.006,(t-.006+yc)/2,yc,rKb(u)]};
          for(let k=0;k<S;k++){const u0=k/S,u1=(k+1)/S,a=rows(u0),b=rows(u1);
            for(let r=0;r<4;r++)[-1,1].forEach(e=>{const A=rP(u0,a[r],e),B=rP(u1,b[r],e),C=rP(u1,b[r+1],e),D=rP(u0,a[r+1],e);e<0?q(A,B,C,D,pos,bc[r],cl):q(A,D,C,B,pos,bc[r],cl)});
            [-1,1].forEach(e=>{const A=rP(u0,a[0],e),B=rP(u1,b[0],e),C=[B[0],B[1],B[2]-e*Math.min(.007,Math.abs(B[2]))],D=[A[0],A[1],A[2]-e*Math.min(.007,Math.abs(A[2]))];e>0?q(A,B,C,D,cap):q(A,D,C,B,cap)});
            for(let p=0;p<3;p++){const w0=-1+p*2/3,w1=w0+2/3,f=(u,w)=>[rX(u,.006),.006,w*rW(u,.006)];q(f(u0,w0),f(u0,w1),f(u1,w1),f(u1,w0),fl,new THREE.Color(p%2?'#b08a5e':'#a47e54'),flc)}}
          {const a=rows(0);for(let r=0;r<4;r++)q(rP(0,a[r],-1),rP(0,a[r+1],-1),rP(0,a[r+1],1),rP(0,a[r],1),pos,bc[r],cl)}
          const geo=(P,C)=>{const h=new THREE.BufferGeometry();h.setAttribute('position',new THREE.Float32BufferAttribute(P,3));if(C)h.setAttribute('color',new THREE.Float32BufferAttribute(C,3));return h};
          const hg=BGU.mergeVertices(geo(pos,cl),1e-5);hg.computeVertexNormals();const fg=geo(fl,flc);fg.computeVertexNormals();const cg=geo(cap);cg.computeVertexNormals();
          g.add(new THREE.Mesh(hg,new THREE.MeshStandardMaterial({vertexColors:true,roughness:.5,metalness:0,side:THREE.DoubleSide})),new THREE.Mesh(fg,new THREE.MeshStandardMaterial({vertexColors:true,roughness:.85,metalness:0})),new THREE.Mesh(cg,mat(col)));
          let tx=NUMT.get(num+col);if(!tx){const c=document.createElement('canvas');c.width=64;c.height=32;const t=c.getContext('2d');t.fillStyle=col;t.font='bold 28px sans-serif';t.textAlign='center';t.textBaseline='middle';t.fillText(String(num),32,17);
            tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;NUMT.set(num+col,tx)}
          const nm=new THREE.Mesh(new THREE.PlaneGeometry(.036,.018).rotateY(-Math.PI/2),new THREE.MeshStandardMaterial({map:tx,transparent:true,roughness:.6}));nm.position.set(-.1725,.017,0);g.add(nm);
          RU.forEach(u=>{const y=rTop(u)-.012;const m=new THREE.Mesh(new THREE.BoxGeometry(.03,.005,2*rW(u,y-.0025)*.985),mat('#9b7350'));m.position.set(rX(u,y),y,0);g.add(m)})},
        /* the rowing gear: oarlocks on the gunwale abaft the middle thwart; an oar (inboard .06, outboard .175, its blade in the gunwale's colour) turns about its oarlock */
        XT=rX(RU[1],rTop(RU[1])-.012),XL=XT-.035,UL=(XL+.17)/.34,YL=rTop(UL)+.008,ZL=rHw(UL)-.0035,OAR=new THREE.CylinderGeometry(.003,.003,.195,5).rotateX(Math.PI/2).translate(0,0,.0375),
        oar=(g,col)=>{const o=new THREE.Group();o.rotation.order='YXZ';o.add(new THREE.Mesh(OAR,mat('#c9a77a')),new THREE.Mesh(new THREE.BoxGeometry(.0025,.013,.045).translate(0,0,.1525),mat(col)));g.add(o);return o},
        locks=g=>[-1,1].forEach(e=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.0022,.0022,.01,5),mat('#4a4f57'));m.position.set(XL,YL-.003,e*ZL);g.add(m)}),
        /* a seated figure (the town's people: legs, a body, a head; arms added for the oars), hips at the origin, facing +x before ry */
        seat=(g,x,y,z,col,sc,ry,fy)=>{const p=new THREE.Group();p.userData.person=1;p.position.set(x,y,z);p.rotation.y=ry;g.add(p);const lg=mat(mix(col,'#2b2e36',.55)),L=y-fy+.012*sc;
          [-1,1].forEach(e=>{const th=new THREE.Mesh(new THREE.CylinderGeometry(.012*sc,.012*sc,.055*sc,6).rotateZ(Math.PI/2),lg);th.position.set(.022*sc,.012*sc,e*.014*sc);const sh=new THREE.Mesh(new THREE.CylinderGeometry(.011*sc,.012*sc,L,6),lg);sh.position.set(.048*sc,.012*sc-L/2,e*.014*sc);p.add(th,sh)});
          const tg=new THREE.Group();p.add(tg);const b=new THREE.Mesh(new THREE.CapsuleGeometry(.033*sc,.045*sc,3,8),mat(col));b.position.y=.062*sc;const h=new THREE.Mesh(SPH(.032*sc,10,8),mat('#f1c9a5'));h.position.y=.148*sc;tg.add(b,h);
          p.traverse(m=>{if(m.isMesh)m.castShadow=true});return {p,tg}},
        /* the way round the lake for the boats out on it: the shore's own shape drawn in to a fraction R of its size (moved off the middle if the pier is in the way), as large as keeps the oars .39 off the pier, the boats .5 off the moored ones,
           the hull over water 3 cm deep and the blades over water; measured along its length so a boat keeps an even pace */
        lap=(clear)=>{const O=[0,.15,-.15,.3,-.3,.45,-.45].flatMap(u=>[0,.15,-.15,.3,-.3,.45,-.45].map(v=>[u,v])).sort((p,q)=>Math.hypot(...p)-Math.hypot(...q));for(let R=.5;R>=.2;R-=.04)for(const [ou,ov] of O){const P=[];for(let k=0;k<256;k++){const t=k/256*6.283,s=rr(t)*R;P.push([cx+ax*(ou+s*Math.cos(t)),cz+az*(ov+s*Math.sin(t))])}
            if(!P.every(([x,z],k)=>{const [nx,nz]=P[(k+1)%256],dx=nx-x,dz=nz-z,l=Math.hypot(dx,dz)||1,sx=-dz/l,sz=dx/l;return clear(x,z)&&[-.25,.25].every(e=>hAt(x+sx*e,z+sz*e)<wy-.005)&&[-.17,.17].every(e=>hAt(x+dx/l*e,z+dz/l*e)<wy-.03)}))continue;
            const cum=[0];for(let k=0;k<256;k++){const [x,z]=P[k],[nx,nz]=P[(k+1)%256];cum.push(cum[k]+Math.hypot(nx-x,nz-z))}
            return {Lt:cum[256],at:s=>{s=((s%cum[256])+cum[256])%cum[256];let i=0;while(cum[i+1]<s)i++;const f=(s-cum[i])/(cum[i+1]-cum[i]),[x,z]=P[i],[nx,nz]=P[(i+1)%256];return [x+(nx-x)*f,z+(nz-z)*f,Math.atan2(-(nz-z),nx-x)]}}}return null},
        bob=(g,y,yaw,t,ph)=>{g.position.y=y+Math.sin(t*.0011+ph)*.0015;g.rotation.y=yaw;g.rotation.x=Math.sin(t*.0009+ph)*.012;g.rotation.z=Math.sin(t*.0007+ph*1.3)*.006},
        rowBoat=(x,z,yaw,col,num,ph,way)=>{const g=new THREE.Group();g.position.set(x,wy,z);g.rotation.y=yaw;g.rotation.order='YXZ';g.userData.nosnow=1;g.userData.rvStill=1;world.add(g);
          rowHull(g,col,num,'#f3eee2');locks(g);
          if(!way){/* moored: the oars shipped, lying fore and aft on the thwarts */[-1,1].forEach(e=>{const o=oar(g,col);o.rotation.set(0,Math.PI/2,Math.PI/2);o.position.set(-.1,rTop(RU[1])-.0065+.003,e*.022)});g.traverse(m=>{if(m.isMesh)m.castShadow=true});anim.push(t=>bob(g,wy,yaw,t,ph));return}
          /* under oars: the stroke (2.6 s): the drive (two fifths) sweeps the blades aft through the water, the recovery lifts them clear, feathered, and swings them forward */
          const os=[-1,1].map(e=>{const o=oar(g,col);o.position.set(XL,YL,e*ZL);return o}),sh=pick(q,['#e8554e','#3f7fbf','#f2c94c','#6aa84f','#f08a5d']),
            {tg}=seat(g,XT,rTop(RU[1])-.0095,0,sh,.8,Math.PI,.006),arm=[-1,1].map(()=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.0075,.0075,1,5).translate(0,.5,0),mat(sh));m.castShadow=true;g.add(m);return m}),
            P=2600,v0=.06,a=.55*P*.001/6.283,y0=rTop(RU[1])-.0095,PI=Math.asin(YL/.153),sw=new THREE.Vector3(),hd=new THREE.Vector3();g.traverse(m=>{if(m.isMesh)m.castShadow=true});
          anim.push(t=>{const c=(t/P+ph)%1,dr=c<.42,f=dr?c/.42:(c-.42)/.58,th=dr?.85-1.35*SS(f,0,1):-.5+1.35*SS(f,0,1),ip=dr?SS(f,0,.08)*(1-SS(f,.92,1)):0,ph2=PI-.14*(1-ip),fe=dr?0:Math.PI/2*SS(f,0,.15)*(1-SS(f,.85,1)),lean=dr?.3-.55*SS(f,0,1):-.25+.55*SS(f,0,1);
            const s=v0*(t*.001+a*Math.sin(6.283*(t/P+ph-.3)))+ph*way.Lt,[x,z,yaw]=way.at(s);g.position.x=x;g.position.z=z;bob(g,wy,yaw,t,ph);tg.rotation.z=-lean;
            os.forEach((o,i)=>{const e=i?1:-1;o.rotation.set(ph2,Math.atan2(Math.sin(th),e*Math.cos(th)),e*fe);const dx=Math.sin(th)*Math.cos(ph2),dy=-Math.sin(ph2),dz=e*Math.cos(th)*Math.cos(ph2);
              hd.set(XL-dx*.055,YL-dy*.055,e*ZL-dz*.055);sw.set(XT-Math.sin(lean)*.068,y0+Math.cos(lean)*.068,e*.024);const m=arm[i],dv=hd.clone().sub(sw);m.position.copy(sw);m.scale.y=dv.length();m.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),dv.normalize())})})};
