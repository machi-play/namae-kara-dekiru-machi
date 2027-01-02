// node shot.js app.html jobs.json outdir
// jobs: [{n,b,o?,views:[{file, look?:[tx,ty,tz,azDeg,polDeg,dist] (town-local target), pose?:[az,pol,z]}]}]
// Builds each town through the app's own build (instr2 + a camera hook), waits until it stands, then screenshots each view (deviceScaleFactor 2).
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [SRC,JOBS,OUT]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));fs.mkdirSync(OUT,{recursive:true});
const INST=path.join(OUT,path.basename(SRC).replace(/\.html$/,'_shot.html'));
require('/tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/instr2.js')(SRC,INST);
let h=fs.readFileSync(INST,'utf8');const rep=(a,b)=>{if(h.split(a).length!==2)throw new Error('anchor '+a);h=h.replace(a,()=>b)};
rep("  R3.spin=v=>{controls.autoRotate=v};","  R3.spin=v=>{controls.autoRotate=v};window.__R3g=R3;window.__pose=(az,pol,z)=>{zoomTo=null;rotLeft=0;fit(true);const o=camera.position.clone().sub(controls.target).applyAxisAngle(up,THREE.MathUtils.degToRad(az||0));if(pol){const sp=new THREE.Spherical().setFromVector3(o);sp.phi=THREE.MathUtils.degToRad(pol);o.setFromSpherical(sp)}if(z)o.setLength(o.length()*Math.pow(controls.minDistance/o.length(),z));camera.position.copy(controls.target).add(o);controls.update()};window.__look=(x,y,z,az,pol,d)=>{zoomTo=null;rotLeft=0;controls.autoRotate=false;controls.minDistance=Math.min(controls.minDistance,d*.9);world.updateMatrixWorld(true);const t=world.localToWorld(new THREE.Vector3(x,y,z));controls.target.copy(t);camera.position.copy(t).add(new THREE.Vector3().setFromSphericalCoords(d,THREE.MathUtils.degToRad(pol),THREE.MathUtils.degToRad(az)));controls.update()};");
rep("R3.buildGen=function*(T){","R3.buildGen=function*(T){window.__town=T;");
fs.writeFileSync(INST,h);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const errs=[];
 for(const j of jobs){const p=await b.newPage({viewport:{width:j.W||1000,height:j.H||750},deviceScaleFactor:2});p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
  await p.goto('file://'+INST);await p.waitForFunction(()=>window.__R3g&&document.querySelector('#stage canvas'),null,{timeout:180000});
  await p.evaluate(([n,bd])=>{document.getElementById('n1').value=n;document.getElementById('b1').value=bd;document.getElementById('f').requestSubmit()},[j.n,j.b]);
  await p.waitForTimeout(3000);await p.waitForFunction(()=>window.__town&&!window.__R3g.busy,null,{timeout:600000,polling:500});await p.waitForTimeout(j.settle||9000);
  if(j.js)await p.evaluate(j.js);
  const T=await p.evaluate(()=>{const t=window.__town;return {name:t.name,time:t.time,season:t.season,fx:[...t.fx]}}).catch(()=>null);console.log(j.n,j.b,JSON.stringify(T));
  for(const v of j.views){if(v.look)await p.evaluate(a=>window.__look(...a),v.look);else if(v.pose)await p.evaluate(a=>window.__pose(...a),v.pose);
   await p.waitForTimeout(v.wait||2500);await p.screenshot({path:path.join(OUT,v.file)});console.log('shot',v.file)}
  await p.close()}
 console.log('errors',errs.length,errs.slice(0,3).join(' | '));await b.close()})();
