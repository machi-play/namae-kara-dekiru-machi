/* copied from proposals/newparts/chk/scan_inpage.js, adapted to the app (window.__world); NEW = meshes marked userData.np */
/* in-page checker. window.__npCheck(opts) -> {newTris, nearTris, coplanar:{same,opp,hits}, pierce:{n,hits}, float:{comps,floating,ex}}
   NEW = every triangle of meshes marked userData.np plus the copies of new parts merged into the app's buffers (window.__npNew), in the island's frame.
   coplanar: parallel within .5 deg, under 2 mm apart, overlapping area > 0, same-facing (and opposite-facing counted apart).
   pierce: a NEW and an OLD triangle cross each other's planes by more than 1.5 mm on both sides and their intersection runs more than 1.5 mm.
   pierceNN: the same between two NEW triangles (joints of new parts), counted apart.
   float: NEW triangles grouped into touching assemblies; each must come within 1 mm of an OLD triangle (or of another assembly that does). */
window.__npCheck=(opts={})=>{const world=window.__world,THREE=window.__THREE;world.updateMatrixWorld(true);const inv=new THREE.Matrix4().copy(world.matrixWorld).invert(),V=THREE.Vector3;
  const vis=o=>{for(let q=o;q;q=q.parent)if(!q.visible)return false;return true};
  const triOf=(g,M,push)=>{const P=g.attributes.position,ix=g.index,n=ix?ix.count/3:P.count/3;for(let t=0;t<n;t++){const q=[0,1,2].map(k=>new V().fromBufferAttribute(P,ix?ix.getX(t*3+k):t*3+k).applyMatrix4(M));push(q)}};
  const NEW=[],newMesh=new Set();
  
  world.traverse(m=>{if(m.isMesh&&m.userData.np&&vis(m)&&!m.isInstancedMesh){newMesh.add(m);const M=new THREE.Matrix4().multiplyMatrices(inv,m.matrixWorld);triOf(m.geometry,M,q=>NEW.push({q,id:m.id,k:'np:'+(m.material.name||m.material.color&&m.material.color.getHexString())}))}});
  if(opts.extraNew)opts.extraNew(NEW,newMesh,inv);
  const ALLB=new THREE.Box3();NEW.forEach(o=>{o.b=new THREE.Box3().setFromPoints(o.q);ALLB.union(o.b)});
  /* a grid of the new triangles' boxes, cell .2 */const GS=.2,G=new Map(),gk=(a,b,c)=>a+','+b+','+c,cells=(b,e)=>{const r=[];for(let a=Math.floor((b.min.x-e)/GS);a<=Math.floor((b.max.x+e)/GS);a++)for(let c=Math.floor((b.min.y-e)/GS);c<=Math.floor((b.max.y+e)/GS);c++)for(let d=Math.floor((b.min.z-e)/GS);d<=Math.floor((b.max.z+e)/GS);d++)r.push(gk(a,c,d));return r};
  NEW.forEach((o,i)=>cells(o.b,.003).forEach(k=>{let l=G.get(k);if(!l){l=[];G.set(k,l)}l.push(i)}));
  /* the new parts merged into app buffers also sit inside OLD meshes: skip any OLD triangle equal to a NEW one */
  const key=q=>q.map(v=>v.toArray().map(x=>Math.round(x*1e4)).join(',')).sort().join('|'),NK=new Set(NEW.filter(o=>o.k==='merged').map(o=>key(o.q)));
  const OLD=[];world.traverse(m=>{if(!m.isMesh||!m.geometry||newMesh.has(m)||!vis(m)||m.material&&m.material.visible===false)return;if(m.material&&m.material.transparent&&m.material.opacity<.05)return;const cnt=m.isInstancedMesh?m.count:1;
    for(let ii=0;ii<cnt;ii++){const M=new THREE.Matrix4().multiplyMatrices(inv,m.matrixWorld);if(m.isInstancedMesh){const im=new THREE.Matrix4();m.getMatrixAt(ii,im);M.multiply(im)}
      const g=m.geometry;if(!g.boundingBox)g.computeBoundingBox();const gb=g.boundingBox.clone().applyMatrix4(M);if(!gb.intersectsBox(ALLB.clone().expandByScalar(.01)))continue;
      if(!cells(gb,.003).some(k=>G.has(k)))continue;
      triOf(g,M,q=>{const b=new THREE.Box3().setFromPoints(q);if(!b.intersectsBox(ALLB.clone().expandByScalar(.003)))return;if(!cells(b,.003).some(k=>G.has(k)))return;if(NK.size&&NK.has(key(q)))return;OLD.push({q,b,k:(m.material.color?'#'+m.material.color.getHexString():'?')+(m.name?':'+m.name:'')})})}});
  const nrm=q=>new V().subVectors(q[1],q[0]).cross(new V().subVectors(q[2],q[0]));
  [...NEW,...OLD].forEach(o=>{const n=nrm(o.q);o.A=n.length()/2;o.n=n.normalize()});
  /* candidates: OLD and NEW by the grid */const OG=new Map();OLD.forEach((o,i)=>cells(o.b,.003).forEach(k=>{if(!G.has(k))return;let l=OG.get(k);if(!l){l=[];OG.set(k,l)}l.push(i)}));
  const near=(o,e,fn)=>{const sn=new Set(),so=new Set();cells(o.b,e).forEach(k=>{(G.get(k)||[]).forEach(j=>{if(!sn.has(j)){sn.add(j);fn(NEW[j],true,j)}});(OG.get(k)||[]).forEach(j=>{if(!so.has(j)){so.add(j);fn(OLD[j],false,j)}})})};
  const COS=Math.cos(.5*Math.PI/180),EPS=2e-3;
  const clip=(poly,a,b)=>{const o=[];for(let i=0;i<poly.length;i++){const P=poly[i],Q=poly[(i+1)%poly.length],s=x=>(b[0]-a[0])*(x[1]-a[1])-(b[1]-a[1])*(x[0]-a[0]),sp=s(P),sq=s(Q);if(sp>=0)o.push(P);if(sp*sq<0){const t=sp/(sp-sq);o.push([P[0]+(Q[0]-P[0])*t,P[1]+(Q[1]-P[1])*t])}}return o};
  const area=p=>{let A=0;for(let i=0;i<p.length;i++){const a=p[i],c=p[(i+1)%p.length];A+=a[0]*c[1]-c[0]*a[1]}return A/2};
  const cop={same:0,opp:0,hits:[],byKind:{}},pie={n:0,hits:[],byKind:{},nn:0,nnHits:[],nnK:{}};
  const tt=(A,B,e)=>{/* do A and B cross each other's planes by more than e on both sides, with an intersection longer than e? */
    const dB=B.q.map(v=>A.n.dot(new V().subVectors(v,A.q[0]))),dA=A.q.map(v=>B.n.dot(new V().subVectors(v,B.q[0])));
    if(!(Math.max(...dB)>e&&Math.min(...dB)<-e&&Math.max(...dA)>e&&Math.min(...dA)<-e))return false;
    const D=new V().crossVectors(A.n,B.n);if(D.lengthSq()<1e-12)return false;D.normalize();
    const iv=(T,d)=>{const ts=[];for(let i=0;i<3;i++){const j=(i+1)%3;if((d[i]>0)!==(d[j]>0)){const p=T.q[i].clone().lerp(T.q[j],d[i]/(d[i]-d[j]));ts.push(D.dot(p))}}return ts.length>=2?[Math.min(...ts),Math.max(...ts)]:null};
    const ia=iv(A,dA),ib=iv(B,dB);if(!ia||!ib)return false;return Math.min(ia[1],ib[1])-Math.max(ia[0],ib[0])>e};
  NEW.forEach((A,ia)=>{if(A.A<1e-10)return;near(A,EPS,(B,isN,j)=>{if(isN&&j<=ia)return;if(B.A<1e-10||!A.b.clone().expandByScalar(EPS).intersectsBox(B.b))return;
    const d=A.n.dot(B.n);
    if(Math.abs(d)>=COS&&!B.q.some(v=>Math.abs(A.n.dot(new V().subVectors(v,A.q[0])))>EPS)){const u=new V().subVectors(A.q[1],A.q[0]).normalize(),w=new V().crossVectors(A.n,u),pr=v=>{const r=new V().subVectors(v,A.q[0]);return [r.dot(u),r.dot(w)]};
      let pa=A.q.map(pr),pb=B.q.map(pr);if(area(pa)<0)pa.reverse();if(area(pb)<0)pb.reverse();let poly=pb;for(let i=0;i<3&&poly.length;i++)poly=clip(poly,pa[i],pa[(i+1)%3]);const ov=poly.length>2?Math.abs(area(poly)):0;
      if(ov>1e-8){cop[d>0?'same':'opp']++;const kk=(d>0?'S ':'O ')+A.k+'~'+B.k;cop.byKind[kk]=(cop.byKind[kk]||0)+1;if(d>0&&cop.hits.length<(opts.nh||8))cop.hits.push({a:A.k,b:B.k,new:isN,ov:+ov.toExponential(2),at:A.q[0].toArray().map(x=>+x.toFixed(3)),qa:A.q.map(v=>v.toArray().map(x=>+x.toFixed(4))),qb:B.q.map(v=>v.toArray().map(x=>+x.toFixed(4)))})}}
    if(isN&&tt(A,B,.0015)){pie.nn++;{const kk=A.k+'~'+B.k;pie.nnK[kk]=(pie.nnK[kk]||0)+1}if(pie.nnHits.length<6)pie.nnHits.push({a:A.k,b:B.k,same:A.id===B.id,at:A.q[0].toArray().map(x=>+x.toFixed(3))})}
    if(!isN&&tt(A,B,.0015)){pie.n++;const kk=A.k+'~'+B.k;pie.byKind[kk]=(pie.byKind[kk]||0)+1;if(pie.hits.length<8)pie.hits.push({a:A.k,b:B.k,at:A.q[0].toArray().map(x=>+x.toFixed(3))})}})});
  /* assemblies: union NEW triangles whose boxes touch (within .5 mm) */
  const par=NEW.map((_,i)=>i),fd=i=>{while(par[i]!==i)i=par[i]=par[par[i]];return i};
  NEW.forEach((A,i)=>near(A,.0005,(B,isN,j)=>{if(isN&&j>i&&A.b.clone().expandByScalar(.0005).intersectsBox(B.b))par[fd(i)]=fd(j)}));
  const comp=new Map();NEW.forEach((_,i)=>{const r=fd(i);let l=comp.get(r);if(!l){l=[];comp.set(r,l)}l.push(i)});
  const tri=new THREE.Triangle(),cp=new V(),pdist=(p,T)=>{tri.set(T.q[0],T.q[1],T.q[2]);tri.closestPointToPoint(p,cp);return cp.distanceTo(p)};
  const samples=T=>[...T.q,T.q[0].clone().add(T.q[1]).multiplyScalar(.5),T.q[1].clone().add(T.q[2]).multiplyScalar(.5),T.q[2].clone().add(T.q[0]).multiplyScalar(.5),T.q[0].clone().add(T.q[1]).add(T.q[2]).multiplyScalar(1/3)];
  const touch=(A,B)=>samples(A).some(p=>pdist(p,B)<.001)||samples(B).some(p=>pdist(p,A)<.001)||tt(A,B,0);
  const grounded=new Set(),cl=[...comp.entries()];
  cl.forEach(([r,l])=>{if(l.some(i=>{let hit=false;near(NEW[i],.001,(B,isN)=>{if(hit||isN||!NEW[i].b.clone().expandByScalar(.001).intersectsBox(B.b))return;if(touch(NEW[i],B))hit=true});return hit}))grounded.add(r)});
  for(let it=0;it<6;it++)cl.forEach(([r,l])=>{if(grounded.has(r))return;if(l.some(i=>{let hit=false;near(NEW[i],.001,(B,isN,j)=>{if(hit||!isN||!grounded.has(fd(j)))return;if(NEW[i].b.clone().expandByScalar(.001).intersectsBox(B.b)&&touch(NEW[i],B))hit=true});return hit}))grounded.add(r)});
  const fl=cl.filter(([r])=>!grounded.has(r));
  return {newTris:NEW.length,nearTris:OLD.length,coplanar:{same:cop.same,opp:cop.opp,byKind:cop.byKind,hits:cop.hits},pierce:{n:pie.n,byKind:pie.byKind,hits:pie.hits,nn:pie.nn,nnHits:pie.nnHits,nnK:pie.nnK},
    float:{assemblies:cl.length,floating:fl.length,ex:fl.slice(0,6).map(([r,l])=>({tris:l.length,k:NEW[l[0]].k,at:NEW[l[0]].q[0].toArray().map(x=>+x.toFixed(3))}))}}};
/* draw calls and triangles of the visible scene under the island */
window.__npCost=()=>{const world=window.__world;const dc={calls:0,tris:0,lights:0};world.updateMatrixWorld(true);world.traverse(o=>{let v=true;for(let q=o;q;q=q.parent)if(!q.visible)v=false;if(!v)return;if(o.isLight)dc.lights++;if(o.isSprite){dc.calls++;dc.tris+=2;return}if(!(o.isMesh||o.isLine||o.isPoints)||!o.geometry)return;const g=o.geometry,n=(g.index?g.index.count:g.attributes.position.count)/3;dc.calls+=1;dc.tris+=Math.round(n*(o.isInstancedMesh?o.count:1))});
  const np={calls:0,tris:0};world.traverse(o=>{if(o.isMesh&&o.userData.np){np.calls++;const g=o.geometry;np.tris+=(g.index?g.index.count:g.attributes.position.count)/3}});
  (window.__npNew||[]).forEach(g=>{np.tris+=(g.index?g.index.count:g.attributes.position.count)/3});return {...dc,np}};
