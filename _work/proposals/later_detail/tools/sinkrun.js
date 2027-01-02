// node sinkrun.js inst.html jobs.json out.json : per town, mountain trees whose faces go under the ground (depth > 5 mm), from the __SK debug hook
const {chromium}=require('playwright');const fs=require('fs');const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const [HTML,JOBS,OUT]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));const res={};
(async()=>{const br=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});let p=null,k=0;
 const fresh=async()=>{if(p)await p.close().catch(()=>{});p=await br.newPage({viewport:{width:400,height:300}});
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
  await p.goto('file://'+HTML);await p.waitForFunction(()=>window.__mk&&window.__THREE,null,{timeout:90000})};
 for(const j of jobs){if(k++%8===0)await fresh();
  try{const r=await p.evaluate(([n,b,o])=>{window.__SKR=new Map();window.__mk(n,b,o);const v=[...window.__SKR.values()];return {n:v.length,sink:v.filter(d=>d>.005).length,max:+Math.max(0,...v).toFixed(4)}},[j.n,j.b,j.o||{}]);res[j.tag]=r;console.log(j.tag,JSON.stringify(r))}
  catch(e){console.log(j.tag,'FAIL',e.message.slice(0,200));res[j.tag]={fail:1};await fresh()}}
 fs.writeFileSync(OUT,JSON.stringify(res));await br.close()})();
