// node pagetest.js page.html outdir [hash] [topics...] : load the page, wait for ready, screenshot each topic's cameras; print errors
const {chromium}=require('playwright');const fs=require('fs');const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const [HTML,OUT,H='#v1',...TP]=process.argv.slice(2);fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1100,height:1000},deviceScaleFactor:+(process.env.DPR||1)});const errs=[];
 p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
 await p.goto('file://'+HTML+H);await p.waitForFunction(()=>window.__lgReady,null,{timeout:180000});await p.waitForTimeout(1500);
 await p.screenshot({path:OUT+'/page'+H.slice(1)+'.png'});console.log('state',JSON.stringify(await p.evaluate(()=>window.__ldState())));
 for(const t of TP){const [tp,cam]=t.split(':');const n0=await p.evaluate(()=>window.__lgBuilt||0);await p.evaluate(([tp])=>window.__ldSet({tp}),[tp]);await p.waitForFunction(n=>(window.__lgBuilt||0)>n,n0,{timeout:180000});
  if(cam)await p.evaluate(c=>window.__ldSet({cam:c}),cam);await p.waitForTimeout(2500);await p.screenshot({path:OUT+'/'+H.slice(1)+'_'+tp+(cam?'_'+cam:'')+'.png'})}
 console.log('errs',JSON.stringify(errs));await b.close()})();
