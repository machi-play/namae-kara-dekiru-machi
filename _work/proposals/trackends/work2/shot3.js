// node shot3.js jobs.json : [{src,name,date,time,out,W,H,cam:[lx,ly,lz],tgt:[lx,ly,lz],fov,ms|msList,outPat}] station-local camera; ms: time in the train's cycle (or 'info' only)
const {chromium}=require('playwright');const fs=require('fs');const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const jobs=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const inst=src=>{const I=src.replace(/\.html$/,'_s3.html');require(SP+'lg33/q/tools/instr2.js')(src,I);let h=fs.readFileSync(I,'utf8');const a="  R3.spin=v=>{controls.autoRotate=v};";if(h.split(a).length!==2)throw new Error('anchor');h=h.replace(a,()=>a+"window.__R3=R3;");fs.writeFileSync(I,h);return I};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const pages={};const errs=[];let cur={};
 for(const J of jobs){try{let p=pages[J.src];if(!p){p=await b.newPage({viewport:{width:1280,height:900}});p.on('pageerror',e=>errs.push(e.message));
    await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
    await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
    await p.goto('file://'+inst(J.src));await p.waitForFunction(()=>window.__THREE&&window.__mk&&window.__R3,null,{timeout:300000});pages[J.src]=p}
   const key=J.src+J.name+J.date+(J.time||'');
   if(cur[J.src]!==key){await p.evaluate(J=>{window.__lms=[];window.__mk(J.name,J.date,J.time?{time:J.time}:{})},J);await p.waitForFunction(()=>!window.__R3.busy,null,{timeout:600000});await p.waitForTimeout(2500);cur[J.src]=key}
   const info=await p.evaluate(()=>{const c=window.__town.lay.all.find(c=>c.o?.k==='lm'&&c.o.ref.rail),RL=c&&c.o.ref.rail;const X=window.__R3.trainX;
     return RL?{neg:RL.neg.end+':'+RL.neg.cells.map(q=>q.t[0]+(q.railW?'W':'')).join(''),pos:RL.pos.end+':'+RL.pos.cells.map(q=>q.t[0]+(q.railW?'W':'')).join(''),x0:X&&X(0),x4:X&&X(4000)}:null});
   if(J.info){console.log('info',J.name,J.date,JSON.stringify(info));continue}
   const L=J.msList||[J.ms||0];
   for(let k=0;k<L.length;k++){const url=await p.evaluate(([J,ms])=>{const THREE=window.__THREE,r=window.__renderer,cam=window.__cam,W=window.__world;
     window.__getAnim().forEach(f=>{try{f(ms)}catch(e){}});W.updateMatrixWorld(true);
     const st=window.__lms.find(l=>l[0]==='station');const cf=Math.cos(st[4]),sf=Math.sin(st[4]);const toW=(lx,ly,lz)=>W.localToWorld(new THREE.Vector3(st[1]+lx*cf+lz*sf,st[2]+ly,st[3]-lx*sf+lz*cf));
     const Wd=J.W||900,Hd=J.H||560;cam.position.copy(toW(...J.cam));cam.up.set(0,1,0);cam.lookAt(toW(...J.tgt));cam.near=.03;cam.far=500;cam.fov=J.fov||30;cam.aspect=Wd/Hd;cam.clearViewOffset();cam.updateProjectionMatrix();cam.updateMatrixWorld(true);
     window.__ctl.enabled=false;r.setPixelRatio(J.dpr||2);r.setSize(Wd,Hd,false);const C=window.__composer;if(C){C.setPixelRatio(J.dpr||2);C.setSize(Wd,Hd);C.render()}else r.render(window.__scene,cam);return r.domElement.toDataURL(J.jpg?'image/jpeg':'image/png',.9)},[J,L[k]]);
     const out=J.msList?J.outPat.replace('%04d',String(k).padStart(4,'0')):J.out;fs.writeFileSync(out,Buffer.from(url.split(',')[1],'base64'))}
   console.log('ok',J.out||J.outPat,JSON.stringify(info))}catch(e){console.log('FAIL',J.out||J.outPat,e.message.slice(0,300))}}
 console.log('errs',errs.length,errs.slice(0,3).join(' | '));await b.close()})();
