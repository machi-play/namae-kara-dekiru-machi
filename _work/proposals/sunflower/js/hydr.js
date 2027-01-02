{at:'@AT@',n:@N@,
      /* a hydrangea bush (ガクアジサイの園芸種、手まり咲き) as along a Japanese temple path or garden fence (after 鎌倉・箱根のあじさいの道): about chest high on a person,
         several stems from the ground branching up, broad oval toothed dark-green leaves in opposite pairs at the joints, and at the stem ends big round flower heads,
         each a ball of many small four-petalled florets, blue, violet or pink by the soil, a little paler toward the edges, of different sizes and tilts, the lower ones
         sitting partly in the leaves; the colour changes along the row. Spring: the leafy bush only, smaller; autumn: the heads faded to dusky pink-brown (秋色あじさい);
         winter: bare stems with a few dry heads. Smooth-shaded; a flower head is one merged geometry in vertex colours. col: this bush's flower colour */
      LF:null,FT:null,
      /* the templates, made once: a leaf (a broad oval with small teeth round its edge, folded a little along the midrib, base at the origin, pointing along +x)
         and a floret (four rounded petals in a shallow dish, facing +y) */
      tpl(){if(this.LF)return;const fan=(n,f,y)=>{const g=new THREE.CircleGeometry(1,n).rotateX(-Math.PI/2),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),a=Math.atan2(-z,x),[u,v]=f(a,Math.hypot(x,z));p.setXYZ(i,u,y(u,v),-v)}g.deleteAttribute('uv');g.computeVertexNormals();return g.toNonIndexed()};
        this.LF=fan(36,(a,r)=>{const t=r*(1+.06*Math.abs(Math.sin(a*9)));return [(Math.cos(a)*t+1)*.5,Math.sin(a)*t*.32]},(x,z)=>-.9*z*z-.12*x*x);
        this.FT=fan(16,(a,r)=>{const t=r*(.5+.5*Math.pow(Math.abs(Math.cos(a*2)),.6));return [Math.cos(a)*t,Math.sin(a)*t]},(x,z)=>.25*(x*x+z*z))},
      vc(g,o){put(g,'#ffffff',Object.assign({vertexColors:true,flatShading:false},o))},
      /* one flower head: a ball of radius R at (cx,cy,cz), its florets spread evenly over it (a golden-angle spiral, turned by the head's own tilt), each facing out,
         with a darker core ball under them so no gap shows through; fc: the head's colour */
      head(cx,cy,cz,R,fc,q){const G=[],Q=new THREE.Quaternion().setFromEuler(new THREE.Euler(q()*.6,q()*6.28,q()*.6)),n=Math.round(64*R/.022),U=new THREE.Vector3(0,1,0),
          tint=(g,c)=>{const a=new Float32Array(g.attributes.position.count*3);for(let i=0;i<a.length;i+=3)c.toArray(a,i);g.setAttribute('color',new THREE.BufferAttribute(a,3));return g};
        for(let i=0;i<n;i++){const y=1-2*(i+.5)/n,r=Math.sqrt(1-y*y),a=i*2.39996,d=new THREE.Vector3(Math.cos(a)*r,y,Math.sin(a)*r).applyQuaternion(Q),
            c=new THREE.Color(mix(mix(fc,'#9a6fd8',.22*q()),'#ffffff',.06+.22*Math.max(0,.4-d.y)+.12*q())).multiplyScalar(.9+.18*q());
          G.push(tint(this.FT.clone().scale(R*.3,R*.3,R*.3).rotateY(q()*6.28).applyQuaternion(new THREE.Quaternion().setFromUnitVectors(U,d)).translate(cx+d.x*R,cy+d.y*R,cz+d.z*R),c))}
        G.push(tint(new THREE.SphereGeometry(R*.86,10,7).toNonIndexed().translate(cx,cy,cz),new THREE.Color(mix(fc,'#1e2a30',.62))));G.forEach(g=>g.deleteAttribute('uv'));this.vc(BGU.mergeGeometries(G))},
      leaf(x,y,z,s,yaw,dip,col){put(this.LF.clone().scale(s,s,s).rotateZ(-dip).rotateY(yaw).translate(x,y,z),col,{flatShading:false,side:THREE.DoubleSide})},
      bush(x,y,z,col,q){this.tpl();const S=T.season,w=S==='冬',sp=S==='春',a0=q()*6.28,h=sp?.09:.12,ns=6,tips=[];
        /* the stems: from the ground, leaning out, each with a short side branch */
        for(let k=0;k<ns;k++){const a=a0+k*6.28/ns+.3*q(),o=(.045+.02*q()),hh=h*(.62+.38*q())*(k<2?1.08:1),b=[x+Math.cos(a)*.006,y-.008,z+Math.sin(a)*.006],e=[x+Math.cos(a)*o,y+hh,z+Math.sin(a)*o];
          gRod(b,e,.0034,w?'#8a6a50':'#6d6b45',6);tips.push([e,a,hh])}
        if(w){tips.slice(0,2).forEach(([e])=>this.head(e[0],e[1]+.012,e[2],.018,'#a8927a',q));return}
        /* the leaves: opposite pairs at three joints up each stem, each pair turned a quarter from the one below (decussate), drooping a little */
        const lc=S==='秋'?['#4d6a34','#5a7438']:['#2f6630','#3a7536'];
        tips.forEach(([e,a],k)=>{[.3,.5,.7,.88].forEach((t,j)=>{const p=[x+(e[0]-x)*t,y+(e[1]-y)*t,z+(e[2]-z)*t],yw=a+(j%2?0:Math.PI/2);
          [0,Math.PI].forEach(f=>this.leaf(p[0],p[1],p[2],(.05-.012*t)*(sp?.8:1),-(yw+f),.15+.25*t,lc[(k+j)%2]))})});
        put(new THREE.SphereGeometry(.05,10,7).scale(1,.7,1).translate(x,y+h*.5,z),'#24502a',{flatShading:false});
        if(sp)return;const fc=S==='秋'?mix(col,'#8a6a5a',.55):col;
        tips.forEach(([e,a,hh],k)=>{const R=(.018+.008*q())*(k<2?1.1:1);this.head(e[0]+Math.cos(a)*R*.4,e[1]+R*.35,e[2]+Math.sin(a)*R*.4,R,fc,q)})},
      draw(s,x0,ty,z0,q){const K=this,P=['#4f78d8','#8a62d0','#5f9ae0','#d27ab8','#9a6fd8'];@DRAW@}}
