// node shot.js html jobs.json outdir : jobs [{tag,n,b,o,views:[{tgt:'lake'|'boatK'|'lboatK'|[x,y,z],az,el,dist,fov,W,H,t,dpr}]}]
const {chromium}=require('playwright');const fs=require('fs');const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const [HTML,JOBS,OUT]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});let p=null,errs=[],k=0;
 const fresh=async()=>{if(p)await p.close().catch(()=>{});p=await b.newPage({viewport:{width:800,height:600}});p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
  await p.goto('file://'+HTML);await p.waitForFunction(()=>window.__THREE&&window.__mk&&window.__R3g,null,{timeout:120000})};
 for(const j of jobs){if(k++%4===0)await fresh();errs=[];
  try{const info=await p.evaluate(([n,bd,o])=>window.__mk(n,bd,o),[j.n,j.b,j.o||{}]);await p.waitForFunction(()=>!window.__R3g.busy,null,{timeout:600000,polling:200});
   const meta=await p.evaluate(()=>{const L=window.__town.lay;return {N:L.N,pond:L.pond,nb:window.__boats.length,nl:window.__lboats.length}});
   for(let vi=0;vi<j.views.length;vi++){const v=j.views[vi];
    const url=await p.evaluate(v=>{const r=window.__renderer,c=window.__cam,THREE=window.__THREE;const dpr=v.dpr||2,W=(v.W||800)*dpr,H=(v.H||600)*dpr;r.setPixelRatio(1);r.setSize(W,H,false);c.aspect=W/H;
     const t=v.t||10000;(window.__getAnim()||[]).forEach(f=>{try{f(t)}catch(e){}});const Wd=window.__world;Wd.updateMatrixWorld(true);
     let T;const L=window.__town.lay;if(v.tgt==='lake'){const P=L.pond;T=new THREE.Vector3(P.i0+P.W/2-L.N/2,P.e*.3,P.j0+P.H/2-L.N/2)}
     else if(typeof v.tgt==='string'&&v.tgt.startsWith('lboat')){const ix=+v.tgt.slice(5),g=window.__lboats[ix<0?window.__lboats.length+ix:ix]||window.__lboats[0];T=g.getWorldPosition(new THREE.Vector3())}
     else if(typeof v.tgt==='string'&&v.tgt.startsWith('boat')){const g=window.__boats[+v.tgt.slice(4)]||window.__boats[0];T=g.getWorldPosition(new THREE.Vector3());T.y+=.15}
     else T=new THREE.Vector3(...v.tgt);T.x+=v.dx||0;T.y+=v.dy||0;T.z+=v.dz||0;
     const g0=typeof v.tgt==='string'&&v.tgt.startsWith('boat')?(window.__boats[+v.tgt.slice(4)]||window.__boats[0]):null,az=(v.az||0)+(v.rel&&g0?g0.rotation.y:0),el=v.el===undefined?.5:v.el,d=v.dist||3;if(window.__ctl)window.__ctl.enabled=false;
     c.position.set(T.x+d*Math.cos(el)*Math.sin(az),T.y+d*Math.sin(el),T.z+d*Math.cos(el)*Math.cos(az));c.near=.02;c.far=200;c.fov=v.fov||35;c.updateProjectionMatrix();c.lookAt(T);c.updateMatrixWorld(true);
     (window.__getFade()||[]).forEach(f=>{try{f()}catch(e){}});
     if(window.__composer){window.__composer.setPixelRatio(1);window.__composer.setSize(W,H);window.__composer.render()}else r.render(window.__scene,c);return r.domElement.toDataURL('image/png')},v);
    fs.writeFileSync(OUT+'/'+j.tag+'_'+vi+'.png',Buffer.from(url.split(',')[1],'base64'))}
   console.log(j.tag,info.name,info.time,info.season,JSON.stringify(meta),errs.slice(0,3).join(' | '))}
  catch(e){console.log(j.tag,'FAIL',e.message.slice(0,300));await fresh()}}
 await Promise.race([b.close(),new Promise(r=>setTimeout(r,5000))]);process.exit(0)})();
