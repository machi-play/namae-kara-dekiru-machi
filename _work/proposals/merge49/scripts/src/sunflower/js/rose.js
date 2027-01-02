{at:'@AT@',n:@N@,
      /* roses as grown in Japan: bushes about knee to waist high, each a few smooth rounded masses of leaves on short canes that stand on the soil, with cup-shaped blooms
         (red, pink, white, yellow) set into the top of the leaves, in spring and again in autumn; in summer a bloom or two, in winter pruned back to short brown canes.
         Everything is smooth-shaded: round leaf masses (sph) and blooms of an open cup of outer petals round a domed heart (bloom); col: the bush's bloom colour */
      sph(r,x,y,z,col,sy=1){put(new THREE.SphereGeometry(r,12,8).scale(1,sy,1).translate(x,y,z),col,{flatShading:false})},
      /* one bloom whose base sits at (x,y,z) on a leaf mass, opening along the surface's outward direction d (tilted toward the sky by up) */
      bloom(x,y,z,d,col,s=1,up=.8){const n=new THREE.Vector3(d[0],d[1]+up,d[2]).normalize(),Q=new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),n),
          P=[[.0015,0],[.006,.0015],[.0098,.0055],[.0118,.0098],[.0112,.0132]].map(([r,h])=>new THREE.Vector2(r*s,h*s));
        put(new THREE.LatheGeometry(P,9).applyQuaternion(Q).translate(x,y,z),mix(col,'#ffffff',.18),{flatShading:false,side:THREE.DoubleSide});
        const c=new THREE.Vector3(0,.0102*s,0).applyQuaternion(Q);put(new THREE.SphereGeometry(.0074*s,8,6).scale(1,.8,1).applyQuaternion(Q).translate(x+c.x,y+c.y,z+c.z),col,{flatShading:false})},
      /* blooms on the upper part of a leaf mass of radius r at (cx,cy,cz): each base just inside the leaves, so the cup rises out of them */
      blooms(cx,cy,cz,r,sy,n,col,q,s=.8){const a0=q()*6.28;for(let k=0;k<n;k++){const a=a0+k*2.4+.3*q(),e=.45+.75*q(),d=[Math.cos(a)*Math.cos(e),Math.sin(e),Math.sin(a)*Math.cos(e)];
          this.bloom(cx+d[0]*r*.9,cy+d[1]*r*sy*.9,cz+d[2]*r*.9,d,k%2?mix(col,'#ffffff',.12):col,s)}},
      bush(x,y,z,col,q,s=1){const S=T.season,a0=q()*6.28;
        if(S==='冬'){for(let k=0;k<4;k++){const a=a0+k*1.57;gRod([x,y-.008,z],[x+Math.cos(a)*.015,y+.05*s,z+Math.sin(a)*.015],.003,'#7a5a3e',5)}return}
        /* three canes from the soil up into the leaves, the main leaf mass and two lower side masses */
        for(let k=0;k<3;k++){const a=a0+k*2.1;gRod([x+Math.cos(a)*.004,y-.006,z+Math.sin(a)*.004],[x+Math.cos(a)*.014*s,y+.03*s,z+Math.sin(a)*.014*s],.0026,'#5d4a32',5)}
        const M=[[0,.042,0,.034,'#3d6e34'],[Math.cos(a0)*.022,.034,Math.sin(a0)*.022,.025,'#47793a'],[Math.cos(a0+2.6)*.021,.033,Math.sin(a0+2.6)*.021,.024,'#35632f']];
        M.forEach(([u,h,v,r,c])=>this.sph(r*s,x+u*s,y+h*s,z+v*s,c,.86));
        const n=S==='夏'?1:4;this.blooms(x,y+.042*s,z,.034*s,.86,n,col,q,s);if(S!=='夏')[1,2].forEach(i=>this.blooms(x+M[i][0]*s,y+M[i][1]*s,z+M[i][2]*s,M[i][3]*s,.86,1,col,q,s))},
      /* climbing roses on a low white garden fence along the house: posts and two rails, the canes trained along them in a band of leaves with blooms; in winter the bare fence */
      fence(s,x0,ty,z0,q){const ax=!!s.a,o=.5-.07,L=.66,p=(t,y,dd=0)=>ax?[x0+s.a*(o-dd),y,z0+t]:[x0+t,y,z0+s.b*(o-dd)];
        if(![-L/2,0,L/2].every(t=>{const v=p(t,0);return gdnFree(v[0],v[2],.04)}))return;
        for(let k=0;k<=4;k++){const v=p(-L/2+L*k/4,ty);gRod([v[0],ty-.01,v[2]],[v[0],ty+.13,v[2]],.005,'#f1efe8',8)}
        [.05,.11].forEach(h=>{const a=p(-L/2,ty+h,.006),b=p(L/2,ty+h,.006);gRod(a,b,.004,'#f1efe8',6)});
        if(T.season==='冬')return;const C=['#d7263d','#e84a6a','#f7c6d0'][Math.floor(q()*3)],out=ax?[-s.a,0,0]:[0,0,-s.b];
        for(let k=0;k<7;k++){const t=-L/2+.05+(L-.1)*k/6,v=p(t,ty+.07+.03*q(),.028);this.sph(.03,v[0],v[1],v[2],k%2?'#3d6e34':'#47793a',.9);
          if(T.season!=='夏'||k%3===0)for(let m=0;m<2;m++){const a=(m-.5)*1.2+.3*(q()-.5),e=.3+.5*q(),d=ax?[out[0]*Math.cos(a)*Math.cos(e),Math.sin(e),Math.sin(a)*Math.cos(e)]:[Math.sin(a)*Math.cos(e),Math.sin(e),out[2]*Math.cos(a)*Math.cos(e)];
            this.bloom(v[0]+d[0]*.027,v[1]+d[1]*.027*.9,v[2]+d[2]*.027,d,m?mix(C,'#ffffff',.2):C)}}},
      /* a rose arch (バラのアーチ) over a path, made as the box arches sold for gardens: four dark iron posts, a half ring across the path over each pair of posts
         and a smaller one along each side, so from any side it is two posts under an arched top; rose leaves wrap the posts and the hoops, blooms facing out.
         (x,z): its middle on the ground at y, ry: the path's direction turned from +z; W: half its span across the path, D: half its depth along it */
      arch(x,y,z,ry,q){const W=.075,D=.055,H=.2,cr=Math.cos(ry),sr=Math.sin(ry),at=(u,w)=>[x+cr*u+sr*w,z-sr*u+cr*w],I='#4a4d52';
        [-1,1].forEach(e=>[-1,1].forEach(f=>{const p=at(e*W,f*D);gRod([p[0],y-.01,p[1]],[p[0],y+H,p[1]],.0045,I,8)}));
        [-1,1].forEach(f=>{const p=at(0,f*D);put(new THREE.TorusGeometry(W,.0045,6,20,Math.PI).rotateY(ry).translate(p[0],y+H,p[1]),I,{flatShading:false})});
        [-1,1].forEach(e=>{const p=at(e*W,0);put(new THREE.TorusGeometry(D,.0045,6,12,Math.PI).rotateY(ry+Math.PI/2).translate(p[0],y+H,p[1]),I,{flatShading:false})});
        if(T.season==='冬')return;const C=['#d7263d','#e84a6a'],pt=[];
        /* leaf masses [u,w,h]: up the four posts, over the two hoops across the path and the middle of the two along it */
        [-1,1].forEach(e=>[-1,1].forEach(f=>[.04,.1,.16].forEach(h=>pt.push([e*W,f*D,h]))));
        [-1,1].forEach(f=>{for(let k=1;k<=6;k++){const a=k/7*Math.PI;pt.push([Math.cos(a)*W,f*D,H+Math.sin(a)*W])}});[-1,1].forEach(e=>pt.push([e*W,0,H+D]));
        pt.forEach(([u,w,h],k)=>{const [px,pz]=at(u,w),r=(h<.1?.026:.022)+.004*q();this.sph(r,px,y+Math.max(h,r*.92),pz,k%2?'#3d6e34':'#47793a',.92);
          if(T.season!=='夏'||k%3===0){const l=Math.hypot(u/W,w/D)||1,nu=u/W/l,nw=w/D/l,d=[cr*nu+sr*nw,.4,-sr*nu+cr*nw],m=Math.hypot(...d);
            this.bloom(px+d[0]/m*r*.88,y+h+d[1]/m*r*.85,pz+d[2]/m*r*.88,[d[0]/m,d[1]/m,d[2]/m],C[k%2])}})},
      draw(s,x0,ty,z0,q){const K=this,P=['#d7263d','#e84a6a','#f7c6d0','#ffd43b','#fbf7ea'];@DRAW@}}
