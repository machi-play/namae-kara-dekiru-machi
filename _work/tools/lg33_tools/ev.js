// node ev.js html jobs.json script.js out.json : build each town, run window.__EV(job) (defined in script.js, after conn.js), save results
const {chromium}=require('playwright');const fs=require('fs');const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const [HTML,JOBS,SCR,OUT]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));const res=fs.existsSync(OUT)?JSON.parse(fs.readFileSync(OUT,'utf8')):{};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});let p,errs=[];
 const fresh=async()=>{if(p)await p.close().catch(()=>{});p=await b.newPage({viewport:{width:400,height:300}});p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
  await p.goto('file://'+HTML);await p.waitForFunction(()=>window.__mk&&window.__THREE,null,{timeout:90000});await p.addScriptTag({path:__dirname+'/conn.js'});await p.addScriptTag({path:SCR})};
 let k=0;for(const j of jobs){if(res[j.tag]&&!res[j.tag].fail)continue;if(k++%(+process.env.PER||6)===0)await fresh();errs=[];
  try{const r=await p.evaluate(j=>{window.__TRI=null;window.__DW=[];window.__SF=[];window.__WJ=[];window.__lms=[];const info=window.__mk(j.n,j.b,j.o||{});return {info,r:window.__EV(j)}},j);r.errs=errs.slice(0,3);res[j.tag]=r;console.log(j.tag,JSON.stringify(r).slice(0,+process.env.SHOW||300))}
  catch(e){console.log(j.tag,'FAIL',e.message.slice(0,300));res[j.tag]={fail:e.message.slice(0,300)};await fresh()}
  fs.writeFileSync(OUT,JSON.stringify(res))}
 await Promise.race([b.close(),new Promise(r=>setTimeout(r,5000))]);process.exit(0)})();
