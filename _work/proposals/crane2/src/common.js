        /* [crane2] parts for the crane body: bxg a box, rg a round bar between two points (6 sides, as rod()), put merges parts of one colour into one mesh;
           truss: a lattice beam along x (a jib): chords as bars, Warren bracing zigzagging along each face, every brace ending on a chord's axis inside the chord, a little in from the chord ends (those ends sit in a root or tip box; ins may be [root,tip], 0 where the next length of the beam goes on) */
        const CQ=new THREE.Vector3(0,1,0),bxg=(w,h,d,x,y,z)=>new THREE.BoxGeometry(w,h,d).translate(x,y,z),
          rg=(a,b,r)=>{const A=new THREE.Vector3(...a),Bv=new THREE.Vector3(...b),c=new THREE.CylinderGeometry(r,r,A.distanceTo(Bv),6);c.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(CQ,Bv.clone().sub(A).normalize()));return c.translate((A.x+Bv.x)/2,(A.y+Bv.y)/2,(A.z+Bv.z)/2)},
          put=(gs,c,par=jib)=>{const m=new THREE.Mesh(BGU.mergeGeometries(gs,false),c.isMaterial?c:mat(c));m.castShadow=m.receiveShadow=true;par.add(m);return m},
          truss=({x0,x1,n,C0,C1,F,par,col,bands=[[x0,x1,col]],rc=.0042,rl=.0024,ins=.012})=>{const at=(i,x)=>{const s=(x-x0)/(x1-x0);return [x,C0[i][0]+(C1[i][0]-C0[i][0])*s,C0[i][1]+(C1[i][1]-C0[i][1])*s]},bc={},lg=[],sg=Math.sign(x1-x0),[ia,ib]=[].concat(ins,ins),xa=x0+sg*ia,xb=x1-sg*ib;
            bands.forEach(([a,b,c])=>(bc[c]=bc[c]||[]).push(...C0.map((_,i)=>rg(at(i,a),at(i,b),rc))));Object.entries(bc).forEach(([c,gs])=>put(gs,c,par));
            for(let k=0;k<n;k++){const p=xa+(xb-xa)*k/n,q=xa+(xb-xa)*(k+1)/n;F.forEach(([i,j])=>{const [u,v]=k%2?[j,i]:[i,j];lg.push(rg(at(u,p),at(v,q),rl))})}put(lg,col,par)},
          /* the operator's cab: a white base, glazing all round (lit at night), a white roof a little wider */
          cabin=(x,y,z,w,h,d)=>{put([bxg(w,h*.3,d,x,y+h*.15,z),bxg(w+.004,h*.1,d+.004,x,y+h*.95,z)],'#f1f3f5');put([bxg(w-.004,h*.6,d-.004,x,y+h*.6,z)],lit?mat(winLit,emis):mat('#3c4852',{roughness:.35}))},
          /* the mast: four square chords the whole height, and in each face a brace zigzagging from section to section (horizontals at the joints between).
             Every brace ends on a chord's axis 6 mm in from the joint, so its round end stays inside the chord (none pokes out past the chords or above the mast's top) */
          mast=(W,col)=>{const C4=[[-1,-1],[1,-1],[1,1],[-1,1]],P=mh/10,a=C4.map(([u,v])=>bxg(.012,mh,.012,cx+u*W,Y+mh/2,cz+v*W));
            for(let s=0;s<10;s++){const y0=Y+s*P;C4.forEach(([u,v],e)=>{const [c,d]=C4[(e+1)%4],p=[cx+u*W,cz+v*W],q=[cx+c*W,cz+d*W],[m,n]=s%2?[q,p]:[p,q];
              a.push(rg([m[0],y0+.006,m[1]],[n[0],y0+P-.006,n[1]],.0035));if(s)a.push(rg([p[0],y0,p[1]],[q[0],y0,q[1]],.0035))})}put(a,col,g)};
        /* a climbing frame round the mast: four corner posts, a beam round at the foot and the head, struts in to the mast's chords */
        const collar=y0=>{const P=[[-1,-1],[1,-1],[1,1],[-1,1]],a=P.map(([u,v])=>bxg(.014,.16,.014,cx+u*.058,y0+.08,cz+v*.058));
            P.forEach(([u,v],e)=>{const [c]=P[(e+1)%4];[.01,.14].forEach(h=>a.push(c===u?bxg(.008,.008,.116,cx+u*.058,y0+h,cz):bxg(.116,.008,.008,cx,y0+h,cz+v*.058)));
              [.04,.12].forEach(h=>a.push(rg([cx+u*.058,y0+h,cz+v*.058],[cx+u*.035,y0+h,cz+v*.035],.004)))});put(a,'#5d636b',g)};
        /* the slewing ring: a fixed square head on the mast, the ring above it turning with the crane */
        const slew=()=>{put([bxg(.1,.024,.1,cx,Y+mh+.012,cz)],'#5d636b',g);put([new THREE.CylinderGeometry(.044,.044,.012,16).translate(0,.03,0)],'#41464e')};
