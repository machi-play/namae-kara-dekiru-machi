// node copl.js page.html v,v,.. : coplanar same-facing pairs (parallel within 0.5 deg, < .002 landmark units apart, overlap > 0) between the bin's meshes and every mesh near it,
// plus the bin's footprint check (lowest point vs the deck top .14, overlaps of its box with the machine's box)
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [HTML,VS]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const v of VS.split(',')){const p=await b.newPage({viewport:{width:800,height:600}});let errs=0;p.on('pageerror',()=>errs++);
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
  await p.goto('file://'+HTML+'#v'+v,{timeout:0,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__lgReady,null,{timeout:0});
  const r=await p.evaluate(()=>{const {world,THREE}=window.__R3.dbg();world.updateMatrixWorld(true);const F=window.__lgFoc.find(f=>f.k==='station');
    // the landmark group: the station's g holds Groups made by svBin/svVend; find groups by local position
    let lg=null;world.traverse(o=>{if(lg||!o.isGroup)return;if(o.children.some(c=>c.isGroup&&Math.abs(c.position.x-.6515)<1e-4&&Math.abs(c.position.z+.11)<1e-4))lg=o});
    if(!lg)return {err:'no landmark group'};const inv=new THREE.Matrix4().copy(lg.matrixWorld).invert();
    const bins=lg.children.filter(c=>c.isGroup&&Math.abs(c.position.x-.6585)<1e-4),mach=lg.children.find(c=>c.isGroup&&Math.abs(c.position.x-.6515)<1e-4);
    const binMeshes=[];bins.forEach(gq=>gq.traverse(o=>{if(o.isMesh)binMeshes.push(o)}));
    const tris=m=>{const g=m.geometry,P=g.attributes.position,I=g.index,M=new THREE.Matrix4().multiplyMatrices(inv,m.matrixWorld),out=[],n=I?I.count:P.count;
      for(let i=0;i<n;i+=3){const t=[0,1,2].map(k=>new THREE.Vector3().fromBufferAttribute(P,I?I.getX(i+k):i+k).applyMatrix4(M));const nr=t[1].clone().sub(t[0]).cross(t[2].clone().sub(t[0]));if(nr.length()<1e-12)continue;out.push({t,n:nr.normalize()})}return out};
    const box=new THREE.Box3();binMeshes.forEach(m=>{m.geometry.computeBoundingBox();box.union(m.geometry.boundingBox.clone().applyMatrix4(new THREE.Matrix4().multiplyMatrices(inv,m.matrixWorld)))});
    const near=[];const bx=box.clone().expandByScalar(.01);lg.traverse(o=>{if(!o.isMesh)return;o.geometry.computeBoundingBox();const bb=o.geometry.boundingBox.clone().applyMatrix4(new THREE.Matrix4().multiplyMatrices(inv,o.matrixWorld));if(bb.intersectsBox(bx))near.push(o)});
    const clip=(poly,a,b2,nr)=>{const out=[];const side=q=>nr.dot(q.clone().sub(a).cross(b2.clone().sub(a)));for(let i=0;i<poly.length;i++){const P=poly[i],Q=poly[(i+1)%poly.length],sp=side(P),sq=side(Q);if(sp<=0)out.push(P);if((sp<0)!==(sq<0)&&sp!==sq){out.push(P.clone().lerp(Q,sp/(sp-sq)))}}return out};
    const area=(poly,nr)=>{let s=new THREE.Vector3();for(let i=1;i+1<poly.length;i++)s.add(poly[i].clone().sub(poly[0]).cross(poly[i+1].clone().sub(poly[0])));return Math.abs(s.dot(nr))/2};
    const COS=Math.cos(.5*Math.PI/180);let pairs=[];const TB=new Map();const T=m=>{if(!TB.has(m))TB.set(m,tris(m));return TB.get(m)};
    for(const a of binMeshes)for(const b of near){if(a===b)continue;if(binMeshes.includes(b)&&binMeshes.indexOf(b)<binMeshes.indexOf(a))continue;
      for(const x of T(a))for(const y of T(b)){if(x.n.dot(y.n)<COS)continue;const d0=x.n.dot(x.t[0]);if(y.t.some(q=>Math.abs(x.n.dot(q)-d0)>=.002))continue;
        // project y onto x's plane and clip by x (x's edges, inward = same orientation)
        let poly=y.t.map(q=>q.clone().sub(x.n.clone().multiplyScalar(x.n.dot(q)-d0)));for(let i=0;i<3&&poly.length;i++){const A=x.t[i],B=x.t[(i+1)%3];poly=clip(poly,A,B,x.n.clone().negate())}
        if(poly.length>=3&&area(poly,x.n)>1e-9)pairs.push([a.geometry.type,b.geometry.type,+(x.n.dot(y.t[0])-d0).toFixed(5)])}}
    const mb=new THREE.Box3();mach.traverse(o=>{if(o.isMesh){o.geometry.computeBoundingBox();mb.union(o.geometry.boundingBox.clone().applyMatrix4(new THREE.Matrix4().multiplyMatrices(inv,o.matrixWorld)))}});
    const r3=q=>q.toArray().map(z=>+z.toFixed(4));
    return {nBin:binMeshes.length,nNear:near.length,pairs:pairs.slice(0,10),nPairs:pairs.length,binBox:[r3(box.min),r3(box.max)],machBox:[r3(mb.min),r3(mb.max)],overlapMachine:box.intersectsBox(mb)&&!(box.max.z<=mb.min.z||box.min.z>=mb.max.z),
      emissive:binMeshes.some(m=>[].concat(m.material).some(q=>q.emissiveIntensity>0&&q.emissive&&q.emissive.getHex()>0))}});
  console.log('v'+v,'errors',errs,JSON.stringify(r));await p.close()}
 await b.close()})();
