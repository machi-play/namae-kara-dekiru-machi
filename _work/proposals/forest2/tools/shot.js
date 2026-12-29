// node shot.js app.html OUTPREFIX 'tag|name|bd|optsjson;...' 'vtag:az:pol:z,...'
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [SRC,OUT,LIST,VIEWS]=process.argv.slice(2);const INST=SRC.replace(/\.html$/,'_shot.html');
require('/tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/instr2.js')(SRC,INST);
let h=fs.readFileSync(INST,'utf8');const rep=(a,b)=>{if(h.split(a).length!==2)throw new Error('anchor '+a);h=h.replace(a,()=>b)};
rep("  R3.spin=v=>{controls.autoRotate=v};","  R3.spin=v=>{controls.autoRotate=v};window.__draw=t=>draw(t);window.__R3g=R3;window.__pose=(az,pol,z)=>{zoomTo=null;rotLeft=0;fit(true);const o=camera.position.clone().sub(controls.target).applyAxisAngle(up,THREE.MathUtils.degToRad(az||0));if(pol){const sp=new THREE.Spherical().setFromVector3(o);sp.phi=THREE.MathUtils.degToRad(pol);o.setFromSpherical(sp)}if(z)o.setLength(o.length()*Math.pow(controls.minDistance/o.length(),z));camera.position.copy(controls.target).add(o);controls.update()};");
rep("composer=new PP[0].EffectComposer(renderer,rt);","composer=new PP[0].EffectComposer(renderer,rt);window.__composer=composer;");
fs.writeFileSync(INST,h);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:900,height:640},deviceScaleFactor:2});const errs=[];
 p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.text().startsWith('CELL'))console.log(m.text())});p.on('crash',()=>{console.log('CRASH');process.exit(3)});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.goto('file://'+INST,{timeout:0,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__mk&&window.__draw,null,{timeout:0,polling:1000});
 for(const it of LIST.split(';')){const [tag,n,bd,oj]=it.split('|');const O=oj?JSON.parse(oj):{};O.time=O.time||'昼';
  await p.evaluate(([n,bd,O])=>window.__mk(n,bd,O),[n,bd,O]);await p.waitForFunction(()=>window.__R3g&&!window.__R3g.busy,null,{timeout:0,polling:1000});await p.waitForTimeout(9000);console.log('built',tag);
  for(const v of VIEWS.split(',')){const [vt,az,pol,z,tx,tz]=v.split(':');
   const du=await p.evaluate(([az,pol,z,tx,tz,raw])=>{document.getElementById('opw')?.remove();
    if(raw[1]==='cell'){/* catalog framing: a tree plot (given, or the middle one), from distance d at elevation el, turned az from the first view */const [,,ci,cj,d,el,a2]=raw,L=window.__town.lay,N=L.N,TH=window.__THREE;let c;
      if(ci!==''){c=L.C[+ci][+cj]}else{const cs=L.all.filter(c=>c.o&&c.o.k==='t'&&c.e<=1),m=cs.reduce((a,c)=>({i:a.i+c.i/cs.length,j:a.j+c.j/cs.length}),{i:0,j:0});c=cs.reduce((a,c)=>Math.hypot(c.i-m.i,c.j-m.j)<Math.hypot(a.i-m.i,a.j-m.j)?c:a);console.log('CELL',c.i,c.j)}
      window.__pose(+a2||0,0,0);const W=window.__world;W.updateMatrixWorld(true);const tg=W.localToWorld(new TH.Vector3(c.i-N/2+.5,c.e*.3,c.j-N/2+.5)),cam=window.__cam,ctl=window.__ctl,o=cam.position.clone().sub(ctl.target);const sp=new TH.Spherical().setFromVector3(o);sp.radius=+d;sp.phi=TH.MathUtils.degToRad(90-(+el));o.setFromSpherical(sp);ctl.target.copy(tg);cam.position.copy(tg).add(o);ctl.update()}
    else{window.__pose(az,pol,z);if(tx){const c=window.__ctl,d=new window.__THREE.Vector3(tx,0,tz);c.target.add(d);window.__cam.position.add(d);c.update()}}const W=1600,H=1000,R=window.__renderer;R.setPixelRatio(1);R.setSize(W,H,false);window.__cam.aspect=W/H;window.__cam.updateProjectionMatrix();window.__composer.setPixelRatio(1);window.__composer.setSize(W,H);for(let k=0;k<3;k++)window.__draw(performance.now()+k*20000);return R.domElement.toDataURL('image/png')},[+az,+pol,+z,tx?+tx:0,tz?+tz:0,v.split(':')]);
   fs.writeFileSync(OUT+'_'+tag+'_'+vt+'.png',Buffer.from(du.split(',')[1],'base64'));console.log('shot',tag,vt)}}
 console.log('errors',errs.length,errs.slice(0,3).join(' | '));await b.close()})();
