const {chromium}=require('playwright');const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const f of process.argv.slice(2)){const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const x=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:x,contentType:'application/javascript'})});
await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
await p.goto('file://'+f);await p.waitForFunction(()=>window.__mk,null,{timeout:120000});
for(const [n,d] of [['竹','2000-04-01'],['竹子','2000-07-01'],['笹','2000-10-01'],['竹林','2000-01-15'],['篠','2000-05-01'],['竹之内','2000-08-01']]){
 await p.evaluate(([n,d])=>window.__mk(n,d,{}),[n,d]);await p.waitForFunction(()=>!window.__R3.busy,null,{timeout:300000});
 console.log(f.slice(-8),n,await p.evaluate(()=>{const L=window.__town.lay,C=L.C;const bam=L.all.filter(c=>c.o?.k==='bam');const near=L.all.filter(c=>c.o?.k==='t'&&[-1,0,1].some(a=>[-1,0,1].some(b=>C[c.i+a]?.[c.j+b]?.o?.k==='bam')));return JSON.stringify({bam:bam.length,treesNear:near.length,trees:L.all.filter(c=>c.o?.k==='t').length})}))}
console.log('err',errs);await p.close()}await b.close()})();
