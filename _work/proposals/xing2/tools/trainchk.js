// node trainchk.js html towns.json : train stopped at the platform (t=10000); train meshes = NEW, everything else in the station group = OLD.
// reports coplanar (same-facing) train~train and train~station, pierce train~station and train~train, train box, and R3.trainInfo
const L=require('./lib.js'),fs=require('fs');const CHK=fs.readFileSync(__dirname+'/chk_inpage.js','utf8');
const [HTML,TOWNS,TS]=process.argv.slice(2);const TL=(TS||'10000').split(',').map(Number);const towns=JSON.parse(fs.readFileSync(TOWNS,'utf8'));
(async()=>{const b=await L.launch();for(const [n,bd] of towns)for(const T of TL){const p=await L.open(b,HTML,{width:300,height:200});await p.addScriptTag({content:CHK});
 const r=await p.evaluate(([n,bd,T])=>{const THREE=window.__THREE;window.__lms=[];window.__simHold=1;window.__mk(n,bd,{lm:'station'});const W=window.__world;
  const st=window.__lms.find(l=>l[0]==='station');const g=W.children.find(o=>o.isGroup&&Math.abs(o.position.x-st[1])<1e-6&&Math.abs(o.position.z-st[3])<1e-6);
  const A=window.__getAnim();const kids=[];g.traverse(o=>{if(o.isGroup&&o!==g)kids.push([o,0])});
  for(let q=0;q<12;q++){A.forEach(f=>{try{f(100000+q*1500)}catch(e){}});kids.forEach(k=>{if(k[2]!==undefined&&Math.abs(k[0].position.x-k[2])>.05)k[1]++;k[2]=k[0].position.x})}
  const mv=kids.filter(k=>k[1]>=3&&k[0].children.some(c=>c.isMesh));const tr=mv.length?mv[0][0]:null;
  for(let t=T-4000;t<=T;t+=16)A.forEach(f=>{try{f(t)}catch(e){}});W.updateMatrixWorld(true);
  if(!tr)return {n,bd,tr:false};const inv=new THREE.Matrix4().copy(g.matrixWorld).invert();
  const B=new THREE.Box3().setFromObject(tr).applyMatrix4(inv);
  /* only the station group is OLD: hide other world children */
  W.children.forEach(o=>{if(o!==g&&o.isObject3D&&!o.isLight){o.userData.__v=o.visible;o.visible=false}});
  tr.traverse(o=>{if(o.isMesh)o.userData.np=1});
  const ck=window.__npCheck({nh:200});
  return {n,bd,tr:true,box:[B.min.x,B.min.y,B.min.z,B.max.x,B.max.y,B.max.z].map(x=>+x.toFixed(4)),info:window.__R3&&window.__R3.trainInfo,
   newTris:ck.newTris,same:ck.coplanar.same,sameK:ck.coplanar.byKind,pierce:ck.pierce.n,pierceK:ck.pierce.byKind,nn:ck.pierce.nn,nnK:ck.pierce.nnK,hits:ck.coplanar.hits.map(h=>{const f=v=>{const q=W.localToWorld(new THREE.Vector3(...v));tr.worldToLocal(q);return q.toArray().map(x=>+x.toFixed(4))};return [h.a,h.b,h.qa.map(f),h.qb.map(f)]}),phits:ck.pierce.hits.slice(0,4)}},[n,bd,T]);
 console.log(JSON.stringify({T,...r,errs:p.errs.length,e0:p.errs.slice(0,2)}));await p.close()}await b.close()})();
