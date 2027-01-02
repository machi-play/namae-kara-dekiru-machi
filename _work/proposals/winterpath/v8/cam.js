// node cam.js page.html outdir town x,y,z d el az vars(csv) scenes(csv) [tag] : one close-up of a spot (town frame) per variant and scene, at DSF 2 -> outdir/{tag}_v{v}_{scene}.png
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [HTML,OUT,TW,XYZ,D,EL,AZ,VV,SS,TAG]=process.argv.slice(2);require('fs').mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:640,height:480},deviceScaleFactor:2,reducedMotion:'reduce'});
 const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+HTML+'#v0');await p.waitForFunction(()=>window.__lgReady,null,{timeout:600000});
 for(const s of SS.split(','))for(const v of VV.split(',').map(Number)){const n0=await p.evaluate(()=>window.__lgBuilt||0);await p.evaluate(([t,v,s])=>window.__lgSet({town:t,v,scene:s,cam:'path'}),[+TW,v,s]);
  await p.waitForFunction(n=>(window.__lgBuilt||0)>n&&!window.__R3.busy,n0,{timeout:600000});await p.waitForTimeout(4000);
  await p.evaluate(([xyz,d,el,az])=>{const [x,y,z]=xyz.split(',').map(Number),R3=window.__R3,{world,THREE}=R3.dbg();const t=world.localToWorld(new THREE.Vector3(x,y,z)),sc=world.getWorldScale(new THREE.Vector3()).x;
     const off=new THREE.Vector3(Math.sin(az)*Math.cos(el),Math.sin(el),Math.cos(az)*Math.cos(el)).multiplyScalar(d*sc);R3.dbg().controls.minDistance=.01;R3.setPose({p:t.clone().add(off),t});window.__lgLock=true},[XYZ,+D,+EL,+AZ]);
  await p.waitForTimeout(1500);await p.evaluate(([xyz,d,el,az])=>{const [x,y,z]=xyz.split(',').map(Number),R3=window.__R3,{world,THREE}=R3.dbg();const t=world.localToWorld(new THREE.Vector3(x,y,z)),sc=world.getWorldScale(new THREE.Vector3()).x;
     const off=new THREE.Vector3(Math.sin(az)*Math.cos(el),Math.sin(el),Math.cos(az)*Math.cos(el)).multiplyScalar(d*sc);R3.dbg().controls.minDistance=.01;R3.setPose({p:t.clone().add(off),t});window.__lgLock=true},[XYZ,+D,+EL,+AZ]);
  await p.waitForTimeout(600);console.log(TAG,v,s,'dist/d',await p.evaluate(()=>{const {camera,controls,world,THREE,renderer,scene}=window.__R3.dbg();renderer.render(scene,camera);return [+(camera.position.distanceTo(controls.target)/world.getWorldScale(new THREE.Vector3()).x).toFixed(3),camera.fov,camera.zoom,JSON.stringify(camera.view),camera.near,camera.projectionMatrix.elements[0].toFixed(2),world.position.toArray().map(v=>+v.toFixed(2))]}));await p.locator('#fig canvas').screenshot({path:`${OUT}/${TAG||'c'}_v${v}_${s}.png`})}
 console.log('errors',errs.length,errs.slice(0,3).join(' | '));await b.close()})();
