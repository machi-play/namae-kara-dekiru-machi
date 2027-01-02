// node pshot.js page.html outdir jobs.json : jobs [{v,town,scene,cams:[...]}] -> outdir/v{v}_t{town}_{scene}_{cam}.png (viewport screenshots, DSF 2) + errs.json
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [HTML,OUT,JOBS]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:960,height:760},deviceScaleFactor:2,reducedMotion:'reduce'});p.setDefaultTimeout(900000);const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
 await p.goto('file://'+HTML+'#v'+jobs[0].v,{timeout:600000});await p.waitForFunction(()=>window.__lgReady,null,{timeout:900000});
 for(const j of jobs){const n0=await p.evaluate(()=>window.__lgBuilt||0);
  await p.evaluate(j=>window.__lgSet({v:j.v,town:j.town,scene:j.scene}),j);
  await p.waitForFunction(n0=>(window.__lgBuilt||0)>n0&&window.__R3&&!window.__R3.busy,n0,{timeout:900000});await p.waitForTimeout(1500);
  for(const c of j.cams){await p.evaluate(c=>window.__lgSet({cam:c}),c);await p.waitForTimeout(900);
   await p.evaluate(()=>document.getElementById('fjp').scrollIntoView());await p.screenshot({path:`${OUT}/v${j.v}_t${j.town}_${j.scene}_${c}.png`});console.log(j.v,j.town,j.scene,c,errs.length)}}
 fs.writeFileSync(OUT+'/errs.json',JSON.stringify(errs));console.log('errs',errs.length,errs.slice(0,3).join(' | '));
 await b.close()})();
