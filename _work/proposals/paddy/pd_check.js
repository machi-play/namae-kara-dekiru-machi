// node pd_check.js [names...]  (env VS=0,1,..  SS=春,夏,..)  numeric checks on every paddy cell, for each variant x season (day)
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const names=process.argv.slice(2).length?process.argv.slice(2):['花田'];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1100,height:760}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
for(const nm of names)for(const v of (process.env.VS||'0,1,2,3,4,5').split(',').map(Number))for(const s of (process.env.SS||'春,夏,秋,冬').split(',')){
await p.goto(`file:///home/user/proposals/paddy/index.html?rec=1&cam=all&v=${v}&s=${encodeURIComponent(s)}&n=${encodeURIComponent(nm)}`);
await p.waitForFunction(()=>window.__R3&&document.getElementById('mk').hidden&&window.__pdCells,null,{timeout:120000});await p.waitForTimeout(1500);
await p.evaluate(()=>{window.__cam()});await p.waitForTimeout(300);
const r=await p.evaluate(()=>{const {THREE,world,camera}=window.__R3.dbg(),R=window.__pdRec,V=THREE.Vector3,out={};
  world.updateMatrixWorld(true);const sc=world.getWorldScale(new V()).x;
  const fieldCells=new Set(window.__pdCells.map(c=>c[3]+','+c[4])),key=c=>c?c.i+','+c.j:'',near=c=>{if(!c)return false;for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)if(fieldCells.has((c.i+a)+','+(c.j+b)))return true;return false};
  /* depth resolution at the normal (全体) camera, for the farthest paddy: 24-bit depth, near .1, far 500 */
  let Dm=0;window.__pdCells.forEach(c=>{const w=world.localToWorld(new V(c[0],c[2],c[1]));Dm=Math.max(Dm,w.distanceTo(camera.position))});
  const n=camera.near,f=camera.far,eps=Dm*Dm*(f-n)/(f*n*2**24)/sc;out.depthRes=+eps.toExponential(2);out.camD=+(Dm/sc).toFixed(2);
  /* triangles */
  const T=[];const addG=(g,M,rec,isPd)=>{const ps=g.attributes.position,ix=g.index,tc=ix?ix.count/3:ps.count/3,A=new V(),B=new V(),C=new V();
    for(let t=0;t<tc;t++){const i0=ix?ix.getX(t*3):t*3,i1=ix?ix.getX(t*3+1):t*3+1,i2=ix?ix.getX(t*3+2):t*3+2;A.fromBufferAttribute(ps,i0);B.fromBufferAttribute(ps,i1);C.fromBufferAttribute(ps,i2);if(M){A.applyMatrix4(M);B.applyMatrix4(M);C.applyMatrix4(M)}
      const nn=new V().subVectors(B,A).cross(new V().subVectors(C,A)),ar=nn.length()/2;if(ar<1e-9)continue;nn.normalize();T.push({a:A.clone(),b:B.clone(),c:C.clone(),n:nn,d:nn.dot(A),rec,pd:isPd,ar})}};
  const IG=window.__pdI;let nInst=0,instTri=0;
  R.forEach(o=>{if(o.inst){const e=IG.get(o.inst);addG(e.g,o.M,o,true);nInst++;instTri+=(e.g.index?e.g.index.count:e.g.attributes.position.count)/3;return}
    if(o.pd){addG(o.g,null,o,true);return}
    /* anything else whose box reaches into a paddy cell (by position: later passes of the build do not tag their cell) */
    o.g.computeBoundingBox();const bb=o.g.boundingBox;if(window.__pdCells.some(c=>bb.max.x>c[0]-.51&&bb.min.x<c[0]+.51&&bb.max.z>c[1]-.51&&bb.min.z<c[1]+.51))addG(o.g,null,o,false)});
  out.tris=T.length;
  /* coplanar-overlap scan: same-facing (and opposite-facing for double-sided) within .5°, plane distance < eps, overlap area > 0 */
  const K=40,bk=new Map(),kOf=nn=>[Math.floor(nn.x*K),Math.floor(nn.y*K),Math.floor(nn.z*K)];
  T.forEach((t,i)=>{const k=kOf(t.n).join();if(!bk.has(k))bk.set(k,[]);bk.get(k).push(i)});bk.forEach(L=>L.sort((x,y)=>T[x].d-T[y].d));
  const cosT=Math.cos(.5*Math.PI/180);
  const clip=(P,a,b)=>{/* keep the part of polygon P left of edge a->b (2D) */const o=[],cr=(p)=>(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]);for(let i=0;i<P.length;i++){const p=P[i],q=P[(i+1)%P.length],cp=cr(p),cq=cr(q);if(cp>=0)o.push(p);if((cp>=0)!==(cq>=0)){const t=cp/(cp-cq);o.push([p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t])}}return o};
  const area2=P=>{let s=0;for(let i=0;i<P.length;i++){const p=P[i],q=P[(i+1)%P.length];s+=p[0]*q[1]-q[0]*p[1]}return s/2};
  const ovl=(A,B)=>{const nn=A.n,u=new V(1,0,0);if(Math.abs(nn.x)>.9)u.set(0,1,0);const e1=new V().crossVectors(nn,u).normalize(),e2=new V().crossVectors(nn,e1);
    const pr=t=>[[t.a.dot(e1),t.a.dot(e2)],[t.b.dot(e1),t.b.dot(e2)],[t.c.dot(e1),t.c.dot(e2)]];let P=pr(A),Q=pr(B);if(area2(P)<0)P.reverse();if(area2(Q)<0)Q.reverse();
    let O=P;for(let i=0;i<3&&O.length;i++)O=clip(O,Q[i],Q[(i+1)%3]);return O.length>=3?Math.abs(area2(O)):0};
  let zf=0,zfSame=0,minSep=1,ex=[],seen=new Set();
  T.forEach((A,i)=>{if(!A.pd)return;const k=kOf(A.n);for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)for(let c=-1;c<=1;c++){const L=bk.get([k[0]+a,k[1]+b,k[2]+c].join());if(!L)continue;
      /* binary search the window [d-0.01, d+0.01] */let lo=0,hi=L.length;while(lo<hi){const m=(lo+hi)>>1;if(T[L[m]].d<A.d-.01)lo=m+1;else hi=m}
      for(let x=lo;x<L.length&&T[L[x]].d<=A.d+.01;x++){const j=L[x];if(j===i)continue;const B=T[j];if(B.rec===A.rec)continue;if(B.pd&&j<i)continue;
        if(A.n.dot(B.n)<cosT)continue;const dd=Math.abs(A.d-B.d);if(dd>=.01)continue;const ar=ovl(A,B);if(ar<=1e-8)continue;
        if(dd<eps){const sameC=A.rec.c===B.rec.c&&A.rec.o===B.rec.o;if(sameC)zfSame++;else{zf++;if(ex.length<6)ex.push([A.rec.c,B.rec.c,+A.d.toFixed(4),+dd.toExponential(1),+ar.toExponential(1)])}}
        else if(dd<minSep){minSep=dd;out.minSepEx=[A.rec.c,B.rec.c||B.rec.inst,A.n.toArray().map(v=>+v.toFixed(3)),+A.d.toFixed(4),+ar.toExponential(1)]}}}});
  out.zf=zf;out.zfSameColour=zfSame;out.minSepAbove=minSep<1?+minSep.toFixed(4):null;out.zfEx=ex;
  /* floating / sunk: each part with a declared base stands exactly on an upward face of its cell (plate, band, fill or levee) */
  const up=new Map(),gk=(x,z)=>Math.floor(x*4)+','+Math.floor(z*4);T.forEach(t=>{if(t.n.y<.99||t.rec.inst)return;const x0=Math.min(t.a.x,t.b.x,t.c.x),x1=Math.max(t.a.x,t.b.x,t.c.x),z0=Math.min(t.a.z,t.b.z,t.c.z),z1=Math.max(t.a.z,t.b.z,t.c.z);
    for(let i=Math.floor(x0*4);i<=Math.floor(x1*4);i++)for(let j=Math.floor(z0*4);j<=Math.floor(z1*4);j++){const k=i+','+j;if(!up.has(k))up.set(k,[]);up.get(k).push(t)}});
  const inTri=(x,z,t)=>{const s=(p,q)=>(q.x-p.x)*(z-p.z)-(q.z-p.z)*(x-p.x),a=s(t.a,t.b),b=s(t.b,t.c),c=s(t.c,t.a);return (a>=-1e-7&&b>=-1e-7&&c>=-1e-7)||(a<=1e-7&&b<=1e-7&&c<=1e-7)};
  const support=(x,z,y,cell,self)=>{let best=-9;(up.get(gk(x,z))||[]).forEach(t=>{if(t.rec===self)return;if(t.a.y>y+1e-4)return;if(inTri(x,z,t))best=Math.max(best,t.a.y)});return best};
  let fl=0,sunk=0,gmax=0,bnd=0,drown=0,noBase=0,flEx=[];
  const pdRecs=R.filter(o=>o.pd&&!o.inst&&fieldCells.has(key(o.cell)));
  pdRecs.forEach(o=>{o.g.computeBoundingBox();o.bb=o.g.boundingBox});
  const footPt=o=>{const t=T.find(t=>t.rec===o&&t.n.y<-.99&&Math.abs(t.a.y-o.bb.min.y)<1e-6);return t?[(t.a.x+t.b.x+t.c.x)/3,(t.a.z+t.b.z+t.c.z)/3]:[(o.bb.min.x+o.bb.max.x)/2,(o.bb.min.z+o.bb.max.z)/2]};
  pdRecs.forEach(o=>{const bb=o.bb,[cx,cz]=footPt(o),cc=window.__pdCells.find(q=>q[3]===o.cell.i&&q[4]===o.cell.j);
    if(bb.min.x<cc[0]-.5-1e-4||bb.max.x>cc[0]+.5+1e-4||bb.min.z<cc[1]-.5-1e-4||bb.max.z>cc[1]+.5+1e-4)bnd++;
    if(o.base!==null&&o.base!==undefined){const sp=support(cx,cz,bb.min.y,o.cell,o),g=bb.min.y-sp;gmax=Math.max(gmax,Math.abs(g));if(g>1e-3){fl++;if(flEx.length<5)flEx.push(['gap',o.c,+g.toFixed(4)])}if(bb.min.y<cc[2]-1e-4){sunk++;if(flEx.length<5)flEx.push(['below plate',o.c])}}
    else{noBase++;/* no declared base: it may still stand on a face (the app's own parts); otherwise it must touch another part */const sp=support(cx,cz,bb.min.y,o.cell,o);if(Math.abs(bb.min.y-sp)<=1e-3)return;const touch=pdRecs.some(q=>q!==o&&q.bb.min.x<=bb.max.x+.002&&q.bb.max.x>=bb.min.x-.002&&q.bb.min.y<=bb.max.y+.002&&q.bb.max.y>=bb.min.y-.002&&q.bb.min.z<=bb.max.z+.002&&q.bb.max.z>=bb.min.z-.002);if(!touch){fl++;if(flEx.length<5)flEx.push(['loose',o.c])}}});
  /* instanced rice: stands on the plate / band / fill, and always rises clear of the water */
  R.filter(o=>o.inst).forEach(o=>{const P=new V().setFromMatrixPosition(o.M),sp=support(P.x,P.z,P.y,o.cell,null),g=P.y-sp;gmax=Math.max(gmax,Math.abs(g));if(g>1e-3){fl++;if(flEx.length<5)flEx.push(['clump gap',o.inst,+g.toFixed(4)])}
    const e=IG.get(o.inst);e.g.computeBoundingBox();const top=P.y+e.g.boundingBox.max.y*new V().setFromMatrixScale(o.M).y,wt=support(P.x,P.z,P.y+.02,o.cell,null)/* the water / fill round its foot (not a rack or a scarecrow above it) */;if(top<wt+.004){drown++}
    const cc=window.__pdCells.find(q=>q[3]===o.cell.i&&q[4]===o.cell.j);if(Math.abs(P.x-cc[0])>.5||Math.abs(P.z-cc[1])>.5)bnd++});
  out.float=fl;out.sunk=sunk;out.drowned=drown;out.gapMax=+gmax.toExponential(1);out.bounds=bnd;out.unsupportedChecked=noBase;out.flEx=flEx;
  /* coverage: every point of a paddy cell is covered by paddy geometry (no bare plate showing through a seam); 20x20 samples per cell */
  if((window.__PV|0)>0){let miss=0,tot=0;window.__pdCells.forEach(cc=>{/* covered = some face above the plate other than the plate itself (paddy parts, or the river's coping reaching in) */
      for(let a=0;a<20;a++)for(let b=0;b<20;b++){const x=cc[0]-.5+(a+.5)/20,z=cc[1]-.5+(b+.5)/20;tot++;if(!(up.get(gk(x,z))||[]).some(t=>t.a.y>cc[2]+1e-6&&inTri(x,z,t)))miss++}});out.uncovered=+(miss/tot*100).toFixed(2)+'%'}
  /* cost: the whole scene, by traversal (one draw per visible mesh; instanced = one draw) */
  let calls=0,tri=0;world.traverse(m=>{if(!m.isMesh||!m.visible)return;calls++;const g=m.geometry,t=(g.index?g.index.count:g.attributes.position.count)/3;tri+=t*(m.isInstancedMesh?m.count:1)});
  out.sceneCalls=calls;out.sceneTris=Math.round(tri);out.cells=window.__pdCells.length;out.instances=nInst;out.instTris=instTri;
  out.pdTrisMerged=pdRecs.reduce((s,o)=>s+(o.g.index?o.g.index.count:o.g.attributes.position.count)/3,0);out.pdKeys=new Set(pdRecs.map(o=>o.c+o.o)).size+(IG?IG.size:0);
  return out});
console.log(nm,v,s,JSON.stringify(r))}
console.log('errs',errs.slice(0,5).join('\n'));await b.close()})();
