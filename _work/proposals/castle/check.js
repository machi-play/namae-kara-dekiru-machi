// node check.js hv sg cond : numeric checks on the hall group (floating / sinking, lot bounds, coplanar overlapping faces)
const {chromium}=require('playwright');
(async()=>{const [hv,c]=process.argv.slice(2),sg=0;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:900}});
 const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.goto(`file:///home/user/proposals/castle/index.html?cv=${hv}&c=${c}`);
 await p.waitForFunction(()=>window.__castleAt&&document.getElementById('mk').hidden,null,{timeout:60000});await p.waitForTimeout(500);
 const r=await p.evaluate(()=>{const {world,THREE}=window.__R3.dbg(),h=window.__castleAt;world.updateMatrixWorld(true);
  const g=world.children.find(o=>o.isGroup&&Math.abs(o.position.x-h.x)<1e-6&&Math.abs(o.position.z-h.z)<1e-6&&Math.abs(o.position.y-h.y)<1e-6&&o.children.length>50);
  const inv=g.matrixWorld.clone().invert(),out={float:[],bounds:[],zf:[],low:[],n:0};
  const meshes=[];g.traverse(o=>{if(o.isMesh)meshes.push(o)});out.n=meshes.length;out.verts=meshes.reduce((s2,m)=>s2+m.geometry.attributes.position.count,0);
  const lb=o=>{const bb=new THREE.Box3();o.traverse(m=>{if(m.isMesh){m.geometry.computeBoundingBox();const b2=m.geometry.boundingBox.clone().applyMatrix4(new THREE.Matrix4().multiplyMatrices(inv,m.matrixWorld));bb.union(b2)}});return bb};
  const name=o=>o.userData.person?'person':o.userData.tree?'tree':o.userData.hedge?'hedge':(o.geometry?o.geometry.type:'group');
  /* lot bounds (the path to the street is allowed past the front) */
  meshes.forEach(m=>{const bb=lb(m);if(bb.min.x<-1.001||bb.max.x>1.001||bb.min.z<-1.001||(bb.max.z>1.001&&!(bb.min.z>.9&&m.geometry.type==='BoxGeometry')))out.bounds.push([name(m),bb.min.toArray().map(v=>+v.toFixed(3)),bb.max.toArray().map(v=>+v.toFixed(3))])});
  /* things that must stand on something: persons, trees, hedges, every direct-child group (cars, benches), and every mesh whose bottom is above the slab */
  const solid=meshes.filter(m=>!(m.material&&m.material.transparent)&&!m.isSprite);
  const rc=new THREE.Raycaster();const dn=new THREE.Vector3(0,-1,0);
  const support=(o)=>{const bb=lb(o),own=new Set();o.traverse(q=>own.add(q));const ys=[];const pts=[[.5,.5],[.2,.2],[.8,.8],[.2,.8],[.8,.2]];
    pts.forEach(([u,v])=>{const lp=new THREE.Vector3(bb.min.x+(bb.max.x-bb.min.x)*u,bb.min.y+.004,bb.min.z+(bb.max.z-bb.min.z)*v),wp=lp.clone().applyMatrix4(g.matrixWorld);rc.set(wp,dn);rc.far=.5;
      const hit=rc.intersectObjects(solid.filter(q=>!own.has(q)),false)[0];ys.push(hit?(hit.point.clone().applyMatrix4(inv).y):-9)});
    return {bottom:bb.min.y,sup:Math.max(...ys),bb}};
  const items=[];g.children.forEach(o=>{if(o.isGroup)items.push(o)});
  items.forEach(o=>{if(o.userData.mount)return;const s=support(o);const gap=s.bottom-s.sup;if(Math.abs(gap)>.003)out.float.push([name(o),+s.bottom.toFixed(4),+s.sup.toFixed(4),+o.position.x.toFixed(2),+o.position.z.toFixed(2)])});
  meshes.filter(m=>m.parent===g&&m.geometry.type==='CylinderGeometry'&&!(m.material&&m.material.transparent)).forEach(m=>{const s=support(m);const gap=s.bottom-s.sup;if(Math.abs(gap)>.003)out.float.push(['cyl',+s.bottom.toFixed(4),+s.sup.toFixed(4),+m.position.x.toFixed(2),+m.position.z.toFixed(2)])});
  meshes.filter(m=>m.parent===g&&m.geometry.type==='BoxGeometry'&&!(m.material&&m.material.transparent)).forEach(m=>{const bb=lb(m);if(bb.max.y>.2||bb.min.y<.021)return;const s=support(m);const gap=s.bottom-s.sup;if(gap>.003)out.low.push([+s.bottom.toFixed(4),+s.sup.toFixed(4),+((bb.min.x+bb.max.x)/2).toFixed(3),+((bb.min.z+bb.max.z)/2).toFixed(3),[].concat(m.material)[0].color.getHexString()])});
  /* sinking check for persons: feet below the surface they stand on (support found from above) */
  /* coplanar faces facing the same way with overlapping area (z-fighting) among axis-aligned boxes and planes */
  const F=[];meshes.forEach(m=>{const t=m.geometry.type;if(t!=='BoxGeometry'&&t!=='PlaneGeometry')return;if(m.material&&m.material.transparent)return;const M=new THREE.Matrix4().multiplyMatrices(inv,m.matrixWorld),q=new THREE.Quaternion(),s=new THREE.Vector3(),p2=new THREE.Vector3();M.decompose(p2,q,s);
    const e=new THREE.Euler().setFromQuaternion(q);if([e.x,e.y,e.z].some(a=>Math.abs(Math.sin(a*2))>1e-6))return;const bb=lb(m);
    const faces=t==='PlaneGeometry'?[]:[['x',-1],['x',1],['y',-1],['y',1],['z',-1],['z',1]];if(t==='PlaneGeometry'){const n=new THREE.Vector3(0,0,1).applyQuaternion(q);const ax=Math.abs(n.x)>.5?'x':Math.abs(n.y)>.5?'y':'z';faces.push([ax,Math.sign(n[ax])])}
    faces.forEach(([ax,sg])=>{const v=sg>0?bb.max[ax]:bb.min[ax],o2=['x','y','z'].filter(a=>a!==ax);F.push({m,ax,sg,v,a0:bb.min[o2[0]],a1:bb.max[o2[0]],b0:bb.min[o2[1]],b1:bb.max[o2[1]]})})});
  const ck=m=>{const q=[].concat(m.material)[0];return (q.color?q.color.getHex():0)+'|'+(q.emissiveIntensity||0)+'|'+(q.map?q.map.uuid:'')};
  for(let i=0;i<F.length;i++)for(let j=i+1;j<F.length;j++){const A=F[i],B=F[j];if(A.m===B.m||(A.ax==='y'&&A.sg<0&&A.v<.06)||ck(A.m)===ck(B.m)||A.ax!==B.ax||A.sg!==B.sg||Math.abs(A.v-B.v)>2e-4)continue;
    const ov=(Math.min(A.a1,B.a1)-Math.max(A.a0,B.a0))*(Math.min(A.b1,B.b1)-Math.max(A.b0,B.b0));if(Math.min(A.a1,B.a1)-Math.max(A.a0,B.a0)>1e-4&&Math.min(A.b1,B.b1)-Math.max(A.b0,B.b0)>1e-4)
      out.zf.push([A.ax+(A.sg>0?'+':'-'),+A.v.toFixed(4),ck(A.m),ck(B.m),+((A.a0+A.a1)/2).toFixed(3),+((A.b0+A.b1)/2).toFixed(3),+ov.toExponential(1)])}
  return out});
 r.errs=errs;console.log(JSON.stringify({hv,sg,c,n:r.n,verts:r.verts,float:r.float,low:r.low,bounds:r.bounds,zf:r.zf.slice(0,60),zfN:r.zf.length,errs}));await b.close()})();
