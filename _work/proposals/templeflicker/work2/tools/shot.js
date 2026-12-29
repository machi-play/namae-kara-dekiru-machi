// node shot.js app_inst.html out_prefix views.json : build 悟 (temple, spring noon) and shoot each view at DSF 2; a view gives eye and target in the temple's local frame
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [SRC,OUT,VJ]=process.argv.slice(2);const V=JSON.parse(fs.readFileSync(VJ,'utf8'));const H=SRC.replace(/\.html$/,'_shot.html');
let h=fs.readFileSync(SRC,'utf8');const a="  R3.spin=v=>{controls.autoRotate=v};";if(h.split(a).length!==2)throw new Error('anchor');
h=h.replace(a,()=>a+"window.__draw=t=>draw(t);window.__R3g=R3;");fs.writeFileSync(H,h);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const errs=[];
 const p=await b.newPage({viewport:{width:524,height:358},deviceScaleFactor:2});p.on('pageerror',e=>errs.push(e.message));
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'}));
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+H);await p.waitForFunction(()=>window.__mk&&window.__draw,null,{timeout:120000});await p.waitForTimeout(1500);
 await p.evaluate(()=>window.__mk('悟','2000-04-01',{}));await p.waitForFunction(()=>window.__R3g&&!window.__R3g.busy,null,{timeout:600000});await p.waitForTimeout(1500);
 for(const v of V){const url=await p.evaluate(v=>{const L=window.__lms.find(l=>l[0]==='temple'),THREE=window.__THREE,[,x,y,z,f]=L,Wd=window.__world;Wd.updateMatrixWorld(true);
   const w=q=>Wd.localToWorld(new THREE.Vector3(...q).applyAxisAngle(new THREE.Vector3(0,1,0),f).add(new THREE.Vector3(x,y,z)));
   const r=window.__renderer,c=window.__cam,W=v.W||524,H=v.H||358;r.setPixelRatio(2);r.setSize(W,H,false);c.aspect=W/H;if(window.__ctl)window.__ctl.enabled=false;
   c.position.copy(w(v.e));c.near=.01;c.fov=v.fov||40;c.updateProjectionMatrix();c.lookAt(w(v.t));c.updateMatrixWorld(true);(window.__getFade()||[]).forEach(f=>{try{f()}catch(e){}});
   if(window.__composer){window.__composer.setPixelRatio(2);window.__composer.setSize(W,H);window.__composer.render()}else r.render(window.__scene,c);return r.domElement.toDataURL('image/png')},v);
  fs.writeFileSync(OUT+'_'+v.n+'.png',Buffer.from(url.split(',')[1],'base64'))}
 console.log('errors',errs.length,errs.slice(0,2).join('|'));await b.close()})();
