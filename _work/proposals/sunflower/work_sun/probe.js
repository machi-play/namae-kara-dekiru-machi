// node probe.js inst.html names.json : per town, the garden lots, the strip's side (a,b) and the building it runs along
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [HTML,J]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(J,'utf8'));
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});let p=null,k=0;
const fresh=async()=>{if(p)await p.close().catch(()=>{});p=await b.newPage({viewport:{width:320,height:240}});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'}));
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.goto('file://'+HTML,{timeout:0,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__mk,null,{timeout:0})};
for(const [n,bd,o] of jobs){if(k++%6===0)await fresh();
 try{const r=await p.evaluate(([n,bd,o])=>{const i=window.__mk(n,bd,o||{});const T=window.__town,C=T.lay.C;return {n,bd,season:i.season,time:i.time,gk:T.gk,g:T.lay.all.filter(c=>c.gdn).map(c=>{const s=c.__s||[0,0],nb=C[c.i+s[0]]?.[c.j+s[1]];return [c.i,c.j,s,nb?.o?.k==='b'?(nb.o.apt?'apt'+nb.o.fl:'house'+nb.o.fl):'-']})}},[n,bd,o]);console.log(JSON.stringify(r))}
 catch(e){console.log('FAIL',n,e.message.slice(0,200));await fresh()}}
await b.close()})();
