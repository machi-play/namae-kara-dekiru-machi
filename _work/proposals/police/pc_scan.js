// coplanar scan of the patrol car model per variant: every pair of triangles lying in one plane and overlapping in area.
// same-facing pairs would z-fight; opposite-facing pairs are faces pressed together (hidden, not drawn over each other).
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:900,height:600}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});await p.addInitScript(()=>{window.__pcStop=true});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
await p.goto('file:///home/user/proposals/police/index.html#v1');
await p.waitForFunction(()=>window.__R3&&document.getElementById('mk').hidden&&window.__pcCarObj&&!window.__R3.busy,null,{timeout:120000});
const res=await p.evaluate(()=>{const {THREE}=window.__R3.dbg(),out={};
 for(const v of [0,1,2,3]){window.__pcReg(v);const M=window.__pcModels.car_police,T=[];
  M.scene.traverse(o=>{if(!o.isMesh)return;o.updateMatrixWorld(true);const g=o.geometry.index?o.geometry.toNonIndexed():o.geometry,P=g.attributes.position,col='#'+o.material.color.getHexString()+(o.userData.pcDecal?'(decal)':'');
   for(let i=0;i<P.count;i+=3){const a=new THREE.Vector3().fromBufferAttribute(P,i).applyMatrix4(o.matrixWorld),b=new THREE.Vector3().fromBufferAttribute(P,i+1).applyMatrix4(o.matrixWorld),c=new THREE.Vector3().fromBufferAttribute(P,i+2).applyMatrix4(o.matrixWorld);
    const n=new THREE.Vector3().subVectors(b,a).cross(new THREE.Vector3().subVectors(c,a));const ar=n.length()/2;if(ar<1e-10)continue;n.normalize();T.push({a,b,c,n,d:n.dot(a),col})}});
  const area2=(poly)=>{let s=0;for(let i=0;i<poly.length;i++){const p=poly[i],q=poly[(i+1)%poly.length];s+=p[0]*q[1]-q[0]*p[1]}return s/2};
  const clip=(subj,clipP)=>{let out=subj;const cc=area2(clipP)>0?1:-1;for(let i=0;i<clipP.length&&out.length;i++){const A=clipP[i],B=clipP[(i+1)%clipP.length],inp=out;out=[];
    const side=P=>cc*((B[0]-A[0])*(P[1]-A[1])-(B[1]-A[1])*(P[0]-A[0]));
    for(let j=0;j<inp.length;j++){const P=inp[j],Q=inp[(j+1)%inp.length],sp=side(P),sq=side(Q);if(sp>=0)out.push(P);if((sp>=0)!==(sq>=0)){const t=sp/(sp-sq);out.push([P[0]+(Q[0]-P[0])*t,P[1]+(Q[1]-P[1])*t])}}}return out};
  let same=[],opp=0;
  for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){const A=T[i],B=T[j],dt=A.n.dot(B.n);if(Math.abs(dt)<.9999)continue;const dB=dt>0?B.d:-B.d;if(Math.abs(A.d-dB)>1e-4)continue;
   if([B.a,B.b,B.c].some(q=>Math.abs(A.n.dot(q)-A.d)>1e-4))continue;
   const u=new THREE.Vector3(1,0,0);if(Math.abs(A.n.x)>.9)u.set(0,1,0);const e1=u.clone().cross(A.n).normalize(),e2=A.n.clone().cross(e1);
   const pr=t=>[t.a,t.b,t.c].map(q=>[q.dot(e1),q.dot(e2)]);const ov=clip(pr(A),pr(B));const ar=ov.length>2?Math.abs(area2(ov)):0;if(ar<1e-8)continue;
   if(dt>0)same.push(A.col+'|'+B.col+' n='+[A.n.x,A.n.y,A.n.z].map(x=>x.toFixed(2)).join(',')+' at '+A.d.toFixed(4));else opp++}
  const uniq={};same.forEach(s=>uniq[s]=(uniq[s]||0)+1);
  out['v'+v]={tris:T.length,meshes:M.scene.children.length,sameFacingOverlaps:same.length,groups:uniq,oppositeFacingTouching:opp}}
 window.__pcReg(1);return out});
console.log(JSON.stringify(res,null,1));console.log('errors',errs.length,errs.slice(0,5));await b.close()})();
