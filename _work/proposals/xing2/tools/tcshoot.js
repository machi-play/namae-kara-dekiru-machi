// node tcshoot.js traincar.html outdir v... : per variant, three views of the page's train held at the platform (side of the middle car, a door close-up, the pantograph)
const L=require('./lib.js'),fs=require('fs');const [HTML,OUT,...VS]=process.argv.slice(2);fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await L.launch();
 for(const v of VS){const p=await b.newPage({viewport:{width:900,height:900},deviceScaleFactor:1});const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=L.T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
  await p.goto('file://'+HTML+'#v'+v);await p.waitForFunction(()=>window.__tcReady,null,{timeout:240000});await p.waitForTimeout(1500);
  const views={side:{f:'mid',dx:0,dir:[0.12,0,-1],el:.07,d:1.05},door:{f:'mid',dx:'door',dir:[0.3,0,-1],el:.04,d:.5},panto:{f:'panto',dx:0,dir:[0.55,0,-1],el:.42,d:.42}};
  for(const [tag,V] of Object.entries(views)){const ok=await p.evaluate(([V,v])=>{const R3=window.__R3,{world,THREE}=R3.dbg();const F=window.__tcFoc[V.f];if(!F)return false;world.updateMatrixWorld(true);
     const up=new THREE.Vector3(0,1,0),fx=new THREE.Vector3(1,0,0).applyAxisAngle(up,F.face||0);const dxs={1:.05,2:.115,3:-.15,4:0};const tl=F.p.clone().addScaledVector(fx,V.dx==='door'?dxs[v]:0);
     const sc=world.getWorldScale(new THREE.Vector3()).x;const dl=new THREE.Vector3(...V.dir).normalize().applyAxisAngle(up,F.face||0);const off=dl.multiplyScalar(Math.cos(V.el)).add(new THREE.Vector3(0,Math.sin(V.el),0)).multiplyScalar(V.d);
     R3.setPose({p:world.localToWorld(tl.clone().add(off)),t:world.localToWorld(tl.clone())});window.__npLock=true;return true},[V,+v]);
    await p.waitForTimeout(900);const url=await p.evaluate(()=>{const {renderer,scene,camera}=window.__R3.dbg();renderer.render(scene,camera);return renderer.domElement.toDataURL('image/png')});fs.writeFileSync(`${OUT}/v${v}_${tag}.png`,Buffer.from(url.split(',')[1],'base64'))}
  console.log('v'+v,'errs',errs.length,errs.slice(0,2).join('|'));await p.close()}
 await b.close()})();
