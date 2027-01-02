// node shot.js jobs.json app.html::outPrefix ... ; jobs [{n,bd,time,season,k,tun,dist,el,az,ty,out,fov,tf,w,h,def}]
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [JOBS,...APPS]=process.argv.slice(2);const prep=SRC=>{const INST=SRC.replace(/\.html$/,'_shot.html');
require('/tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/instr2.js')(SRC,INST);
let h=fs.readFileSync(INST,'utf8');const rep=(a,b,opt)=>{if(h.split(a).length!==2){if(opt)return;throw new Error('anchor '+a)}h=h.replace(a,()=>b)};
rep("const TUNP=[];","const TUNP=[];window.__TUNP=TUNP;");rep("const P=[],pos=(s,u,o)=>","const P=window.__WP=[],pos=(s,u,o)=>");
rep("if(!RV){const lift=floorAt(","if(!RV&&!window.__noLift){const lift=floorAt(",1);
rep("/* when zoomed in, look at the town rather than the rock below it */\n    {","/* when zoomed in, look at the town rather than the rock below it */\n    if(!window.__noLift){",1);
rep("  R3.spin=v=>{controls.autoRotate=v};","  R3.spin=v=>{controls.autoRotate=v};window.__R3g=R3;window.__draw=t=>draw(t);");
rep("</head>","<style>#fig{position:fixed!important;inset:0!important;z-index:9999!important;width:100vw!important;height:100vh!important;max-width:none!important;border-radius:0!important;margin:0!important}#fig>:not(#stage){display:none!important}#stage{position:absolute!important;inset:0!important}</style></head>");fs.writeFileSync(INST,h);return INST};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const J0=JSON.parse(fs.readFileSync(JOBS));
 const p=await b.newPage({viewport:{width:J0[0].w||800,height:J0[0].h||600},deviceScaleFactor:J0[0].dsf||2});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.addInitScript(()=>{const pn=performance.now.bind(performance);performance.now=()=>window.__tfix!=null?window.__tfix:pn();const raf=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=cb=>raf(t=>cb(window.__tfix!=null?window.__tfix:t))});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));for(const AP of APPS){const [SRC,OUTP]=AP.split('::');const INST=prep(SRC);await p.goto('file://'+INST);await p.waitForFunction(()=>window.__mk&&window.__R3g&&window.__R3g.build,null,{timeout:120000});
 await p.evaluate(()=>{document.getElementById('opw')?.remove();const F=document.getElementById('fig');F.classList.remove('pre');F.appendChild(document.getElementById('stage'));window.dispatchEvent(new Event('resize'))});
 let last='';
 for(const J of J0){
  const key=J.n+J.bd+(J.time||'')+(J.season||'');if(key!==last){await p.evaluate(()=>{window.__tfix=1000;window.__noLift=0});const info=await p.evaluate(J=>{const o={};if(J.time)o.time=J.time;if(J.season)o.season=J.season;if(J.time==='夜')o.fx=['nocloud'];return window.__mk(J.n,J.bd,o)},J);await p.waitForFunction(()=>window.__R3g&&!window.__R3g.busy,null,{timeout:600000});await p.evaluate(()=>window.__R3g.rvStop&&window.__R3g.rvStop());await p.waitForTimeout(800);last=key;
    console.log('town',J.n,JSON.stringify(info));
    await p.evaluate(()=>{const C=window.__ctl,c=window.__cam;window.__def=[c.position.clone(),C.target.clone(),c.fov]})}
  if(J.adv){/* run the app's clock forward with fixed steps */await p.evaluate(async J=>{for(let t=J.adv[0];t<=J.adv[1];t+=J.adv[2]){window.__tfix=t;window.__getAnim().forEach(f=>f(t));if((t/J.adv[2])%20===0)await new Promise(r=>setTimeout(r,0))}},J)}
  const ok=await p.evaluate(J=>{const THREE=window.__THREE,W=window.__world,C=window.__ctl,cam=window.__cam,[dp,dt,df]=window.__def;W.updateMatrixWorld(true);window.__tfix=J.tf||40000;
   if(J.def){window.__noLift=0;cam.position.copy(dp);C.target.copy(dt);cam.fov=df;cam.updateProjectionMatrix();C.update();return 1}
   const T=(window.__TUNP||[])[J.tun||0];if(!T)return 0;const ox=-T.a,oz=-T.b,out=J.out??.3,ux=-oz,uz=ox,lat=J.lat||0;
   const t=new THREE.Vector3(T.x+ox*out+ux*lat,T.ty+(J.ty??.15),T.z+oz*out+uz*lat);const tw=W.localToWorld(t.clone());
   /* camera direction: from the portal outward, rotated by az (deg), elevation el */
   const az=(J.az||0)*Math.PI/180,el=(J.el??25)*Math.PI/180,dx=ox*Math.cos(az)-ux*Math.sin(az),dz=oz*Math.cos(az)-uz*Math.sin(az);
   const dl=new THREE.Vector3(dx*Math.cos(el),Math.sin(el),dz*Math.cos(el)).multiplyScalar(J.dist||2);const cl=t.clone().add(dl);const cw=W.localToWorld(cl);
   window.__noLift=1;C.autoRotate=false;C.minDistance=0;C.minPolarAngle=0;C.maxPolarAngle=Math.PI-.01;C.target.copy(tw);cam.position.copy(cw);cam.fov=J.fov||35;cam.updateProjectionMatrix();C.update();return 1},J);
  if(!ok){console.log('noview',J.k);continue}
  await p.waitForTimeout(300);await p.evaluate(J=>{for(let k=0;k<3;k++){window.__cam.lookAt(window.__ctl.target);window.__cam.updateMatrixWorld();window.__draw((J.tf||40000)+k*0)}},J);await p.waitForTimeout(200);
  await p.screenshot({path:OUTP+J.k+'.png',timeout:300000})}
 console.log('errors',SRC,errs.length,errs.slice(0,3).join(' | '));errs.length=0}await b.close()})();
