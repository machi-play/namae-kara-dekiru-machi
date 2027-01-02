/* [newparts] flags and helpers for the comparison pages (0 = the app unchanged) */
const NP=window.__NP||{},NPF=!!NP.fix,NPA=NP.A|0,NPB=NP.B|0,NPC=NP.C|0,NPD=NP.D|0,XING=[];window.__npNew=[];window.__npFoc={};window.__npXing=XING;window.__rfX=[];window.__npInfo={};
/* npRec: a copy of a new part merged into the app's own buffers (world-local), for the coplanar scan; npBox / npPut add such a part */
const npRec=g=>{window.__npNew.push(g.clone())};
const npBox=(w,h,d,x,y,z,c,o={},ry=0,rx=0,rz=0)=>{const g=TR(new THREE.BoxGeometry(w,h,d),x,y+h/2,z,ry,rx,rz);npRec(g);put(g,c,o)};
const npPut=(g,c,o={})=>{npRec(g);put(g,c,o)};
/* npAcc: parts of one colour-per-vertex mesh (one draw call for a whole assembly) */
const npAcc=()=>{const G=[];const A={
  geo(g,col){g=g.index?g.toNonIndexed():g;const n=g.attributes.position.count,cc=new THREE.Color(col),ca=new Float32Array(n*3);for(let i=0;i<n;i++){ca[i*3]=cc.r;ca[i*3+1]=cc.g;ca[i*3+2]=cc.b}
    const o=new THREE.BufferGeometry();o.setAttribute('position',g.attributes.position.clone());o.setAttribute('normal',g.attributes.normal.clone());o.setAttribute('color',new THREE.BufferAttribute(ca,3));G.push(o);return A},
  box(w,h,d,col,x,y,z,ry=0,rx=0,rz=0){return A.geo(TR(new THREE.BoxGeometry(w,h,d),x,y+h/2,z,ry,rx,rz),col)},
  size(){return G.length},
  mesh(parent,o={}){if(!G.length)return null;const g=BGU.mergeGeometries(G,false);g.computeBoundingSphere();const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial(Object.assign({vertexColors:true,roughness:.7,metalness:0,flatShading:true},o)));m.castShadow=true;m.receiveShadow=true;m.userData.np=1;parent.add(m);return m}};return A};
/* merge a built group's meshes by material (fewer draw calls); sprites and lights are kept as they are */
const npMerge=grp=>{grp.updateMatrixWorld(true);const inv=new THREE.Matrix4().copy(grp.matrixWorld).invert(),by=new Map(),keep=[];
  grp.traverse(o=>{if(o===grp)return;if(o.isMesh&&!o.isInstancedMesh){const k=o.material;let l=by.get(k);if(!l){l=[];by.set(k,l)}let g=o.geometry.index?o.geometry.toNonIndexed():o.geometry.clone();
      const h=new THREE.BufferGeometry();h.setAttribute('position',g.attributes.position.clone());h.setAttribute('normal',g.attributes.normal.clone());h.applyMatrix4(new THREE.Matrix4().multiplyMatrices(inv,o.matrixWorld));l.push(h)}
    else if(o.isSprite||o.isLight)keep.push([o,new THREE.Matrix4().multiplyMatrices(inv,o.matrixWorld)])});
  const out=new THREE.Group();out.position.copy(grp.position);out.rotation.copy(grp.rotation);out.scale.copy(grp.scale);
  by.forEach((l,m)=>{const me=new THREE.Mesh(BGU.mergeGeometries(l,false),m);me.castShadow=true;me.receiveShadow=true;me.userData.np=1;out.add(me)});
  keep.forEach(([o,M])=>{o.parent&&o.parent.remove(o);M.decompose(o.position,o.quaternion,o.scale);out.add(o);if(o.isLight&&o.target){}});return out};
/* a clock face as a 2 mm disc: its back sits on the old clock body's face (they face opposite ways), the dial texture on its front (+z) */
const npDial=(r,lit,T)=>{const tx=clockTex(...clockNow(T.time)),g=new THREE.CylinderGeometry(r,r,.002,32).rotateX(Math.PI/2).translate(0,0,.001),p=g.attributes.position,uv=g.attributes.uv;
  for(let i=0;i<p.count;i++)uv.setXY(i,p.getX(i)/(2*r)+.5,p.getY(i)/(2*r)+.5);
  const face=new THREE.MeshStandardMaterial({map:tx,roughness:.55,emissive:lit?'#fff2c8':'#000000',emissiveMap:tx,emissiveIntensity:lit?.7:0}),rim=new THREE.MeshStandardMaterial({color:'#f4f2ec',roughness:.6});
  const m=new THREE.Mesh(g,[rim,face,rim]);m.userData.np=1;return m};
/* clear small things (grass tufts, flowers) off a new part's footprint after the town's buffers are flushed: every triangle of an old mesh whose centre lies in the footprint
   (a box in the part's frame, hx x hz, up to .12 high) and above the ground (or facing down at ground level) is collapsed to a point */
const NPclr=[];const npClear=()=>{if(!NPclr.length)return;let n=0;const inv=NPclr.map(o=>new THREE.Matrix4().copy(o.M).invert()),V=THREE.Vector3;
  world.updateMatrixWorld(true);const WI=new THREE.Matrix4().copy(world.matrixWorld).invert();
  world.traverse(m=>{if(!m.isMesh||m.userData.np||m.isInstancedMesh||!m.geometry||!m.geometry.attributes.position)return;const P=m.geometry.attributes.position,ix=m.geometry.index,M=new THREE.Matrix4().multiplyMatrices(WI,m.matrixWorld);
    m.geometry.computeBoundingBox();const bb=m.geometry.boundingBox.clone().applyMatrix4(M);let hit=false;
    const nt=ix?ix.count/3:P.count/3,a=new V(),b=new V(),c=new V();
    for(let t=0;t<nt;t++){const I=[0,1,2].map(k=>ix?ix.getX(t*3+k):t*3+k);a.fromBufferAttribute(P,I[0]).applyMatrix4(M);b.fromBufferAttribute(P,I[1]).applyMatrix4(M);c.fromBufferAttribute(P,I[2]).applyMatrix4(M);
      for(let q=0;q<NPclr.length;q++){const o=NPclr[q],A=a.clone().applyMatrix4(inv[q]),B=b.clone().applyMatrix4(inv[q]),Cc=c.clone().applyMatrix4(inv[q]),cx=(A.x+B.x+Cc.x)/3,cy=(A.y+B.y+Cc.y)/3,cz=(A.z+B.z+Cc.z)/3;
        if(Math.abs(cx)>o.hx||Math.abs(cz)>o.hz||cy>.12||cy<-.0005)continue;const ny=new V().subVectors(B,A).cross(new V().subVectors(Cc,A)).normalize().y;
        if(Math.min(A.y,B.y,Cc.y)<-.0005)continue;if(Math.max(A.y,B.y,Cc.y)<.0005&&ny>-.5)continue;
        if(ix){ix.setX(t*3+1,I[0]);ix.setX(t*3+2,I[0])}else{P.setXYZ(I[1],P.getX(I[0]),P.getY(I[0]),P.getZ(I[0]));P.setXYZ(I[2],P.getX(I[0]),P.getY(I[0]),P.getZ(I[0]))}hit=true;n++;break}}
    if(hit){if(ix)ix.needsUpdate=true;P.needsUpdate=true}});window.__npInfo.cleared=n};
