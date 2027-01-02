      /* a garden rose as grown in a formal rose garden (hybrid teas and floribundas): a low, loose mass of leaves on short visible canes, with the open blooms
         all over its top and outer face. The leaves are small clumps kept wholly inside an outline (an ellipsoid RX wide, RY high, its middle CY up);
         each bloom stands on that outline, a little proud of it, facing out and up, so no bloom is ever inside the leaves. In winter the pruned canes of bush(). */
      rose(x,y,z,col,q){const S=T.season,RX=.04,RY=.026,CY=.04,a0=q()*6.28;if(S==='冬'){this.bush(x,y,z,col,q);return}
        for(let k=0;k<5;k++){const a=a0+k*1.26+.2*q();gRod([x+Math.cos(a)*.004,y-.006,z+Math.sin(a)*.004],[x+Math.cos(a)*.02,y+CY-.004,z+Math.sin(a)*.02],.0022,'#4f5a30',5)}
        /* six low clumps in a ring and three on top, each inside the outline */
        const G=['#3d6e34','#35632f','#47793a'];
        for(let k=0;k<9;k++){const top=k>5,a=a0+(top?k*2.09+.5:k*1.047),d=top?.01:.022;this.sph(top?.016:.015,x+Math.cos(a)*d,y+CY+(top?.006:-.006),z+Math.sin(a)*d,G[k%3],.8)}
        /* the blooms, spread evenly over the outline from a little above its widest ring to its top: base on the outline, cup along its normal tipped toward the sky,
           each on a short stalk from inside the leaves */
        const n=S==='夏'?3:S==='秋'?8:10,e0=Math.sin(.25);
        for(let k=0;k<n;k++){const e=Math.asin(e0+(1-e0)*(k+.5)/n),a=a0+k*2.4+.25*q(),dx=Math.cos(e)*Math.cos(a),dy=Math.sin(e),dz=Math.cos(e)*Math.sin(a),
            m=new THREE.Vector3(dx/RX,dy/RY+.45/Math.max(RX,RY),dz/RX).normalize();
          const bx=x+dx*RX+m.x*.001,by=y+CY+dy*RY+m.y*.001,bz=z+dz*RX+m.z*.001;gRod([bx-m.x*.018,by-m.y*.018,bz-m.z*.018],[bx,by,bz],.0013,'#4f5a30',4);
          this.bloom(bx,by,bz,[m.x,m.y,m.z],k%2?mix(col,'#ffffff',.12):col,1.05,0)}},
      /* the rose garden with its walks (after 神代植物公園 ばら園 and 旧古河庭園): on each lot of the garden two stone-edged beds of roses, a gravel walk between them
         (under the arch), across both ends and down both sides, edged with low stones against the lawn. A walk runs on to the lot's edge where the street
         or the next lot of the garden is, so the walks join the pavement and each other. One visitor strolls on a walk of each lot, never into a bed or the arch */
      garden3(s,x0,ty,z0,q,P){const K=this,c=s.c,
          /* the side (a,b) opens onto the street, the next lot of the garden or the way in to the garden (ZPATH from this lot), at the same height */
          open=(a,b)=>{const n=C[c.i+a]?.[c.j+b];return !!n&&Math.abs(topY(n)-topY(c))<.01&&(n.t==='road'||gdnSpots().has(n)||ZPATH.some(z=>z.c===n&&n.i+z.e[0]===c.i&&n.j+z.e[1]===c.j))},
          XL=open(-1,0)?.5:.46,XR=open(1,0)?.5:.46,ZL=open(0,-1)?.5:.47,ZR=open(0,1)?.5:.47,
          beds=[-1,1].filter(e=>[-.13,0,.13].every(u=>[-.36,-.18,0,.18,.36].every(v=>gdnFree(x0+e*.21+u,z0+v,.02))));
        beds.forEach(e=>{const bx=x0+e*.21,cl=e>0?P[(c.i*3+c.j)%5]:P[(c.i+c.j*3+1)%5];
          /* the bed: a low stone edging (four kerbs, 12 mm proud) round soil 8 mm proud, the roses standing on the soil */
          [-1,1].forEach(f=>{put(new THREE.BoxGeometry(.012,.024,.72).translate(bx+f*.124,ty,z0),'#c9bba2');put(new THREE.BoxGeometry(.236,.024,.012).translate(bx,ty,z0+f*.354),'#c9bba2')});
          put(new THREE.BoxGeometry(.235,.018,.695).translate(bx,ty-.001,z0),'#6b4a33');
          [-.055,.055].forEach(u=>[-.27,-.09,.09,.27].forEach(v=>K.rose(bx+u,ty+.008,z0+v,cl,q)))});
        /* the walks [u0,u1,v0,v1] from the lot's middle: between the beds, across both ends and down both sides, the gravel right up to the beds' kerbs on
           every side (cut 2 mm into them), as in a formal rose garden; a stone edging 8 mm wide round them on the lawn. Laid as one surface on a grid split at every edge
           (walk 10 mm proud, as the town's footpath, under the beds' 12 mm kerbs; edging 14 mm): a top over each cell and a face down where the next cell is lower
           (the lawn, 2 mm into it) or at the lot's edge (half a millimetre inside it, so it never lies on the next lot's), none where it tucks under a kerb */
        const WK=[[-.09,.09,-ZL,ZR],[-XL,XR,.3,ZR],[-XL,XR,-ZL,-.3],[.3,XR,-ZL,ZR],[-XL,-.3,-ZL,ZR]],E=.008,
          BD=beds.map(e=>[e*.21-.128,e*.21+.128,-.358,.358]),inR=(r,u,v)=>u>r[0]&&u<r[1]&&v>r[2]&&v<r[3],
          cut=A=>[...new Set(A.map(w=>Math.min(.5,Math.max(-.5,w))))].sort((a,b)=>a-b),
          us=cut([...WK,...BD].flatMap(r=>[r[0],r[1],r[0]-E,r[1]+E])),vs=cut([...WK,...BD].flatMap(r=>[r[2],r[3],r[2]-E,r[3]+E])),
          /* a cell's kind: -1 a bed, 0 lawn, 1 walk, 2 edging; none on a flight of steps */
          kind=(u,v)=>{if(BD.some(r=>inR(r,u,v)))return -1;const t=WK.some(r=>inR(r,u,v))?1:WK.some(r=>inR([r[0]-E,r[1]+E,r[2]-E,r[3]+E],u,v))?2:0;
            return t&&[[-1,-1],[-1,1],[1,-1],[1,1],[0,0]].some(([a,b])=>onSteps(x0+u+a*.004,z0+v+b*.004,.001))?0:t},
          KD=us.slice(1).map((u,i)=>vs.slice(1).map((v,j)=>kind((us[i]+u)/2,(vs[j]+v)/2))),HT=[-.002,.01,.014],V=[[],[],[]],
          quad=(k,a,b,c,d)=>V[k].push(...a,...b,...c,...a,...c,...d);
        KD.forEach((col,i)=>col.forEach((k,j)=>{if(k<1)return;const u0=x0+us[i],u1=x0+us[i+1],v0=z0+vs[j],v1=z0+vs[j+1],y=ty+HT[k];
          quad(k,[u0,y,v0],[u0,y,v1],[u1,y,v1],[u1,y,v0]);
          /* the face down on each side where the neighbouring cell is lower, or the lot ends there */
          const I=.0005;[KD[i-1]?.[j],KD[i+1]?.[j],col[j-1],col[j+1]].forEach((n,s)=>{if(n!==undefined&&(n<0||n>=k))return;
            const o=n===undefined?I:0,y0=ty+HT[n??0],[A,B]=[[[u0+o,v1],[u0+o,v0]],[[u1-o,v0],[u1-o,v1]],[[u0,v0+o],[u1,v0+o]],[[u1,v1-o],[u0,v1-o]]][s];
            quad(k,[A[0],y0,A[1]],[A[0],y,A[1]],[B[0],y,B[1]],[B[0],y0,B[1]])})}));
        [1,2].forEach(k=>{if(!V[k].length)return;const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(V[k],3));g.computeVertexNormals();put(g,k===1?'#dbc69e':'#a58262')});
        /* the arch stands over the walk between the beds at the head of the beds, its four posts on the walk, its roses inside the lot */
        const arch=(c.i+c.j)%2===0&&[-1,1].every(e=>[-1,1].every(f=>gdnFree(x0+e*.075,z0-.405+f*.055,.03)));if(arch)K.arch(x0,ty,z0-.405,0,q);
        /* the visitor: a walk of the lot chosen by the town's own seed, walked to and fro along its middle line */
        const r=rng((T.seed^0x7e57)+c.i*977+c.j*131),LN=[[0,-ZL+.04,0,ZR-.04],[.42,-.4,.42,.4],[-.42,-.4,-.42,.4]].concat(arch?[]:[[-.4,-.435,.4,-.435]],[[-.4,.435,.4,.435]]),
          w=LN[Math.floor(r()*LN.length)];
        if([0,.25,.5,.75,1].every(f=>!onSteps(x0+w[0]+(w[2]-w[0])*f,z0+w[1]+(w[3]-w[1])*f,.04)))K.walker(x0,ty+.01,z0,w,['#e07a5f','#3d78b0','#f2a65a','#e86f9a','#69db7c','#ffb400'][Math.floor(r()*6)],.8,r())},
      /* one of the town's people (two legs, a body, a head), its soles on the walk at y; it walks from (u0,v0) to (u1,v1) about the lot's middle (x0,z0) at a stroll,
         pauses at each end to look at the roses, and walks back, its legs swinging. ph: where in its round it starts */
      walker(x0,y,z0,[u0,v0,u1,v1],col,sc,ph){const o=new THREE.Group();o.position.set(x0,y-.028,z0);world.add(o);
        const p=new THREE.Group();p.userData.person=1;o.add(p);const lg=mat(mix(col,'#2b2e36',.55)),LG=[-1,1].map(e=>{const h=new THREE.Group();h.position.set(e*.014*sc,.028+.05*sc,0);
          const l=new THREE.Mesh(new THREE.CylinderGeometry(.011*sc,.012*sc,.05*sc,6),lg);l.position.y=-.025*sc;l.castShadow=true;h.add(l);p.add(h);return h});
        const b=new THREE.Mesh(new THREE.CapsuleGeometry(.033*sc,.045*sc,3,8),mat(col));b.position.y=.028+.085*sc;const hd=new THREE.Mesh(SPH(.032*sc,10,8),mat('#f1c9a5'));hd.position.y=.028+.17*sc;
        b.castShadow=hd.castShadow=true;p.add(b,hd);
        const len=Math.hypot(u1-u0,v1-v0),go=len/.035,st=3,per=2*(go+st),yaw=Math.atan2(u1-u0,v1-v0);
        anim.push(t=>{const f=(t/1000+ph*per)%per,back=f>=go+st,g=back?f-go-st:f,w=Math.min(1,Math.max(0,(g-st)/go)),k=back?1-w:w,moving=g>st&&w<1;
          p.position.set(u0+(u1-u0)*k,0,v0+(v1-v0)*k);p.rotation.y=back?yaw+Math.PI:yaw;const sw=moving?Math.sin(k*len*90)*.45:0;LG[0].rotation.x=sw;LG[1].rotation.x=-sw});
        anim[anim.length-1](0)},
