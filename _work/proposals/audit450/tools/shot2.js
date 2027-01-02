// node shot2.js app.html jobs.json outdir
// jobs: [{src? (another app.html for this job),n,b,o?,W?,H?,views:[{file, pose:[az,pol,z]} | {file, cam:[x,y,z, tx,ty,tz] (world)} | {file, shed:k, az,pol,d}]}]
// Builds each town with the app's own makeTown/build (instr2's __mk), then draws each view through the app's composer at deviceScaleFactor 2
// and saves the canvas. pose: the app's own fitted view turned by az, tilted to pol, zoomed by z; shed: looks at the k-th house yard (物干し).
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [SRC,JOBS,OUT]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));fs.mkdirSync(OUT,{recursive:true});
const inst=SRC0=>{const INST=path.join(OUT,path.basename(path.dirname(SRC0))+'_'+path.basename(SRC0).replace(/\.html$/,'_shot.html'));
 require('/tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/instr2.js')(SRC0,INST);
 let h=fs.readFileSync(INST,'utf8');const rep=(a,b)=>{if(h.split(a).length!==2)throw new Error('anchor '+a);h=h.replace(a,()=>b)};
 rep("  R3.spin=v=>{controls.autoRotate=v};","  R3.spin=v=>{controls.autoRotate=v};window.__R3g=R3;window.__pose=(az,pol,z)=>{zoomTo=null;rotLeft=0;fit(true);const o=camera.position.clone().sub(controls.target).applyAxisAngle(up,THREE.MathUtils.degToRad(az||0));if(pol){const sp=new THREE.Spherical().setFromVector3(o);sp.phi=THREE.MathUtils.degToRad(pol);o.setFromSpherical(sp)}if(z)o.setLength(o.length()*Math.pow(controls.minDistance/o.length(),z));camera.position.copy(controls.target).add(o);controls.update()};window.__render=(W,H)=>{renderer.setPixelRatio(2);renderer.setSize(W,H,false);composer.setPixelRatio(2);composer.setSize(W,H);camera.aspect=W/H;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);bloom.enabled?composer.render():renderer.render(scene,camera);return renderer.domElement.toDataURL('image/png')};");
 fs.writeFileSync(INST,h);return INST};
const IN={};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const errs=[];
 for(const j of jobs){const W=j.W||1000,H=j.H||700;const p=await b.newPage({viewport:{width:W,height:H}});p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
  const S0=j.src||SRC;IN[S0]=IN[S0]||inst(S0);await p.goto('file://'+IN[S0]);await p.waitForFunction(()=>window.__mk&&window.__pose,null,{timeout:180000});
  const info=await p.evaluate(([n,bd,o])=>{const r=window.__mk(n,bd,o||{});const t=window.__town;return {name:t.name,time:t.time,season:t.season,fx:[...t.fx]}},[j.n,j.b,j.o]);
  await p.waitForFunction(()=>!window.__R3g.busy,null,{timeout:600000,polling:500});await p.waitForTimeout(j.settle||6000);console.log(j.n,j.b,JSON.stringify(info));
  for(const v of j.views){
   const url=await p.evaluate(([v,W,H])=>{const THREE=window.__THREE,r=window.__renderer,c=window.__cam,ctl=window.__ctl;window.__pose(0,0,0);
    if(v.pose)window.__pose(...v.pose);
    else if(v.cam){c.position.set(v.cam[0],v.cam[1],v.cam[2]);c.lookAt(v.cam[3],v.cam[4],v.cam[5]);ctl.target.set(v.cam[3],v.cam[4],v.cam[5])}
    else{const T=window.__town,N=T.lay.N,S=T.lay.all.filter(c=>c.use&&c.use.k==='shed')[v.shed||0],Wd=window.__world;Wd.updateMatrixWorld(true);
     const x=S.i-N/2+.5,z=S.j-N/2+.5,rc=new THREE.Raycaster(Wd.localToWorld(new THREE.Vector3(x,40,z)),new THREE.Vector3(0,-1,0));const ms=[];Wd.traverse(o=>{if(o.isMesh&&!o.isInstancedMesh&&o.visible)ms.push(o)});const hit=rc.intersectObjects(ms,false)[0];
     const t=hit?hit.point.clone():Wd.localToWorld(new THREE.Vector3(x,0,z));t.y+=.1;ctl.target.copy(t);ctl.minDistance=Math.min(ctl.minDistance,v.d*.9);
     c.position.copy(t).add(new THREE.Vector3().setFromSphericalCoords(v.d,THREE.MathUtils.degToRad(v.pol),THREE.MathUtils.degToRad(v.az)));ctl.update()}
    (window.__getFade()||[]).forEach(f=>{try{f()}catch(e){}});return window.__render(W,H)},[v,W,H]);
   fs.writeFileSync(path.join(OUT,v.file),Buffer.from(url.split(',')[1],'base64'));console.log('shot',v.file)}
  await p.close()}
 console.log('errors',errs.length,errs.slice(0,3).join(' | '));await b.close()})();
