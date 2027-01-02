// node shots.js app.html jobs.json outdir
// jobs: [{tag,n,b,time,season,want:'cur'|key,frames:[{name,ms}] (ms after the stop's start),views:[{name,tgt,yaw,el,d,fov,W,H}]}]
// per job: build the town, then step the train's runs (consecutive periods, so the rotation advances) until the wanted type is the one shown, and render each frame of that run
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const [SRC,JOBS,OUT]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));fs.mkdirSync(OUT,{recursive:true});
const INST=path.resolve(OUT,'_inst.html');require(SP+'lg33/q/tools/instr2.js')(path.resolve(SRC),INST);
let h=fs.readFileSync(INST,'utf8');const a="  R3.spin=v=>{controls.autoRotate=v};";if(h.split(a).length!==2)throw new Error('anchor');h=h.replace(a,a+"window.__R3=R3;");fs.writeFileSync(INST,h);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1280,height:900}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
 await p.goto('file://'+INST);await p.waitForFunction(()=>window.__THREE&&window.__mk&&window.__R3,null,{timeout:180000});
 let last=null;
 for(const j of jobs){if(j.probe){for(const [n,d] of j.probe){const r=await p.evaluate(([n,d])=>{const o=window.__mk(n,d);return [o.lm,o.time,o.season,o.name]},[n,d]);console.log('probe',n,d,JSON.stringify(r))}last=null;continue}const key=j.n+j.b+j.time+j.season;if(key!==last){const info=await p.evaluate(([n,bd,t,s])=>{window.__lms=[];return window.__mk(n,bd,{lm:'station',time:t,season:s})},[j.n,j.b,j.time,j.season]);last=key;console.log(j.tag,JSON.stringify(info));await p.waitForTimeout(25000)}
  const base=await p.evaluate(([want])=>{const X=window.__R3.trainX,S=[];for(let ms=0;ms<70000&&S.length<2;ms+=25){if(X(ms)===0&&X(ms-25)!==0)S.push(ms)}const st=S[0],PER=S[1]-S[0];
    const A=window.__getAnim(),W=window.__world;const shown=()=>{let k='cur';W.traverse(o=>{if(o.userData.ck&&o.visible)k=o.userData.ck.slice(6)});return k};
    const K=Math.floor(performance.now()/PER)+1000+Math.floor(Math.random()*1000)*10;for(let i=0;i<9;i++){const t=(K+i)*PER+st;A.forEach(f=>{try{f(t)}catch(e){}});if(shown()===want)return (K+i)*PER+st}return null},[j.want]);
  if(base===null){console.log(j.tag,'type not found',j.want);continue}
  for(const f of j.frames)for(const v of j.views){const url=await p.evaluate(([v,ms])=>{const THREE=window.__THREE,r=window.__renderer,cam=window.__cam,W=window.__world;
    window.__getAnim().forEach(f=>{try{f(ms)}catch(e){}});W.updateMatrixWorld(true);
    const st=window.__lms.find(l=>l[0]==='station');const cf=Math.cos(st[4]),sf=Math.sin(st[4]);const toW=(lx,ly,lz)=>W.localToWorld(new THREE.Vector3(st[1]+lx*cf+lz*sf,st[2]+ly,st[3]-lx*sf+lz*cf));
    const Wd=v.W||800,Hd=v.H||500;const a=v.yaw*Math.PI/180,e=v.el*Math.PI/180,T=v.tgt;const lc=[T[0]+Math.sin(a)*Math.cos(e)*v.d,T[1]+Math.sin(e)*v.d,T[2]-Math.cos(a)*Math.cos(e)*v.d];
    const keep=[cam.position.clone(),cam.quaternion.clone(),cam.fov,cam.aspect,cam.near];cam.position.copy(toW(...lc));cam.lookAt(toW(...T));cam.near=.01;cam.fov=v.fov||30;cam.aspect=Wd/Hd;cam.clearViewOffset();cam.updateProjectionMatrix();cam.updateMatrixWorld(true);
    window.__ctl.enabled=false;r.setPixelRatio(2);r.setSize(Wd,Hd,false);const C=window.__composer;if(C){C.setPixelRatio(2);C.setSize(Wd,Hd);C.render()}else r.render(window.__scene,cam);const u=r.domElement.toDataURL('image/png');
    cam.position.copy(keep[0]);cam.quaternion.copy(keep[1]);cam.fov=keep[2];cam.aspect=keep[3];cam.near=keep[4];cam.updateProjectionMatrix();return u},[v,base+f.ms]);
   fs.writeFileSync(`${OUT}/${j.tag}_${f.name}_${v.name}.png`,Buffer.from(url.split(',')[1],'base64'))}
  console.log(j.tag,errs.length?errs.slice(0,3).join(' | '):'ok')}
 await b.close();fs.unlinkSync(INST)})();
