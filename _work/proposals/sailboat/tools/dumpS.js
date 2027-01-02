// node dumpT.js html jobs.json outdir times(comma ms) : build each town, set every animation to each time, dump the geometry (for coplanar.js)
const {chromium}=require('playwright');const fs=require('fs');const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';const D=SP+'pen_all/';
const [HTML,JOBS,OUT,TS]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));fs.mkdirSync(OUT,{recursive:true});const times=TS.split(',').map(Number);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});let p,errs=[];
 const fresh=async()=>{if(p)await p.close().catch(()=>{});p=await b.newPage({viewport:{width:600,height:400}});p.on('pageerror',e=>errs.push(e.message));
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
  await p.goto('file://'+HTML);await p.waitForFunction(()=>window.__THREE&&window.__mk&&window.__R3g,null,{timeout:90000});await p.addScriptTag({path:D+'tools/extract.js'})};
 let k=0;for(const j of jobs){if(k++%3===0)await fresh();errs=[];
  try{const info=await p.evaluate(([n,bd,o])=>{window.__MESHES=null;window.__lms=[];return window.__mk(n,bd,o)},[j.n,j.b,j.o||{}]);await p.waitForTimeout(400);await p.waitForFunction(()=>!window.__R3g.busy,null,{timeout:240000,polling:300});await p.waitForTimeout(400);
   for(const t of times){const r=await p.evaluate(t=>{(window.__getAnim()||[]).forEach(f=>{try{f(t)}catch(e){}});window.__MESHES=null;return window.__EXTRACT({})},t);const tag=j.tag+'_'+t;
    fs.writeFileSync(OUT+'/'+tag+'.bin',Buffer.from(r.b64,'base64'));fs.writeFileSync(OUT+'/'+tag+'.json',JSON.stringify({job:j,info,t,nt:r.nt,meta:r.meta,errs}))}
   console.log(j.tag,info.lm,errs.length)}catch(e){console.log(j.tag,'FAIL',e.message.slice(0,200));await fresh()}}
 await Promise.race([b.close(),new Promise(r=>setTimeout(r,5000))]);process.exit(0)})();
