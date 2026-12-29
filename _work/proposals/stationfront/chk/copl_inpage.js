// in-page: coplanar same-facing overlapping triangle pairs (parallel within 0.5 deg, distance < 2 mm, overlap > 0) between different meshes, in a box around the station (station-local frame)
(function(){
window.__COPL=function(info,box){const THREE=window.__THREE,W=window.__world;W.updateMatrixWorld(true);const cf=Math.cos(info.face),sf=Math.sin(info.face);
 const toL=v=>{const dx=v.x-info.x,dz=v.z-info.z;return [dx*cf-dz*sf,v.y-info.y,dx*sf+dz*cf]};
 const T=[],meshes=[];const A=new THREE.Vector3(),M=new THREE.Matrix4(),IM=new THREE.Matrix4();
 const vis=o=>{for(let q=o;q;q=q.parent)if(!q.visible)return false;return true};
 W.traverse(ob=>{if(!(ob.isMesh||ob.isInstancedMesh)||!vis(ob))return;const m=Array.isArray(ob.material)?ob.material[0]:ob.material;if(!m||m.visible===false||m.colorWrite===false||(m.transparent&&m.opacity<.99))return;
  const g=ob.geometry,pos=g&&g.attributes.position;if(!pos)return;const idx=g.index,cnt=idx?idx.count:pos.count;const n=ob.isInstancedMesh?ob.count:1;
  if(!g.boundingSphere)g.computeBoundingSphere();
  for(let k=0;k<n;k++){if(ob.isInstancedMesh){ob.getMatrixAt(k,IM);M.multiplyMatrices(ob.matrixWorld,IM)}else M.copy(ob.matrixWorld);
   const s=g.boundingSphere.center.clone().applyMatrix4(M);if(Math.hypot(s.x-info.x,s.z-info.z)-g.boundingSphere.radius*M.getMaxScaleOnAxis()>4)continue;
   const mid=meshes.length;let any=false;
   for(let t=0;t+2<cnt;t+=3){const P=[];for(let q=0;q<3;q++){A.fromBufferAttribute(pos,idx?idx.getX(t+q):t+q).applyMatrix4(M);P.push(toL(A))}
     const mn=[0,1,2].map(a=>Math.min(P[0][a],P[1][a],P[2][a])),mx=[0,1,2].map(a=>Math.max(P[0][a],P[1][a],P[2][a]));
     if(mx[0]<box[0]||mn[0]>box[1]||mx[1]<box[2]||mn[1]>box[3]||mx[2]<box[4]||mn[2]>box[5])continue;
     const u=[0,1,2].map(a=>P[1][a]-P[0][a]),v=[0,1,2].map(a=>P[2][a]-P[0][a]);let nn=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];const l=Math.hypot(...nn);if(l<1e-10)continue;nn=nn.map(c=>c/l);
     T.push({P,n:nn,d:nn[0]*P[0][0]+nn[1]*P[0][1]+nn[2]*P[0][2],m:mid,mn,mx});any=true}
   if(any){let sf=null,inG=false;for(let q=ob;q;q=q.parent){if(q.userData&&q.userData.sf&&!sf)sf=q.userData.sf;if(q===window.__sfG)inG=true}meshes.push({c:m.color?m.color.getHexString():'?',inst:!!ob.isInstancedMesh,sf,inG,nm:ob.name||''})}}});
 // bucket by quantised normal
 const key=n=>n.map(c=>Math.round(c*50)).join(',');const BK=new Map();T.forEach((t,i)=>{const k=key(t.n);if(!BK.has(k))BK.set(k,[]);BK.get(k).push(i)});
 const COS=Math.cos(.5*Math.PI/180),out=new Map();
 const clip=(poly,a,b,n)=>{// keep the side of edge a->b towards the inside (normal n of the plane)
   const res=[];const side=p=>{const e=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],w=[p[0]-a[0],p[1]-a[1],p[2]-a[2]];const c=[e[1]*w[2]-e[2]*w[1],e[2]*w[0]-e[0]*w[2],e[0]*w[1]-e[1]*w[0]];return c[0]*n[0]+c[1]*n[1]+c[2]*n[2]};
   for(let i=0;i<poly.length;i++){const p=poly[i],q=poly[(i+1)%poly.length],sp=side(p),sq=side(q);if(sp>=0)res.push(p);if((sp>=0)!==(sq>=0)){const t=sp/(sp-sq);res.push([p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,p[2]+(q[2]-p[2])*t])}}return res};
 const area=(poly,n)=>{let s=[0,0,0];for(let i=1;i+1<poly.length;i++){const u=[0,1,2].map(a=>poly[i][a]-poly[0][a]),v=[0,1,2].map(a=>poly[i+1][a]-poly[0][a]);s[0]+=u[1]*v[2]-u[2]*v[1];s[1]+=u[2]*v[0]-u[0]*v[2];s[2]+=u[0]*v[1]-u[1]*v[0]}return Math.abs(s[0]*n[0]+s[1]*n[1]+s[2]*n[2])/2};
 for(const [k,L] of BK){const [a0,b0,c0]=k.split(',').map(Number);const cand=[];for(let da=-1;da<=1;da++)for(let db=-1;db<=1;db++)for(let dc=-1;dc<=1;dc++){const L2=BK.get([a0+da,b0+db,c0+dc].join(','));if(L2)cand.push(L2)}
  for(const i of L){const A1=T[i];for(const L2 of cand)for(const j of L2){if(j<=i)continue;const B1=T[j];if(A1.m===B1.m)continue;const dt=A1.n[0]*B1.n[0]+A1.n[1]*B1.n[1]+A1.n[2]*B1.n[2];if(dt<COS)continue;
     if(B1.mn[0]>A1.mx[0]+.002||A1.mn[0]>B1.mx[0]+.002||B1.mn[1]>A1.mx[1]+.002||A1.mn[1]>B1.mx[1]+.002||B1.mn[2]>A1.mx[2]+.002||A1.mn[2]>B1.mx[2]+.002)continue;
     if(!B1.P.every(p=>Math.abs(A1.n[0]*p[0]+A1.n[1]*p[1]+A1.n[2]*p[2]-A1.d)<.002))continue;
     // project B onto A's plane, clip by A's edges
     let poly=B1.P.map(p=>{const s=A1.n[0]*p[0]+A1.n[1]*p[1]+A1.n[2]*p[2]-A1.d;return [p[0]-A1.n[0]*s,p[1]-A1.n[1]*s,p[2]-A1.n[2]*s]});
     const P=A1.P,o=((P[1][1]-P[0][1])*(P[2][2]-P[0][2])-(P[1][2]-P[0][2])*(P[2][1]-P[0][1]))*A1.n[0]+((P[1][2]-P[0][2])*(P[2][0]-P[0][0])-(P[1][0]-P[0][0])*(P[2][2]-P[0][2]))*A1.n[1]+((P[1][0]-P[0][0])*(P[2][1]-P[0][1])-(P[1][1]-P[0][1])*(P[2][0]-P[0][0]))*A1.n[2];
     const nn=o>=0?A1.n:A1.n.map(c=>-c);for(let e=0;e<3&&poly.length>=3;e++)poly=clip(poly,P[e],P[(e+1)%3],nn);if(poly.length<3)continue;const ar=area(poly,A1.n);if(ar<1e-8)continue;
     const kk=Math.min(A1.m,B1.m)+'-'+Math.max(A1.m,B1.m);const r=out.get(kk)||{a:meshes[A1.m].c,b:meshes[B1.m].c,sa:meshes[A1.m].sf,sb:meshes[B1.m].sf,ga:meshes[A1.m].inG,gb:meshes[B1.m].inG,area:0,at:[0,0,0].map((_,q)=>+((A1.mn[q]+A1.mx[q])/2).toFixed(3)),n:A1.n.map(c=>+c.toFixed(2))};r.area+=ar;out.set(kk,r)}}}
 return {tris:T.length,pairs:[...out.values()].filter(r=>r.area>1e-7).map(r=>({...r,area:+r.area.toExponential(2)}))}};
})();
