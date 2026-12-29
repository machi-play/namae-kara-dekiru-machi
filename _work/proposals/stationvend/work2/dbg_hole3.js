// node dbg_hole3.js page.html cam : the camera and target vs the bin after the panel's camera is set
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1100,height:900}});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+process.argv[2]+'#v1',{timeout:0,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__lgReady,null,{timeout:0});
 const st=()=>p.evaluate(()=>{const {camera,controls,scene,THREE}=window.__R3.dbg();let bin=null;scene.traverse(o=>{if(o.isMesh&&o.geometry.type==='CylinderGeometry'&&Math.abs(o.geometry.parameters.radiusTop-.0062)<1e-6)bin=o});
   const f=v=>v.toArray().map(x=>+x.toFixed(3));return JSON.stringify({bin:bin&&f(bin.getWorldPosition(new THREE.Vector3())),t:f(controls.target),c:f(camera.position),q:f(camera.quaternion),mk:document.getElementById('mk').hidden,fig:JSON.stringify(document.getElementById('fig').getBoundingClientRect()),sy:scrollY,minD:controls.minDistance,lock:window.__lgLock})});
 console.log('ready',await st());await p.evaluate(c=>window.__lgSet({cam:c}),process.argv[3]);for(let i=0;i<5;i++){await p.waitForTimeout(700);console.log(i,await st())}
 await b.close()})();
