// node vid.js app.html outdir t0 t1 [t0b t1b ...] : frames drawn by the app's own draw at its clock (30 fps), 奈岩 tunnel 2
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [SRC,OUT,...WIN]=process.argv.slice(2);const INST=SRC.replace(/\.html$/,'_vid.html');fs.mkdirSync(OUT,{recursive:true});
require('/tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/instr2.js')(SRC,INST);
let h=fs.readFileSync(INST,'utf8');const rep=(a,b,opt)=>{if(h.split(a).length!==2){if(opt)return;throw new Error('anchor '+a)}h=h.replace(a,()=>b)};
rep("const TUNP=[];","const TUNP=[];window.__TUNP=TUNP;");
rep("if(!RV){const lift=floorAt(","if(!RV&&!window.__noLift){const lift=floorAt(",1);
rep("  R3.spin=v=>{controls.autoRotate=v};","  R3.spin=v=>{controls.autoRotate=v};window.__R3g=R3;window.__draw=t=>draw(t);");
rep("</head>","<style>#fig{position:fixed!important;inset:0!important;z-index:9999!important;width:100vw!important;height:100vh!important;max-width:none!important;border-radius:0!important;margin:0!important}#fig>:not(#stage){display:none!important}#stage{position:absolute!important;inset:0!important}</style></head>");fs.writeFileSync(INST,h);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:480,height:360},deviceScaleFactor:1});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.addInitScript(()=>{const pn=performance.now.bind(performance);performance.now=()=>window.__tfix!=null?window.__tfix:pn();const raf=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=cb=>raf(t=>cb(window.__tfix!=null?window.__tfix:t))});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.goto('file://'+INST);await p.waitForFunction(()=>window.__mk&&window.__R3g&&window.__R3g.build,null,{timeout:120000});
 await p.evaluate(()=>{document.getElementById('opw')?.remove();const F=document.getElementById('fig');F.classList.remove('pre');F.appendChild(document.getElementById('stage'));window.dispatchEvent(new Event('resize'))});
 await p.evaluate(()=>{window.__tfix=1000;window.__noLift=0;return window.__mk('奈岩','2000-05-14',{})});await p.waitForFunction(()=>window.__R3g&&!window.__R3g.busy,null,{timeout:600000});await p.evaluate(()=>window.__R3g.rvStop&&window.__R3g.rvStop());
 const cam=()=>p.evaluate(()=>{const THREE=window.__THREE,W=window.__world,C=window.__ctl,cm=window.__cam;W.updateMatrixWorld(true);const T=window.__TUNP[2],ox=-T.a,oz=-T.b,ux=-oz,uz=ox;
   const t=new THREE.Vector3(T.x+ox*.3,T.ty+.15,T.z+oz*.3),az=25*Math.PI/180,el=16*Math.PI/180,dx=ox*Math.cos(az)-ux*Math.sin(az),dz=oz*Math.cos(az)-uz*Math.sin(az);
   const cl=t.clone().add(new THREE.Vector3(dx*Math.cos(el),Math.sin(el),dz*Math.cos(el)).multiplyScalar(1.15));window.__noLift=1;C.autoRotate=false;C.minDistance=0;C.minPolarAngle=0;C.maxPolarAngle=Math.PI-.01;C.target.copy(W.localToWorld(t));cm.position.copy(W.localToWorld(cl));cm.fov=35;cm.updateProjectionMatrix();C.update()});
 let tc=1000,n=0;const step=1000/30;
 for(let i=0;i<WIN.length;i+=2){const t0=+WIN[i],t1=+WIN[i+1];
  await p.evaluate(([a,b,s])=>{for(let t=a;t<b;t+=s){window.__tfix=t;window.__getAnim().forEach(f=>f(t))}},[tc,t0,step]);
  for(let t=t0;t<=t1;t+=step){await cam();await p.evaluate(t=>{window.__tfix=t;window.__getAnim().forEach(f=>f(t));window.__cam.lookAt(window.__ctl.target);window.__draw(t)},t);await p.screenshot({path:`${OUT}/f${String(n++).padStart(4,'0')}.png`})}
  tc=t1+step}
 console.log('frames',n,'errors',errs.length,errs.slice(0,2).join('|'));await b.close()})();
