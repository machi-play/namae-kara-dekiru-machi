// node zprobe.js page.html out v town : oblique close views of every path mesh (vertex-coloured, kept out of the snow) of the test page, variant v, in winter
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [HTML,OUT,V,TW,SEA]=process.argv.slice(2);require('fs').mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:900,height:700},deviceScaleFactor:1,reducedMotion:'reduce'});
 const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+HTML+'#v'+V);await p.waitForFunction(()=>window.__lgReady,null,{timeout:600000});
 const n0=await p.evaluate(()=>window.__lgBuilt||0);await p.evaluate(([t,v,s])=>window.__lgSet({town:t,v,scene:s,cam:'path'}),[+TW,+V,SEA||'冬']);
 await p.waitForFunction(n=>(window.__lgBuilt||0)>n&&!window.__R3.busy,n0,{timeout:600000});await p.waitForTimeout(2000);
 const boxes=await p.evaluate(()=>{const {world,THREE}=window.__R3.dbg();world.updateMatrixWorld(true);const out=[];world.traverse(o=>{if(o.isMesh&&o.userData.nosnow&&o.material&&o.material.vertexColors&&o.material.flatShading&&o.geometry.attributes.color){const bb=new THREE.Box3().setFromObject(o);const c=bb.getCenter(new THREE.Vector3()),s=bb.getSize(new THREE.Vector3());out.push([c.x,c.y,c.z,s.x,s.z])}});return out});
 console.log(JSON.stringify(boxes.map(b=>b.map(v=>+v.toFixed(2)))));
 for(let i=0;i<boxes.length;i++){const [x,y,z,sx,sz]=boxes[i];for(const [k,az] of [[0,.6],[1,2.2],[2,3.8],[3,5.4]]){
   await p.evaluate(([x,y,z,d,az])=>{const R3=window.__R3,{world,THREE}=R3.dbg();const t=world.localToWorld(new THREE.Vector3(x,y,z)),sc=world.getWorldScale(new THREE.Vector3()).x;
     const off=new THREE.Vector3(Math.sin(az)*Math.cos(.7),Math.sin(.7),Math.cos(az)*Math.cos(.7)).multiplyScalar(d*sc);R3.dbg().controls.minDistance=.01;R3.setPose({p:t.clone().add(off),t});window.__lgLock=true},[x,y,z,Math.max(sx,sz)*1.3+.8,az]);
   await p.waitForTimeout(400);await p.locator('#fig canvas').screenshot({path:`${OUT}/m${i}_${k}.png`})}}
 console.log('errors',errs.length);await b.close()})();
