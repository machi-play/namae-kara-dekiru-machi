// node stairs.js inst.html n out.json [only|-] [season] : the 64-town path gate's towns (n seeded towns with every path landmark forced + 4 road-less zoo towns).
// Overlap: every wayP part (bed, edging piece, stone, snow bank; boxes recorded by the instrumented copy) above its own ground (+1 mm) against every triangle of every other mesh (Box3.intersectsTriangle, in 3D):
// any hit is a path part running into something (a step, a cheek wall, a landing, a plinth, a kerb). Also the zoo's stair flights: the floor at the foot of each flight (SR.zp) must be at least 10 cm long at the bottom step's level and open to the lower area.
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [HTML,NT,OUT,ONLY,SEASON]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
let p=null,errs=[];const fresh=async()=>{if(p)await p.close().catch(()=>{});p=await b.newPage({viewport:{width:320,height:240}});p.setDefaultTimeout(600000);p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
 await p.goto('file://'+HTML);await p.waitForFunction(()=>window.__mk&&window.__THREE,null,{timeout:600000})};
const K='春夏秋冬山川海空花月星雪風光美優香奈太郎一二大小明陽翔結愛真心希彩桜葵蓮湊悠陸樹健誠勇翼和平正直池湖丘坂車人歌泉城寺塔本学噴遊虎';let s=23;const R=()=>{s=(s*1103515245+12345)&0x7fffffff;return s/0x7fffffff};
const LMs=['castle','temple','stadium','hospital','hall','onsen','clock','light','fountain','library','park','newtown','arcade','zoo','school','','heart','tower','lookout','torii'];
const jobs=[['心桜','2014-06-12','zoo'],['冬真','2014-08-16','zoo'],['陸空','1994-12-27','zoo'],['翼空','1991-09-11','zoo']];
for(let t=0;t<+NT;t++)jobs.push([K[Math.floor(R()*K.length)]+(R()<.7?K[Math.floor(R()*K.length)]:''),`${1960+Math.floor(R()*60)}-${String(1+Math.floor(R()*12)).padStart(2,'0')}-${String(1+Math.floor(R()*28)).padStart(2,'0')}`,LMs[t%LMs.length]]);
if(ONLY&&ONLY!=='-'){const k=ONLY.split(',');for(let i=jobs.length-1;i>=0;i--)if(!k.includes(jobs[i][2])&&!k.includes(jobs[i][0]))jobs.splice(i,1)}
const res=[];let tot=0,nparts=0,nhit=0,nland=0,nlbad=0;
let retry=0;for(let t=0;t<jobs.length;t++){const [n,bd,lm]=jobs[t];if(t%8===0)await fresh();errs=[];
 try{const info=await p.evaluate(([n,bd,lm,SEA])=>{window.__wpB=[];window.__zpF=[];return window.__mk(n,bd,{lm:lm||undefined,season:SEA})},[n,bd,lm,SEASON||'冬']);await p.waitForFunction(()=>!window.__R3.busy,null,{polling:200});
  const r=await p.evaluate(([info])=>{const THREE=window.__THREE,W=window.__world;W.updateMatrixWorld(true);const iw=W.matrixWorld.clone().invert();
   const parts=(window.__wpB||[]).map(q=>{const [x0,x1,z0,z1,y0,y1,k,y]=q;return {k,y,b:new THREE.Box3(new THREE.Vector3(x0,Math.max(y0,y+.001),z0),new THREE.Vector3(x1,y1,z1))}}).filter(q=>q.b.max.y>q.b.min.y);
   const G=new Map(),C=.25,key=(i,j)=>i+','+j;parts.forEach((q,n)=>{for(let i=Math.floor(q.b.min.x/C);i<=Math.floor(q.b.max.x/C);i++)for(let j=Math.floor(q.b.min.z/C);j<=Math.floor(q.b.max.z/C);j++){const k=key(i,j);if(!G.has(k))G.set(k,[]);G.get(k).push(n)}});
   const all=new THREE.Box3();parts.forEach(q=>all.union(q.b));const hits=[],seen=new Set(),tri=new THREE.Triangle(),tb=new THREE.Box3();
   W.traverse(o=>{if(!o.isMesh||!o.visible||o.userData.wp||!parts.length)return;let vis=true;for(let a=o;a;a=a.parent)if(a.visible===false)vis=false;if(!vis)return;if(!o.geometry.boundingBox)o.geometry.computeBoundingBox();
     const ms=[];const L=new THREE.Matrix4().multiplyMatrices(iw,o.matrixWorld);if(o.isInstancedMesh){for(let i=0;i<o.count;i++){const m=new THREE.Matrix4();o.getMatrixAt(i,m);ms.push(L.clone().multiply(m))}}else ms.push(L);
     const g=o.geometry,pos=g.attributes.position,idx=g.index,n=idx?idx.count:pos.count;
     ms.forEach(m=>{if(!g.boundingBox.clone().applyMatrix4(m).intersectsBox(all))return;for(let i=0;i+2<n;i+=3){tri.a.fromBufferAttribute(pos,idx?idx.getX(i):i).applyMatrix4(m);tri.b.fromBufferAttribute(pos,idx?idx.getX(i+1):i+1).applyMatrix4(m);tri.c.fromBufferAttribute(pos,idx?idx.getX(i+2):i+2).applyMatrix4(m);
       tb.setFromPoints([tri.a,tri.b,tri.c]);if(!tb.intersectsBox(all))continue;const cand=new Set();for(let a=Math.floor(tb.min.x/C);a<=Math.floor(tb.max.x/C);a++)for(let c=Math.floor(tb.min.z/C);c<=Math.floor(tb.max.z/C);c++)(G.get(key(a,c))||[]).forEach(x=>cand.add(x));
       cand.forEach(x=>{const q=parts[x];if(!tb.intersectsBox(q.b)||!q.b.intersectsTriangle(tri))return;const col=o.material&&!Array.isArray(o.material)&&o.material.color?o.material.color.getHexString():'multi';const id=x+'|'+o.id;if(seen.has(id))return;seen.add(id);
         hits.push({part:q.k,at:[+((q.b.min.x+q.b.max.x)/2).toFixed(3),+q.b.min.y.toFixed(3),+((q.b.min.z+q.b.max.z)/2).toFixed(3)],hit:col,type:o.type,name:o.name||'',up:+(tb.max.y-q.y).toFixed(3)})})}})});
   /* the zoo flights' feet: along the flight's way down, from its bottom step 3 cm over the floor, the first thing hit (the floor's length before the end wall); the floor under it every 2 cm at the foot's level;
      and from the middle of that floor, out to its open side (to the lower area), at least 30 cm clear 5 cm over the floor, the ground there within 4 cm of the floor's level (a kerb at most) */
   const rc=new THREE.Raycaster(),ms=[];W.traverse(o=>{if(o.isMesh&&o.visible&&!o.userData.wp)ms.push(o)});const cast=(p,d,far)=>{rc.set(W.localToWorld(p.clone()),d.clone().transformDirection(W.matrixWorld));rc.far=far*W.getWorldScale(new THREE.Vector3()).x;const h=rc.intersectObjects(ms,false)[0];return h?W.worldToLocal(h.point.clone()):null};
   const land=(window.__zpF||[]).map(f=>{const P0=new THREE.Vector3(f.x,f.tn+.03,f.z),d=new THREE.Vector3(f.dx,0,f.dz),h=cast(P0,d,1),L=h?Math.hypot(h.x-f.x,h.z-f.z):1;let fl=0,ok=true;
     for(let s=.02;s<Math.min(L,.15);s+=.02){const q=cast(P0.clone().addScaledVector(d,s).setY(f.tn+.2),new THREE.Vector3(0,-1,0),.5);if(!q||Math.abs(q.y-f.tn)>.006)ok=false}
     const m=P0.clone().addScaledVector(d,Math.min(L,.15)/2).setY(f.tn+.05),out=Math.max(...[1,-1].map(sd=>{const o=cast(m,new THREE.Vector3(sd*f.a,0,sd*f.b),1);return o?Math.hypot(o.x-m.x,o.z-m.z):1})),
       step=Math.max(...[.12,.2,.28].map(s=>{const q=cast(m.clone().add(new THREE.Vector3(f.a*s,.3,f.b*s)),new THREE.Vector3(0,-1,0),1);return q?Math.abs(q.y-f.tn):1}));return {at:[+f.x.toFixed(3),+f.tn.toFixed(3),+f.z.toFixed(3)],floor:+L.toFixed(3),level:ok,open:+out.toFixed(3),step:+step.toFixed(3),pass:L>=.1&&ok&&out>=.3&&step<=.04}});
   return {info,parts:parts.length,hits,land}},[info]);
  retry=0;r.errs=errs.slice();r.n=n;r.bd=bd;r.lmReq=lm;res.push(r);tot+=errs.length;nparts+=r.parts;nhit+=r.hits.length;r.land.forEach(l=>{nland++;if(!l.pass)nlbad++});
  if(errs.length||r.hits.length||r.land.length)console.log(t,n,bd,lm,JSON.stringify({lm:r.info.lm,parts:r.parts,nh:r.hits.length,hits:r.hits.slice(0,4),land:r.land,errs:errs.slice(0,2)}))}
 catch(e){if(/crashed|closed/.test(e.message)&&retry<2){retry++;console.log(t,n,'crash, retry');await fresh();t--;continue}retry=0;res.push({n,bd,lm,fail:e.message.slice(0,300)});tot++;console.log(t,n,'FAIL',e.message.slice(0,300));await fresh()}}
fs.writeFileSync(OUT,JSON.stringify(res));console.log('towns',res.length,'errors',tot,'parts',nparts,'overlaps',nhit,'zoo flights',nland,'without a floor at the foot',nlbad,'fails',res.filter(r=>r.fail).length);await b.close();process.exit(0)})();
