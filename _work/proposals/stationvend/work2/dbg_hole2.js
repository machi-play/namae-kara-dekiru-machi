// node dbg_hole2.js page.html : after a rebuild (scene change), track the world's transform, the bin and the camera target
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1100,height:900}});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+process.argv[2]+'#v1',{timeout:0,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__lgReady,null,{timeout:0});
 const st=()=>p.evaluate(()=>{const {camera,controls,world,scene,THREE}=window.__R3.dbg();let bin=null;scene.traverse(o=>{if(o.isMesh&&o.geometry.type==='CylinderGeometry'&&Math.abs(o.geometry.parameters.radiusTop-.0062)<1e-6)bin=o});
   const f=v=>v.toArray().map(x=>+x.toFixed(3));return JSON.stringify({wp:f(world.position),wr:+world.rotation.y.toFixed(3),ws:+world.scale.x.toFixed(3),bin:bin&&f(bin.getWorldPosition(new THREE.Vector3())),t:f(controls.target),c:f(camera.position),busy:!!window.__R3.busy,foc:(window.__lgFoc||[]).filter(x=>x.k==='station').length})});
 console.log('load',await st());const n0=await p.evaluate(()=>window.__lgBuilt||0);await p.evaluate(()=>window.__lgSet({scene:'夜',cam:'bin'}));
 for(let i=0;i<12;i++){console.log(i*500,await st());await p.waitForTimeout(500)}
 await p.evaluate(()=>window.__lgCam());console.log('cam',await st());await p.waitForTimeout(1500);console.log('cam+1.5',await st());
 await b.close()})();
