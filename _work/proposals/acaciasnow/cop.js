// node cop.js v0,v1,... : zoo town in winter and summer; coplanar same-facing overlapping triangle pairs (parallel within .5 deg, plane distance < 2 mm, overlap area > 0)
// between a "hot" mesh (centre within .4 of the acacia, above y .3 in the zoo group's frame) and any other mesh of the zoo group
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const v of process.argv[2].split(',')){const p=await b.newPage({viewport:{width:600,height:500}});const errs=[];p.on('pageerror',e=>errs.push(String(e)));
await p.goto('file://'+__dirname+'/'+v+'/index.html');await p.waitForFunction(()=>window.__catK===0,null,{timeout:900000});
for(const s of ['冬','夏']){
await p.evaluate(s=>{document.querySelector('#stbar button[data-s="'+s+'"]').click()},s);
const k=await p.evaluate(()=>{window.__o0=null;const k=CAT_ITEMS_ALL.findIndex(i=>i.n==='動物園');CAT_ITEMS_ALL[k].f={obj:"(window.__o0=window.__o0||o,o.isMesh&&o.geometry.type==='CylinderGeometry'&&o.geometry.parameters.height===.42&&o.geometry.parameters.radiusTop===.02&&(window.__tr=o))",abs:1,az:200,el:20,d:2.4,dy:.2};return k});
await p.evaluate(k=>window.__catShow(k),k);
const r=await p.evaluate(()=>{const tr=window.__tr,g=tr.parent,V=tr.position.constructor,M=tr.matrixWorld.constructor;g.updateMatrixWorld(true);const gi=new M().copy(g.matrixWorld).invert();
  const T=[],meshes=[];g.traverse(o=>{if(!o.isMesh||!o.visible)return;const ge=o.geometry,P=ge.attributes.position,I=ge.index;if(!P)return;const mats=[];
    if(o.isInstancedMesh){for(let i=0;i<o.count;i++){const m=new M();o.getMatrixAt(i,m);mats.push(new M().multiplyMatrices(gi,new M().multiplyMatrices(o.matrixWorld,m)))}}else mats.push(new M().multiplyMatrices(gi,o.matrixWorld));
    mats.forEach((mm,j)=>{const id=meshes.length;const tris=[];const n=I?I.count:P.count;const vx=i=>new V().fromBufferAttribute(P,I?I.getX(i):i).applyMatrix4(mm);
      let lo=new V(1e9,1e9,1e9),hi=new V(-1e9,-1e9,-1e9);
      for(let t=0;t+2<n;t+=3){const a=vx(t),b=vx(t+1),c=vx(t+2),nn=new V().subVectors(b,a).cross(new V().subVectors(c,a));const ar=nn.length();if(ar<1e-12)continue;nn.divideScalar(ar);tris.push({a,b,c,n:nn,d:nn.dot(a)});[a,b,c].forEach(q=>{lo.min(q);hi.max(q)})}
      const ce=lo.clone().add(hi).multiplyScalar(.5);meshes.push({id,o,tris,lo,hi,hot:Math.abs(ce.x-.66)<.4&&Math.abs(ce.z+1.02)<.4&&ce.y>.3,col:o.material&&o.material.color?o.material.color.getHexString():'',geo:o.geometry.type})})});
  const COS=Math.cos(.5*Math.PI/180),E=.002;
  const ov=(A,B,n)=>{/* 2D SAT on the plane */const ax=Math.abs(n.x)>.9?new V(0,1,0):new V(1,0,0),u=new V().crossVectors(n,ax).normalize(),w=new V().crossVectors(n,u);
    const pa=[A.a,A.b,A.c].map(q=>[q.dot(u),q.dot(w)]),pb=[B.a,B.b,B.c].map(q=>[q.dot(u),q.dot(w)]);
    for(const P of [pa,pb])for(let i=0;i<3;i++){const p0=P[i],p1=P[(i+1)%3],nx=p0[1]-p1[1],ny=p1[0]-p0[0];let a0=1e9,a1=-1e9,b0=1e9,b1=-1e9;pa.forEach(q=>{const s=q[0]*nx+q[1]*ny;a0=Math.min(a0,s);a1=Math.max(a1,s)});pb.forEach(q=>{const s=q[0]*nx+q[1]*ny;b0=Math.min(b0,s);b1=Math.max(b1,s)});const L=Math.hypot(nx,ny);if(a1<=b0+1e-6*L||b1<=a0+1e-6*L)return false}return true};
  const out={};let hot=0;
  for(const A of meshes){if(!A.hot)continue;hot++;for(const B of meshes){if(B===A||(B.hot&&B.id<A.id))continue;if(B.lo.x>A.hi.x+E||A.lo.x>B.hi.x+E||B.lo.y>A.hi.y+E||A.lo.y>B.hi.y+E||B.lo.z>A.hi.z+E||A.lo.z>B.hi.z+E)continue;
    let c=0;for(const x of A.tris)for(const y of B.tris){if(x.n.dot(y.n)<COS)continue;if([y.a,y.b,y.c].some(q=>Math.abs(x.n.dot(q)-x.d)>=E))continue;if(ov(x,y,x.n))c++}
    if(c){const key=A.geo+'#'+A.col+' / '+B.geo+'#'+B.col;out[key]=(out[key]||0)+c}}}
  const touch={};for(const A of meshes){if(!A.hot)continue;for(const B of meshes){if(B.hot||B.hi.y<.1)continue;if(B.lo.x>A.hi.x||A.lo.x>B.hi.x||B.lo.y>A.hi.y||A.lo.y>B.hi.y||B.lo.z>A.hi.z||A.lo.z>B.hi.z)continue;const key=B.geo+'#'+B.col+'@'+[B.lo.x,B.lo.y,B.lo.z].map(x=>x.toFixed(2));touch[key]=1}}
  const bx=meshes.filter(m=>m.col==='557f45'||m.col==='3e9e94').map(m=>m.col+':'+[m.lo.x,m.lo.y,m.lo.z,m.hi.x,m.hi.y,m.hi.z].map(x=>x.toFixed(3)).join(','));return {hot,meshes:meshes.length,pairs:out,bboxTouch:Object.keys(touch),bx}});
console.log(v,s,JSON.stringify(r))}
console.log(v,'errors',errs.length,errs.slice(0,2).join('|'));await p.close()}await b.close()})();
