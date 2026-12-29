// node boatcop.js html name birthday : coplanar same-facing triangle pairs between the meshes of the first sea boat, in the boat's own frame
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage();
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+process.argv[2]);await p.waitForFunction(()=>window.__mk&&window.__R3g,null,{timeout:120000});
 await p.evaluate(([n,bd])=>window.__mk(n,bd,{}),[process.argv[3],process.argv[4]]);await p.waitForFunction(()=>!window.__R3g.busy,null,{timeout:600000,polling:200});
 const r=await p.evaluate(()=>{const THREE=window.__THREE,g=window.__boats[window.__boats.length-1];g.updateMatrixWorld(true);const inv=g.matrixWorld.clone().invert(),T=[];
  g.traverse(o=>{if(!o.isMesh)return;const m=new THREE.Matrix4().multiplyMatrices(inv,o.matrixWorld),ps=o.geometry.attributes.position,ix=o.geometry.index,n=ix?ix.count:ps.count;
   for(let i=0;i<n;i+=3){const v=[0,1,2].map(k=>new THREE.Vector3().fromBufferAttribute(ps,ix?ix.getX(i+k):i+k).applyMatrix4(m));const nn=new THREE.Vector3().subVectors(v[1],v[0]).cross(new THREE.Vector3().subVectors(v[2],v[0]));const a=nn.length()/2;if(a<1e-9)continue;nn.normalize();T.push({c:o.material.color?.getHexString(),id:o.id,v,n:nn,d:nn.dot(v[0]),a})}});
  const out=[];for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){const A=T[i],B=T[j];if(A.id===B.id)continue;if(A.n.dot(B.n)<Math.cos(.5*Math.PI/180))continue;if(B.v.some(p=>Math.abs(A.n.dot(p)-A.d)>=.002))continue;
   const c=v=>v.reduce((s,p)=>s.add(p),new THREE.Vector3()).multiplyScalar(1/3);out.push([A.c,B.c,c(A.v).toArray().map(x=>+x.toFixed(4)),c(B.v).toArray().map(x=>+x.toFixed(4)),A.n.toArray().map(x=>+x.toFixed(3))])}
  return out.slice(0,30)});console.log(JSON.stringify(r,null,0));await b.close()})();
