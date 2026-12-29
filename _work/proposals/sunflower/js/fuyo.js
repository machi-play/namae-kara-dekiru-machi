{at:'@AT@',n:@N@,
      /* フヨウ (Hibiscus mutabilis) as grown in Japan: a loose deciduous shrub about as tall as a person from several stems, big soft grey-green leaves
         with three to five pointed lobes (like a maple's) on long stalks, and big open five-petalled flowers, pale pink or white, each with the yellow-tipped
         column standing out of its middle; flowers from late summer into autumn (a few in summer, many in autumn), each lasting a day. Spring: a smaller
         leafy shrub; winter: bare stems. Smooth-shaded; the flowers in vertex colours (so 酔芙蓉 can turn from white to pink through the day without a
         material of its own), the leaves two-sided. fc(k): the colour of the shrub's k-th flower */
      LF:null,FL:null,LP:null,
      /* the templates, made once: a leaf (five lobes, the middle three longest, a little cupped, base at the origin, pointing along +x)
         and a flower (five broad overlapping petals in a shallow dish, base at the origin, opening along +y) */
      tpl(){if(this.LF)return;const fan=(f,y,n)=>{const g=new THREE.CircleGeometry(1,n).rotateX(-Math.PI/2),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),a=Math.atan2(-z,x),r=f(a<0?a+6.283:a);p.setXYZ(i,x*r,0,z*r);p.setY(i,y(x*r,z*r))}g.computeVertexNormals();return g};
        this.LF=fan(a=>(.42+.58*Math.pow(Math.abs(Math.cos(a*2.5)),.7))*(1-.35*Math.min(a,6.283-a)/Math.PI),(x,z)=>-.12*z*z-.06*x*x,40).translate(.273,0,0);
        /* LP: points over the leaf (its outline, and two rings between it and the middle), to keep each leaf out of the flowers' room */
        {const P=this.LF.attributes.position,c=new THREE.Vector3().fromBufferAttribute(P,0);this.LP=[c];for(let i=1;i<P.count;i++){const v=new THREE.Vector3().fromBufferAttribute(P,i);this.LP.push(v,c.clone().lerp(v,.33),c.clone().lerp(v,.66))}}
        this.FL=fan(a=>.62+.38*Math.pow(Math.abs(Math.cos(a*2.5)),.45),(x,z)=>.3*(x*x+z*z),50)},
      vc(g,col,o){const n=g.attributes.position.count,c=new THREE.Color(col),a=new Float32Array(n*3);for(let i=0;i<n;i++)c.toArray(a,i*3);g.setAttribute('color',new THREE.BufferAttribute(a,3));put(g,'#ffffff',Object.assign({vertexColors:true,flatShading:false},o))},
      /* one leaf of length s at the end of a stalk from (x,y,z), pointing out along yaw, tipped by dip */
      leaf(x,y,z,s,yaw,dip,col){put(this.LF.clone().scale(s,s,s).rotateZ(-dip).rotateY(yaw).translate(x,y,z),col,{flatShading:false,side:THREE.DoubleSide})},
      /* one flower of radius r with its base at (x,y,z), opening along d: the petal dish, and the column with its yellow tip */
      flower(x,y,z,d,r,col){const Q=new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),new THREE.Vector3(...d).normalize());
        this.vc(this.FL.clone().scale(r,r,r).rotateY(d[0]*7.1+d[2]*3.3).applyQuaternion(Q).translate(x,y,z),col,{side:THREE.DoubleSide});
        this.vc(new THREE.CylinderGeometry(.0016,.0022,.012,6).translate(0,.006,0).applyQuaternion(Q).translate(x,y,z),'#f4f1e4');
        const t=new THREE.Vector3(0,.0125,0).applyQuaternion(Q);this.vc(new THREE.SphereGeometry(.0032,8,6).translate(x+t.x,y+t.y,z+t.z),'#f2cf4a')},
      /* the shrub at (x,z) on the ground y, its height about h (O.nb: the other shrubs of its row [[x,z],..], O.wall: the side [a,b] a house wall is on, so no flower faces into them).
         No green ball: the shrub is woody stems and leaves only, as a real 芙蓉 is. Six stems fan out from the ground round a middle one, each with two side twigs;
         big lobed leaves stand out on short stalks along the upper part of every stem and twig, crowded toward the tips, the inner and lower ones darker, so the branches
         show between them where the shrub is sparse. The flowers (late summer and autumn) open at the branch tips on the outside and top, as a real 芙蓉's do: each on a
         short green stalk from a tip, facing out and up, its dish clear of every stem and twig, with nothing of the shrub (or the next shrub, or another flower) in front of it.
         A leaf that would reach into the room round or in front of a flower is turned another way (after four tries a smaller one, after seven left off), so no leaf or stem
         ever touches or covers a petal */
      bush(x,y,z,q,fc,S=1,O={}){this.tpl();const se=T.season,a0=q()*6.28,h=(se==='春'?.62:1)*.23*S,ns=6,V3=THREE.Vector3,f=se==='春'?.8:1,
          RD=[],TP=[],ND=[],rod=(a,b,r,n)=>{gRod(a,b,r,'#8a7c5c',n);RD.push([a,b,r])},at=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t],
          /* leaf nodes along a stem or twig from a to b: n leaves at each fraction t of it */
          nodes=(a,b,ts,n)=>ts.forEach(t=>{for(let i=0;i<n;i++)ND.push([at(a,b,t),i,n,t===1])});
        /* the stems: six fanning out (to m half way, then to the tip e), the middle one straight up; two side twigs on each of the six */
        for(let k=0;k<=ns;k++){const c=k===ns,a=a0+k*6.28/ns+.3*q(),sp=c?.008*S:(.05+.03*q())*S,hh=c?h*.9:h*(.62+.25*q()),sd=k%2?1:-1,
            b=[x+Math.cos(a)*.006*!c,y-.008,z+Math.sin(a)*.006*!c],m=[x+Math.cos(a)*sp*.45,y+hh*.5,z+Math.sin(a)*sp*.45],e=[x+Math.cos(a)*sp,y+hh,z+Math.sin(a)*sp];
          rod(b,m,(c?.0036:.0042)*S,6);rod(m,e,(c?.0028:.0032)*S,6);TP.push([e,c?[0,1,0]:[e[0]-m[0],e[1]-m[1],e[2]-m[2]],0]);nodes(m,e,[.2,.42,.64,.84],2);nodes(m,e,[1],3);if(!c)nodes(b,m,[.7,.92],1);
          if(c)continue;
          const s1=at(m,e,.45),a1=a+.75*sd,t1=[s1[0]+Math.cos(a1)*.034*S,s1[1]+.034*S,s1[2]+Math.sin(a1)*.034*S],a2=a-.8*sd,t2=[m[0]+Math.cos(a2)*.04*S,m[1]+.016*S,m[2]+Math.sin(a2)*.04*S];
          rod(s1,t1,.0022*S,5);rod(m,t2,.0022*S,5);TP.push([t1,[t1[0]-s1[0],t1[1]-s1[1],t1[2]-s1[2]],0],[t2,[t2[0]-m[0],t2[1]-m[1],t2[2]-m[2]],1]);
          nodes(s1,t1,[.4,.7],1);nodes(s1,t1,[1],3);nodes(m,t2,[.4,.7],1);nodes(m,t2,[1],3)}
        if(se==='冬')return;
        /* the flowers' places first: o its base, d the way it faces, r its size, p the tip it grows from. Tried on the stem tips, the middle one, the upper twigs and
           (in autumn) the lower twigs in turn; a place is kept when its dish is clear of every stem and twig and of every flower already placed, and nothing of the shrub,
           the next shrub or another flower is in front of it */
        const F=[];if(se!=='春'){const nf=se==='夏'?4:18,ORD=[...TP.map((t,k)=>[t,k]).filter(([t,k])=>k%3===0),...TP.map((t,k)=>[t,k]).filter(([t,k])=>k%3===1),...(se==='秋'?TP.map((t,k)=>[t,k]).filter(([t,k])=>k%3===2):[])].map(([t])=>t),
            nb=(O.nb||[]).map(([u,w])=>[new V3(u,y+h*.6,w),.17*S]),
            room=(g,p)=>{const vx=p.x-g.o.x,vy=p.y-g.o.y,vz=p.z-g.o.z,al=vx*g.d.x+vy*g.d.y+vz*g.d.z;return al>-.006*S&&al<.15&&vx*vx+vy*vy+vz*vz-al*al<(g.r+.004*S)**2},
            /* points along every stem and twig (every 4 mm), to keep them out of a flower's dish and the room in front of it */
            RP=RD.flatMap(([a,b,r])=>{const n=Math.ceil(Math.hypot(b[0]-a[0],b[1]-a[1],b[2]-a[2])/.004)+1;return Array.from({length:n},(_,i)=>[new V3(...at(a,b,i/(n-1))),r])});
          for(let k=0;k<nf&&k<ORD.length;k++){const [tp,td]=ORD[k],P=new V3(...tp),bd=new V3(...td).normalize(),ow=new V3(P.x-x,0,P.z-z);if(ow.lengthSq()>1e-8)ow.normalize();
            for(let tr=0;tr<16;tr++){const d=bd.clone().multiplyScalar(.6).addScaledVector(ow,.5).add(new V3((q()-.5)*.7,.6+.6*q(),(q()-.5)*.7)).normalize();if(d.y<.15)continue;
              const r=(.035+.006*q())*S,o=P.clone().addScaledVector(d,.012*S),s1=new V3().crossVectors(d,Math.abs(d.y)>.9?new V3(1,0,0):new V3(0,1,0)).normalize(),s2=new V3().crossVectors(d,s1),rim=[o];
              for(let i=0;i<24;i++){const ph=i*.2618;rim.push(o.clone().addScaledVector(s1,Math.cos(ph)*r).addScaledVector(s2,Math.sin(ph)*r).addScaledVector(d,.3*r),o.clone().addScaledVector(s1,Math.cos(ph)*r*.5).addScaledVector(s2,Math.sin(ph)*r*.5).addScaledVector(d,.075*r))}
              const g={o,d,r};
              if(o.y<y+.05*S||O.wall&&d.x*O.wall[0]+d.z*O.wall[1]>.5)continue;
              if(nb.some(([c,R])=>{const v=c.clone().sub(o),al=v.dot(d);return al+R>0&&al<.15+R&&Math.sqrt(Math.max(0,v.lengthSq()-al*al))<r+.004*S+Math.sqrt(Math.max(0,R*R-Math.max(0,-al)**2))}))continue;
              if(RP.some(([p,rr])=>room(g,p)||rim.some(m=>m.distanceTo(p)<rr+.003*S)))continue;
              if(!F.every(G=>G.o.distanceTo(o)>(G.r+r)*.8&&!rim.some(p=>room(G,p))&&!G.rim.some(p=>room(g,p))))continue;
              F.push({o,d,r,P,rim,k});break}}}
        /* the leaves at the nodes, each on a short stalk, pointing out from the middle (the n leaves of a node spread round it), drooping more the lower they are;
           each kept out of the room round and in front of every flower (behind its dish 12 mm, in front of it 20 cm, out to its rim and 6 mm more) */
        const LP=this.LP,mt=new THREE.Matrix4(),mr=new THREE.Matrix4(),p=new V3(),clear=()=>LP.every(l=>{p.copy(l).applyMatrix4(mt);return F.every(({o,d,r})=>{const vx=p.x-o.x,vy=p.y-o.y,vz=p.z-o.z,al=vx*d.x+vy*d.y+vz*d.z;
          return al<-.012*S||al>.2||vx*vx+vy*vy+vz*vz-al*al>(r+.006*S)**2})});
        ND.forEach(([nd,i,n,tip],k)=>{const hz=Math.hypot(nd[0]-x,nd[2]-z),ph=hz>.004?Math.atan2(nd[2]-z,nd[0]-x):a0+k*2.39996,u=Math.min(1,(nd[1]-y)/h),inner=hz<.042*S||u<.45;
          for(let tr=0;tr<7;tr++){const a=ph+(n>1?(i-(n-1)/2)*(tip?1.5:2.2):0)+(q()-.5)*(tr?2.4:.9),s=(.038+.012*q())*S*f*(tr>3?.75:1),dip=.5-.55*u+.3*(q()-.5)+(tr>3?.2:0),
              bs=[nd[0]+Math.cos(a)*.006*S,nd[1]+.002*S,nd[2]+Math.sin(a)*.006*S];
            if(F.length){mt.makeTranslation(bs[0],bs[1],bs[2]).multiply(mr.makeRotationY(-a)).multiply(mr.makeRotationZ(-dip)).multiply(mr.makeScale(s,s,s));if(!clear())continue}
            gRod(nd,bs,.0011*S,'#7d8f4e',4);this.leaf(bs[0],bs[1],bs[2],s,-a,dip,u<.3||hz<.025*S?(k%2?'#5b8443':'#628a47'):inner?(k%2?'#6f9550':'#668c49'):(k%3?'#7aa05a':'#86ab66'));break}});
        /* the flowers, each on its stalk from its tip to just behind its dish */
        F.forEach(({o,d,r,P,k})=>{gRod([P.x,P.y,P.z],[o.x-d.x*.0005,o.y-d.y*.0005,o.z-d.z*.0005],.0017*S,'#6f8a4a',5);this.flower(o.x,o.y,o.z,[d.x,d.y,d.z],r,fc(k,q))})},
      draw(s,x0,ty,z0,q){const K=this;@DRAW@}}
