// node dbg_hole.js page.html : where the holed bin really is vs the camera target the panel computes
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1100,height:900}});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+process.argv[2]+'#v1',{timeout:0,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__lgReady,null,{timeout:0});await p.waitForTimeout(4000);
 console.log(await p.evaluate(()=>{const {camera,controls,world,scene,THREE}=window.__R3.dbg();let bin=null;scene.traverse(o=>{if(o.isMesh&&o.geometry.type==='CylinderGeometry'&&Math.abs(o.geometry.parameters.radiusTop-.0062)<1e-6)bin=o});
   const w=bin?bin.getWorldPosition(new THREE.Vector3()):null;const F=window.__lgFoc.find(f=>f.k==='station');
   const chain=[];for(let o=bin;o;o=o.parent)chain.push((o.type)+(o.name?':'+o.name:'')+' p'+o.position.toArray().map(x=>+x.toFixed(2))+' r'+o.rotation.y.toFixed(2)+' s'+o.scale.x.toFixed(2));
   return JSON.stringify({binWorld:w&&w.toArray(),binInWorld:w&&world.worldToLocal(w.clone()).toArray(),camT:controls.target.toArray(),F,chain},null,1)}));
 await b.close()})();
