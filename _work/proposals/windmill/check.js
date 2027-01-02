// node check.js [v...] : numeric checks of the windmill, per variant
//  clear : the turning parts (sails, and the fantail of v2) against every fixed part of the mill (tower, cap, door, its frame, hood, lamps, steps, base ...), sweeping a full turn
//  anchor: the fixed shaft stub ends inside the cap / block it comes out of; every fixed piece touches another (nothing floating)
//  zfight: coplanar, same-facing, overlapping triangles of different fixed pieces
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const VS=process.argv.slice(2).length?process.argv.slice(2).map(Number):[0,1,2,3,4];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage();
 const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'})});
 for(const v of VS){for(const c of ['hiru','yoru','fuyu']){
 await p.goto(`file:///home/user/proposals/windmill/index.html?v=${v}&c=${c}`);await p.waitForFunction(()=>window.__millAt&&document.getElementById('mk').hidden,null,{timeout:90000});
 if(c!=='hiru'){console.log(JSON.stringify({v,c,hub:await p.evaluate(()=>!!window.__millHub),statics:await p.evaluate(()=>window.__millStatic.length)}));continue}
 const r=await p.evaluate(()=>{const {world,THREE}=window.__R3.dbg();world.updateMatrixWorld(true);const H=window.__millHub,ST=window.__millStatic,A=window.__millAt;
  const V3=THREE.Vector3;
  /* convex pieces: planes from triangles */
  const tris=g=>{const pos=g.attributes.position,idx=g.index,n=idx?idx.count:pos.count,out=[];for(let i=0;i<n;i+=3){const t=[0,1,2].map(k=>new V3().fromBufferAttribute(pos,idx?idx.getX(i+k):i+k));out.push(t)}return out};
  const conv=(g,c,name)=>{const T=tris(g),pl=[];T.forEach(t=>{const n=new V3().subVectors(t[1],t[0]).cross(new V3().subVectors(t[2],t[0]));if(n.length()<1e-12)return;n.normalize();const d=n.dot(t[0]);if(!pl.some(q=>q.n.dot(n)>.99999&&Math.abs(q.d-d)<1e-5))pl.push({n,d})});
    g.computeBoundingBox();return {g,c,name,T,pl,bb:g.boundingBox.clone()}};
  const S=ST.map((s,i)=>conv(s.g,s.c,i+':'+s.c));
  const sd=(P,q)=>{let m=-1e9;for(const pl of P.pl){const s=pl.n.dot(q)-pl.d;if(s>m)m=s}return m};/* <0 inside; >0 lower bound of the distance */
  const samp=(T,n=5)=>{const o=[];T.forEach(t=>{for(let i=0;i<=n;i++)for(let j=0;j<=n-i;j++){const a=i/n,b2=j/n,c2=1-a-b2;o.push(new V3().addScaledVector(t[0],a).addScaledVector(t[1],b2).addScaledVector(t[2],c2))}});return o};
  const out={v:window.__MV,clear:null,worst:null,hitN:0,rev:null,anchor:null,float:[],zf:[]};
  /* turning parts */
  const turning=[];[H.rot].concat(window.__millFan?[window.__millFan]:[]).forEach(g=>g.traverse(m=>{if(m.isMesh)turning.push(m)}));
  let fan=null;world.traverse(o=>{if(o.isGroup&&o.children.length===2&&o.children[0].isGroup&&o.children[1].isMesh&&o.children[1].geometry.parameters&&o.children[1].geometry.parameters.height===.15)fan=o.children[0]});
  if(fan)fan.traverse(m=>{if(m.isMesh)turning.push(m)});
  out.turningN=turning.length;
  const loc=turning.map(m=>({m,pts:samp(tris(m.geometry),4),T:tris(m.geometry)}));
  let best=1e9,worst=null,hits=0;const z0=H.rot.rotation.z,f0=fan?fan.rotation.x:0;
  for(let a=0;a<360;a+=1.5){H.rot.rotation.z=a*Math.PI/180;if(fan)fan.rotation.x=a*Math.PI/180;world.updateMatrixWorld(true);
    for(const L of loc){const M=L.m.matrixWorld;for(const q0 of L.pts){const q=q0.clone().applyMatrix4(M);
      for(const P of S){const bb=P.bb;if(q.x<bb.min.x-.2||q.y<bb.min.y-.2||q.z<bb.min.z-.2||q.x>bb.max.x+.2||q.y>bb.max.y+.2||q.z>bb.max.z+.2)continue;const s=sd(P,q);if(s<best){best=s;worst={a,piece:P.name,part:L.m.geometry.type,q:q.toArray().map(v=>+v.toFixed(3))}}if(s<0)hits++}}}}
  /* reverse: corners / edge points of fixed pieces inside a turning box (catches a thin sail cutting a corner) */
  let rev=1e9,revW=null;const Sp=S.map(P=>({P,pts:samp(P.T,3)}));
  for(let a=0;a<360;a+=3){H.rot.rotation.z=a*Math.PI/180;if(fan)fan.rotation.x=a*Math.PI/180;world.updateMatrixWorld(true);
    for(const L of loc){const inv=L.m.matrixWorld.clone().invert(),Lc=L.c||(L.c=conv(L.m.geometry,'',''));
      const wb=Lc.bb.clone().applyMatrix4(L.m.matrixWorld).expandByScalar(.05);
      for(const {P,pts} of Sp){if(!wb.intersectsBox(P.bb))continue;for(const q of pts){if(!wb.containsPoint(q))continue;const s=sd(Lc,q.clone().applyMatrix4(inv));if(s<rev){rev=s;revW={a,piece:P.name}}}}}}
  H.rot.rotation.z=z0;if(fan)fan.rotation.x=f0;world.updateMatrixWorld(true);
  out.clear=+best.toFixed(4);out.worst=worst;out.hitN=hits;out.rev=+rev.toFixed(4);out.revW=revW;
  /* stub anchor: the fixed shaft is the hub's direct mesh child */
  const stub=H.hub.children.find(m=>m.isMesh);if(stub){const g=stub.geometry;g.computeBoundingBox();const back=new V3(0,0,g.boundingBox.min.z+.01).applyMatrix4(stub.matrixWorld);
    out.anchor=S.filter(P=>sd(P,back)<0).map(P=>P.name);
    /* where the stub becomes visible: first point along it, from the hub back, that is inside a fixed piece */
    let vis=null;for(let t=0;t<=1;t+=.005){const q=new V3(0,0,-t).applyMatrix4(H.hub.matrixWorld);if(S.some(P=>sd(P,q)<-.001)){vis=t;break}}out.stubVisibleFromHubCentre=vis}
  /* floating: each fixed piece must touch (within 2 mm) another */
  S.forEach((P,i)=>{const pts=samp(P.T,2);const ok=S.some((Q,j)=>j!==i&&pts.some(q=>sd(Q,q)<.002));if(!ok)out.float.push(P.name)});
  /* coplanar same-facing overlap between different pieces */
  const inTri=(q,t,n)=>{for(let k=0;k<3;k++){const e=new V3().subVectors(t[(k+1)%3],t[k]),w=new V3().subVectors(q,t[k]);if(e.cross(w).dot(n)<-1e-9)return false}return true};
  const TT=[];S.forEach((P,i)=>P.T.forEach(t=>{const n=new V3().subVectors(t[1],t[0]).cross(new V3().subVectors(t[2],t[0]));if(n.length()<1e-12)return;n.normalize();TT.push({i,t,n,d:n.dot(t[0])})}));
  const seen=new Set();for(let x=0;x<TT.length;x++)for(let y=x+1;y<TT.length;y++){const A2=TT[x],B2=TT[y];if(A2.i===B2.i||A2.n.dot(B2.n)<.9999||Math.abs(A2.d-B2.d)>2e-4)continue;
    const pa=samp([A2.t],4).filter(q=>inTri(q,B2.t,B2.n)),cen=new V3().add(A2.t[0]).add(A2.t[1]).add(A2.t[2]).divideScalar(3);
    const inner=pa.filter(q=>{/* strictly interior of both */return true});if(inner.length<2)continue;const key=S[A2.i].name+'|'+S[B2.i].name;if(seen.has(key))continue;seen.add(key);out.zf.push([key,A2.n.toArray().map(v=>+v.toFixed(2)),cen.toArray().map(v=>+(v).toFixed(3))])}
  out.nStatic=S.length;out.at=[A.x,A.y,A.z];return out});
 console.log(JSON.stringify(r))}}
 console.log('errs',JSON.stringify(errs));await b.close()})();
