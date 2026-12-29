// node shot.js app.html jobs.json outdir : jobs [{n,b,o,tag,views:[{az,el,d,t:[x,y,z]}]}] -> outdir/<tag>_<i>.png ; camera in the stadium's own frame (+z = its front)
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [SRC,JOBS,OUTD]=process.argv.slice(2);const INST=path.resolve(OUTD)+'/_inst_'+path.basename(SRC);
require('/tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/instr2.js')(SRC,INST);
let h=fs.readFileSync(INST,'utf8');const rep=(a,b)=>{if(h.split(a).length!==2)throw new Error('anchor '+a);h=h.replace(a,()=>b)};
rep("  R3.spin=v=>{controls.autoRotate=v};","  R3.spin=v=>{controls.autoRotate=v};window.__R3g=R3;");fs.writeFileSync(INST,h);
const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});let p;
 for(const J of jobs){if(p)await p.close();p=await b.newPage({viewport:{width:800,height:560},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.goto('file://'+INST);await p.waitForFunction(()=>window.__mk&&window.__R3g,null,{timeout:120000});
  const info=await p.evaluate(([n,b,o])=>window.__mk(n,b,o||{}),[J.n,J.b,J.o]);await p.waitForFunction(()=>!window.__R3g.busy,null,{timeout:300000});await p.waitForTimeout(2000);
  for(let vi=0;vi<J.views.length;vi++){const V=Object.assign({lm:J.lm},J.views[vi]);
   const url=await p.evaluate(V=>{const THREE=window.__THREE,W=window.__world,L=(window.__lms||[]).find(l=>l[0]===V.lm);if(!L)return null;const [k,x,y,z,face]=L;
    W.updateMatrixWorld(true);const M=new THREE.Matrix4().makeRotationY(face).setPosition(x,y,z).premultiply(W.matrixWorld);const t=V.t||[0,.1,0];
    const T=new THREE.Vector3(...t).applyMatrix4(M),P=new THREE.Vector3(t[0]+Math.sin(V.az)*Math.cos(V.el)*V.d,t[1]+Math.sin(V.el)*V.d,t[2]+Math.cos(V.az)*Math.cos(V.el)*V.d).applyMatrix4(M);
    const cam=window.__cam;window.__R3g.busy=1;cam.position.copy(P);cam.lookAt(T);cam.near=.01;cam.far=200;const R=window.__renderer;R.setPixelRatio(2);R.setSize(800,560,false);cam.aspect=800/560;cam.updateProjectionMatrix();
    const C=window.__composer;if(C){C.setPixelRatio(2);C.setSize(800,560);C.render()}else R.render(window.__scene,cam);return R.domElement.toDataURL('image/png')},V);
   if(!url){console.log('miss',J.tag);continue}fs.writeFileSync(`${path.resolve(OUTD)}/${J.tag}_${vi}.png`,Buffer.from(url.split(',')[1],'base64'))}
  console.log(J.tag,JSON.stringify((await p.evaluate(()=>(window.__lms||[]).map(l=>l[0])))),JSON.stringify(info),'errs',errs.length,errs.slice(0,2).join(' | '))}
 await b.close();fs.unlinkSync(INST)})();
