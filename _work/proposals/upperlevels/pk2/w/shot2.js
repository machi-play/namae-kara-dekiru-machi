// node shot2.js app.html jobs.json OUTPREFIX : instr2 + R3 hook; for each town build it (昼) and save two views (こちらから / 反対から), DSF 2
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [JOBS,...PAIRS]=process.argv.slice(2);
const prep=SRC=>{const INST=SRC.replace(/\.html$/,'_shot.html');require('/tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/instr2.js')(SRC,INST);
let h=fs.readFileSync(INST,'utf8');const a="  R3.spin=v=>{controls.autoRotate=v};";if(h.split(a).length!==2)throw new Error('anchor');
h=h.replace(a,()=>a+"window.__R3g=R3;");fs.writeFileSync(INST,h);return INST};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const pr of PAIRS){const [SRC,OUT]=pr.split(':');const INST=prep(SRC);
const p=await b.newPage({viewport:{width:800,height:600},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
await p.goto('file://'+require('path').resolve(INST));await p.waitForFunction(()=>window.__mk&&window.__R3g,null,{timeout:180000});
for(const j of JSON.parse(fs.readFileSync(JOBS,'utf8'))){
 await p.evaluate(([n,bd])=>window.__mk(n,bd,{time:'昼'}),[j.n,j.b]);await p.waitForFunction(()=>!window.__R3g.busy,null,{timeout:600000});await p.waitForTimeout(3000);
 for(const [k,az] of [['a',0],['b',180]]){
  const d=await p.evaluate(az=>{const T=window.__THREE,r=window.__renderer,c=window.__cam,ct=window.__ctl;ct.autoRotate=false;if(!window.__home)window.__home=c.position.clone().sub(ct.target);
   const o=c.position.clone().sub(ct.target);if(az){o.applyAxisAngle(new T.Vector3(0,1,0),Math.PI)}c.position.copy(ct.target).add(o);ct.update();
   r.setSize(800,600,false);c.aspect=800/600;c.updateProjectionMatrix();if(window.__composer){window.__composer.setSize(800,600);window.__composer.render()}else r.render(window.__scene,c);
   const u=r.domElement.toDataURL('image/png');if(az){o.applyAxisAngle(new T.Vector3(0,1,0),Math.PI);c.position.copy(ct.target).add(o);ct.update()}return u},az);
  fs.writeFileSync(`${OUT}_${j.tag}_${k}.png`,Buffer.from(d.split(',')[1],'base64'))}
 console.log(j.tag,'ok')}
console.log(SRC,'errs',errs.length,errs.slice(0,3));await p.close()}await b.close()})();
