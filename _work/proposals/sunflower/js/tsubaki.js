{at:'@AT@',n:@N@,
      /* ヤブツバキ (Camellia japonica) as it grows in Japan: an evergreen with smooth grey bark and a dense crown of dark, glossy, leathery oval leaves all year;
         from winter into early spring single red cup-shaped flowers with a yellow tube of stamens in the middle, set among the leaves and facing out or a little down;
         a spent flower drops whole (落椿) and lies on the ground under the plant, cup up, still red. Smooth-shaded throughout; flowers in vertex colours, so the
         town's snow never whitens them (red on the snow, 雪椿), while the leaves and the moss take the snow like everything else. col: the flower red */
      bl(){return T.season==='冬'||T.season==='春'},
      /* a mass of leaves: a smooth dark ball, then leathery oval leaves laid over its surface (each a little out from the last, so no two lie in one plane) */
      mass(r,x,y,z,q,sy=1,nl=10){put(new THREE.SphereGeometry(r,12,8).scale(1,sy,1).translate(x,y,z),'#1f4429',{flatShading:false,roughness:.6});
        for(let k=0;k<nl;k++){const a=q()*6.28,e=(q()*1.5-.45),d=new THREE.Vector3(Math.cos(a)*Math.cos(e),Math.sin(e)*sy,Math.sin(a)*Math.cos(e)).normalize(),rr=r*(1.005+.05*k/nl),
            Q=new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),d.clone().lerp(new THREE.Vector3(0,1,0),.35).normalize()).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0,1,0),q()*6.28));
          put(new THREE.SphereGeometry(1,7,4).scale(.016,.0022,.009).translate(.006,0,0).applyQuaternion(Q).translate(x+Math.cos(a)*Math.cos(e)*rr,y+Math.sin(e)*r*sy*1.005,z+Math.sin(a)*Math.cos(e)*rr),k%3?'#24502e':'#336b3c',{flatShading:false,roughness:.5})}},
      vc(g,col,o){const n=g.attributes.position.count,c=new THREE.Color(col),a=new Float32Array(n*3);for(let i=0;i<n;i++)c.toArray(a,i*3);g.setAttribute('color',new THREE.BufferAttribute(a,3));put(g,'#ffffff',Object.assign({vertexColors:true,flatShading:false},o))},
      /* one flower: its base at (x,y,z), opening along d: a red cup of petals and the yellow stamen tube standing in it */
      flower(x,y,z,d,col,s=1){const Q=new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),new THREE.Vector3(...d).normalize()),
          P=[[.0012,0],[.0065,.0012],[.0105,.0048],[.0128,.0092],[.0134,.0118]].map(([r,h])=>new THREE.Vector2(r*s,h*s));
        this.vc(new THREE.LatheGeometry(P,10).applyQuaternion(Q).translate(x,y,z),col,{side:THREE.DoubleSide});
        this.vc(new THREE.CylinderGeometry(.0042*s,.0032*s,.0105*s,8).translate(0,.0058*s,0).applyQuaternion(Q).translate(x,y,z),'#f2c230')},
      /* flowers among the leaves of a mass: each base just inside the leaves, facing out or a little down */
      bloomOn(r,x,y,z,q,n,col,sy=1){for(let k=0;k<n;k++){const a=q()*6.28,e=q()*1.2-.5,d=[Math.cos(a)*Math.cos(e),Math.sin(e),Math.sin(a)*Math.cos(e)];
          this.flower(x+d[0]*r*.97,y+d[1]*r*sy*.97,z+d[2]*r*.97,[d[0],d[1]-.15,d[2]],k%5===4?mix(col,'#8a0a1e',.4):col)}},
      /* fallen flowers on the ground round (x,z) between r0 and r1: whole flowers lying cup up, each tipped a little and lifted so its rim never dips into the ground */
      fallen(x,y,z,r0,r1,n,q,col,av=[]){for(let k=0;k<n;k++){const a=q()*6.28,r=r0+(r1-r0)*Math.sqrt(q()),t=.35*q(),b=q()*6.28,d=[Math.sin(t)*Math.cos(b),Math.cos(t),Math.sin(t)*Math.sin(b)];
          const fx=x+Math.cos(a)*r,fz=z+Math.sin(a)*r;if(onSteps(fx,fz,.015)||av.some(([u,v,w])=>Math.hypot(fx-u,fz-v)<w+.016))continue;this.flower(fx,y+.0006+.0134*Math.sin(t),fz,d,k%4===3?mix(col,'#6a1020',.35):col,.95)}},
      /* a temple-garden ヤブツバキ (寺の境内): a small tree about twice a person's height, a short smooth grey trunk parting into three limbs, an egg-shaped crown
         of dark glossy leaves down to about knee height, red flowers all over it and fallen flowers on the ground under it */
      tree(x,y,z,col,q,S=1,gy=0,av=[]){const a0=q()*6.28,b=this.bl();gRod([x,y-.012,z],[x,y+.08*S,z],.011*S,'#8d8a80',8);
        for(let k=0;k<3;k++){const a=a0+k*2.1;gRod([x,y+.075*S,z],[x+Math.cos(a)*.05*S,y+.2*S,z+Math.sin(a)*.05*S],.0075*S,'#8d8a80',7)}
        const B=[[0,.3,0,.13],[.07,.22,.04,.1],[-.06,.23,.06,.1],[.02,.22,-.08,.1],[-.02,.38,-.01,.09],[.05,.33,.05,.08],[-.06,.32,-.04,.08]];
        B.forEach(([u,h,v,r])=>this.mass(r*S,x+u*S,y+h*S,z+v*S,q,.95,Math.round(26*r/.1)));if(!b)return;
        B.forEach(([u,h,v,r],i)=>this.bloomOn(r*S,x+u*S,y+h*S,z+v*S,q,i<4?9:4,col,.95));this.fallen(x,y+gy,z,.05*S,.19*S,T.season==='春'?26:16,q,col,av)},
      /* a clipped camellia hedge (椿の生垣, as the windbreak hedges of 伊豆大島): one long hedge about chest high along the side of a house, straight clipped sides and
         a rounded top, leaves all over it, flowers on its sides and the fallen flowers along its foot on both sides. Built along local x, then turned to run along the wall */
      hedge(s,x0,ty,z0,q,col){const ax=!!s.a,o=.5-.1,L=.7,D=.05,H=.13,p=t=>ax?[x0+s.a*o,z0+t]:[x0+t,z0+s.b*o];if(![-L/2,-L/4,0,L/4,L/2].every(t=>{const v=p(t);return gdnFree(v[0],v[1],.06)}))return;
        const c=p(0),V=THREE.Vector3,at=g=>(ax?g.rotateY(Math.PI/2):g).translate(c[0],ty,c[1]),lv=(x,y,z,n,k)=>{const Q=new THREE.Quaternion().setFromUnitVectors(new V(0,1,0),n.clone().lerp(new V(0,1,0),.3).normalize()).multiply(new THREE.Quaternion().setFromAxisAngle(new V(0,1,0),q()*6.28));
          put(at(new THREE.SphereGeometry(1,7,4).scale(.016,.0022,.009).translate(.006,0,0).applyQuaternion(Q).translate(x,y,z)),k%3?'#24502e':'#336b3c',{flatShading:false,roughness:.5})};
        put(at(new THREE.BoxGeometry(L,H+.006,2*D).translate(0,(H-.006)/2,0)),'#1f4429',{roughness:.6});put(at(new THREE.CylinderGeometry(D,D,L-.004,16,1).rotateZ(Math.PI/2).scale(1,.6,1).translate(0,H,0)),'#1f4429',{flatShading:false,roughness:.6});
        /* the leaves: on both sides (each a little further out than the last) and over the rounded top */
        for(let k=0;k<150;k++){const t=(q()-.5)*(L-.03),f=k/150,sd=k%2?1:-1;if(k<110)lv(t,.012+(H-.02)*q(),sd*(D+.001+.004*f),new V(0,.1,sd),k);else{const a=q()*Math.PI;lv(t,H+Math.sin(a)*D*.6*(1.02+.04*f),Math.cos(a)*D*(1.02+.04*f),new V(0,Math.sin(a),Math.cos(a)),k)}}
        if(!this.bl())return;const F=(x,y,z,d,cc,sc)=>{const g=new V(x,y,z),n=new V(...d);if(ax){g.applyAxisAngle(new V(0,1,0),Math.PI/2);n.applyAxisAngle(new V(0,1,0),Math.PI/2)}this.flower(c[0]+g.x,ty+g.y,c[1]+g.z,[n.x,n.y,n.z],cc,sc)};
        for(let k=0;k<28;k++){const t=(q()-.5)*(L-.05),sd=k%2?1:-1,y=.03+(H-.02)*q();F(t,y,sd*D*.97,[0,-.15,sd],k%5===4?mix(col,'#8a0a1e',.4):col,1)}
        [-1,1].forEach(sd=>{for(let k=0;k<8;k++){const t=(q()-.5)*(L-.04),w=D+.014+.035*q(),tt=.3*q(),b=q()*6.28,g=new V(t,0,sd*w);if(ax)g.applyAxisAngle(new V(0,1,0),Math.PI/2);if(!gdnFree(c[0]+g.x,c[1]+g.z,.015))continue;
          F(t,.0006+.0134*Math.sin(tt),sd*w,[Math.sin(tt)*Math.cos(b),Math.cos(tt),Math.sin(tt)*Math.sin(b)],col,.95)}})},
      /* a moss garden with fallen camellias (落ち椿の苔庭, as at the camellia temples of 京都): a round bed of moss on the lawn, two camellias of different sizes in it,
         a few flat stepping stones across it, and the moss scattered with fallen red flowers in the flowering months */
      moss(x0,ty,z0,q,col){const T2=[[-.14,-.08,.8],[.16,.1,.62]];if(!T2.every(([u,v,S])=>gdnFree(x0+u,z0+v,.17*S))||!gdnFree(x0,z0,.36))return;
        const sh=new THREE.Shape();for(let k=0;k<24;k++){const a=k/24*6.283,r=.38*(.9+.1*Math.sin(a*3+q()))*(.96+.04*q());sh[k?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r)}
        put(new THREE.ShapeGeometry(sh).rotateX(-Math.PI/2).translate(x0,ty+.003,z0),'#4f7a3a',{flatShading:false},false);
        const av=[];[[.02,-.3],[.06,-.16],[.0,-.02],[-.03,.13],[.04,.27]].forEach(([u,v],k)=>{const r=.042+.008*(k%2),x=x0+u+.02*q(),z=z0+v;if(T2.some(([a,b,S])=>Math.hypot(u-a,v-b)<.07*S+r))return;av.push([x,z,r]);
          put(new THREE.CylinderGeometry(r-.004,r,.012,14).scale(1,1,.8).rotateY(k).translate(x,ty+.004,z),'#a8a49a',{flatShading:false})});
        T2.forEach(([u,v])=>av.push([x0+u,z0+v,.02]));T2.forEach(([u,v,S])=>this.tree(x0+u,ty,z0+v,col,q,S,.003,av));if(this.bl())this.fallen(x0,ty+.003,z0,.2,.36,T.season==='春'?24:14,q,col,av)},
      draw(s,x0,ty,z0,q){const K=this,col=['#c8102e','#d01c3a','#b80d2a'][Math.floor(q()*3)];@DRAW@}}
