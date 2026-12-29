// node lay4.js jobs.json v0 v1 ... : one browser, for each lN.html run the layouts of the jobs -> rN.json
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [JOBS,...V]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const v of V){const p=await b.newPage({viewport:{width:600,height:450}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
await p.goto('file://'+require('path').resolve('l'+v+'.html'));await p.waitForFunction(()=>window.__lay,null,{timeout:180000});
const res={};for(const j of jobs)res[j.tag]=await p.evaluate(([n,bd,o])=>window.__lay(n,bd,o),[j.n,j.b,j.o||{}]);
res.__errs=errs;fs.writeFileSync('r'+v+'.json',JSON.stringify(res));await p.close();console.log('done',v,errs.length)}
await b.close()})();
