// node pgate.js inst.html n out.json [only|-] [season] : (season default 冬) n winter towns (seeded names, path landmarks forced) + 4 road-less zoo towns; page errors; for every winter footpath slab (wayW):
// floating (ground under each corner/centre must reach the slab's underside) and coplanar same-facing pairs (parallel <0.5deg, distance <2mm, overlap >0) with anything else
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
const res=[];let tot=0,nslab=0,nfl=0,ncp=0;
let retry=0;for(let t=0;t<jobs.length;t++){const [n,bd,lm]=jobs[t];if(t%8===0)await fresh();errs=[];
 try{const info=await p.evaluate(([n,bd,lm,SEA])=>window.__mk(n,bd,{lm:lm||undefined,season:SEA}),[n,bd,lm,SEASON||'冬']);await p.waitForFunction(()=>!window.__R3.busy,null,{polling:200});
  const r=await p.evaluate(([info])=>{const THREE=window.__THREE,W=window.__world;W.updateMatrixWorld(true);const iw=W.matrixWorld.clone().invert();
   const slabs=[];W.traverse(o=>{if(o.isMesh&&o.userData.nosnow&&(Array.isArray(o.material)?o.material[2]&&o.material[2].map&&o.geometry.type==='BoxGeometry':!!o.userData.wp))slabs.push(o)});
   const local=o=>new THREE.Matrix4().multiplyMatrices(iw,o.matrixWorld);const tris=(g,M,out,bb)=>{const pos=g.attributes.position,idx=g.index,n=idx?idx.count:pos.count;
     for(let i=0;i<n;i+=3){const v=[0,1,2].map(k=>new THREE.Vector3().fromBufferAttribute(pos,idx?idx.getX(i+k):i+k).applyMatrix4(M));if(bb&&!new THREE.Box3().setFromPoints(v).intersectsBox(bb))continue;out.push(v)}};
   const nrm=t=>new THREE.Vector3().subVectors(t[1],t[0]).cross(new THREE.Vector3().subVectors(t[2],t[0])).normalize();
   const sep=(X,Y)=>{for(let i=0;i<3;i++){const p0=X[i],p1=X[(i+1)%3],ax=[-(p1[1]-p0[1]),p1[0]-p0[0]];let a0=1e9,a1=-1e9,b0=1e9,b1=-1e9;X.forEach(q=>{const s=q[0]*ax[0]+q[1]*ax[1];a0=Math.min(a0,s);a1=Math.max(a1,s)});Y.forEach(q=>{const s=q[0]*ax[0]+q[1]*ax[1];b0=Math.min(b0,s);b1=Math.max(b1,s)});if(a1<=b0+1e-6||b1<=a0+1e-6)return true}return false};
   const out={info,slabs:slabs.length,float:[],cop:[]};const rc=new THREE.Raycaster();
   slabs.forEach(sl=>{const M=local(sl);const bb=sl.geometry.boundingBox||(sl.geometry.computeBoundingBox(),sl.geometry.boundingBox);const lb=bb.clone().applyMatrix4(M),eb=lb.clone().expandByScalar(.004);
     /* floating: straight down from above each corner (2 mm in) and the centre, the first surface that is not this slab must be at or above the slab's underside */
     const others=[];W.traverse(o=>{if(o.isMesh&&o!==sl&&o.visible)others.push(o)});
     [[.002,.002],[.998,.002],[.002,.998],[.998,.998],[.5,.5]].forEach(([fx,fz])=>{const x=lb.min.x+(lb.max.x-lb.min.x)*fx,z=lb.min.z+(lb.max.z-lb.min.z)*fz;const o=W.localToWorld(new THREE.Vector3(x,lb.max.y+.5,z)),d=W.localToWorld(new THREE.Vector3(x,lb.max.y-.5,z)).sub(o).normalize();
       rc.set(o,d);rc.far=10;const hs=rc.intersectObjects(others,false).map(h=>W.worldToLocal(h.point.clone()).y).filter(y=>y<lb.max.y+.0005);const gy=hs.length?Math.max(...hs):-1e9;if(gy<lb.min.y-1e-4)out.float.push([sl.id,fx,fz,+(lb.min.y-gy).toFixed(4)])});
     const S=[];tris(sl.geometry,M,S);const O=[];W.traverse(o=>{if(!o.isMesh||o===sl||!o.visible)return;if(!o.geometry.boundingBox)o.geometry.computeBoundingBox();
       const ms=[];if(o.isInstancedMesh){for(let i=0;i<o.count;i++){const m=new THREE.Matrix4();o.getMatrixAt(i,m);ms.push(local(o).multiply(m))}}else ms.push(local(o));
       ms.forEach(m=>{if(!o.geometry.boundingBox.clone().applyMatrix4(m).intersectsBox(eb))return;const t=[];tris(o.geometry,m,t,eb);t.forEach(x=>O.push({t:x,o}))})});
     S.forEach(a=>{const na=nrm(a);O.forEach(c=>{const nc=nrm(c.t);if(na.dot(nc)<Math.cos(.5*Math.PI/180))return;const d=Math.abs(na.dot(new THREE.Vector3().subVectors(c.t[0],a[0])));if(d>=.002)return;
       const u=new THREE.Vector3().subVectors(a[1],a[0]).normalize(),w=new THREE.Vector3().crossVectors(na,u),P=t=>t.map(q=>[q.dot(u),q.dot(w)]),A=P(a),C=P(c.t);if(sep(A,C)||sep(C,A))return;
       out.cop.push([na.toArray().map(v=>+v.toFixed(2)).join(','),+d.toFixed(4),c.o.type,c.o.material&&c.o.material.color?c.o.material.color.getHexString():'multi'].join(' '))})})});
   return out},[info]);
  retry=0;r.errs=errs.slice();r.n=n;r.bd=bd;r.lmReq=lm;res.push(r);tot+=errs.length;nslab+=r.slabs;nfl+=r.float.length;ncp+=r.cop.length;
  if(errs.length||r.float.length||r.cop.length)console.log(t,n,bd,lm,JSON.stringify({ter:r.info.ter,lm:r.info.lm,slabs:r.slabs,float:r.float.slice(0,4),cop:r.cop.slice(0,4),errs:errs.slice(0,2)}))}
 catch(e){if(/crashed|closed/.test(e.message)&&retry<2){retry++;console.log(t,n,'crash, retry');await fresh();t--;continue}retry=0;res.push({n,bd,lm,fail:e.message.slice(0,300)});tot++;console.log(t,n,'FAIL',e.message.slice(0,300));await fresh()}}
fs.writeFileSync(OUT,JSON.stringify(res));console.log('towns',res.length,'errors',tot,'slabs',nslab,'floating',nfl,'coplanar',ncp,'fails',res.filter(r=>r.fail).length);await b.close();process.exit(0)})();
