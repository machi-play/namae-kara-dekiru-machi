// node shot.js plan.json : one browser; for each page, town, time: views round a street lamp's lens
// plan: {pages:[[file,tag]], towns:[[name,birth]], times:[..], views:[{tag,lamp,az,dist,cy,fov}], dsf, W, H, out}
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const P=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const errs=[];
for(const [file,ptag] of P.pages)for(const [N,B] of P.towns)for(const TM of P.times){
const p=await b.newPage({viewport:{width:P.W,height:P.H},deviceScaleFactor:P.dsf});p.on('pageerror',e=>errs.push(e.message));
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'}));
await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.addInitScript(()=>{const pn=performance.now.bind(performance);performance.now=()=>window.__tfix!=null?window.__tfix:pn();const raf=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=cb=>raf(t=>cb(window.__tfix!=null?window.__tfix:t))});
await p.goto('file://'+path.resolve(file));await p.waitForFunction(()=>window.__mk&&window.__draw,null,{timeout:120000});
await p.evaluate(()=>{document.getElementById('opw')?.remove();const F=document.getElementById('fig');F.classList.remove('pre');F.appendChild(document.getElementById('stage'));window.dispatchEvent(new Event('resize'))});
await p.evaluate(([n,b,t])=>{window.__LAMPS=[];window.__GL=[];return window.__mk(n,b,{time:t})},[N,B,TM]);await p.waitForFunction(()=>!window.__R3g.busy,null,{timeout:600000});
await p.evaluate(()=>window.__R3g.rvStop&&window.__R3g.rvStop());await p.waitForTimeout(1500);
for(const v of P.views){
 const info=await p.evaluate(v=>{const T=window.__THREE,L=window.__LAMPS[v.lamp];if(!L)return null;const [x,y,z,ry,s]=L,m=new T.Matrix4().compose(new T.Vector3(x,y,z),new T.Quaternion().setFromAxisAngle(new T.Vector3(0,1,0),ry),new T.Vector3(s,s,s));
  const W=window.__world;W.updateMatrixWorld(true);const sc=W.scale.x,lens=W.localToWorld(new T.Vector3(-.1,.898,0).applyMatrix4(m)),post=W.localToWorld(new T.Vector3(.1,.6,0).applyMatrix4(m)),tg=lens.clone().lerp(post,v.lerp??.3);tg.y+=(v.ty??-.05)*sc;window.__tfix=40000;window.__noLift=1;
  const a=v.az*Math.PI/180,c=window.__cam,ctl=window.__ctl;ctl.autoRotate=false;ctl.minDistance=0;ctl.maxDistance=1e4;ctl.minPolarAngle=0;ctl.maxPolarAngle=Math.PI;
  c.position.set(tg.x+Math.cos(a)*v.dist*sc,lens.y+v.cy*sc,tg.z+Math.sin(a)*v.dist*sc);c.fov=v.fov||40;c.updateProjectionMatrix();ctl.target.copy(tg);ctl.update();c.lookAt(tg);return {lens:lens.toArray().map(q=>+q.toFixed(3)),cam:c.position.toArray().map(q=>+q.toFixed(3))}},v);
 if(!info){console.log('no lamp',v.lamp);continue}
 await p.waitForTimeout(900);await p.evaluate(()=>{for(let k=0;k<3;k++){window.__cam.lookAt(window.__ctl.target);window.__cam.updateMatrixWorld();window.__draw(performance.now()+k*16)}});await p.waitForTimeout(300);
 const o=`${P.out}/${ptag}_${N}_${TM}_${v.tag}.png`;await p.screenshot({path:o,timeout:300000});console.log(o,JSON.stringify(info))}
await p.close()}
console.log('errs',errs.length,errs.slice(0,3));await b.close()})();
