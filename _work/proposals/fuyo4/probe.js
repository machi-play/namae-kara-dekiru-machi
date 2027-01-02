const {chromium}=require('playwright');const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const x=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:x,contentType:'application/javascript'})});
await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
await p.goto('file://'+process.argv[2]);await p.waitForFunction(()=>window.__mk,null,{timeout:120000});
for(const [n,d] of [['芙蓉','2000-08-20'],['芙美','2000-09-05'],['美芙','2000-08-01'],['芙蓉子','2000-09-20'],['芙由','2000-08-25']]){
 await p.evaluate(([n,d])=>window.__mk(n,d,{}),[n,d]);await p.waitForFunction(()=>!window.__R3.busy,null,{timeout:300000});
 console.log(n,await p.evaluate(()=>{const T=window.__town;return JSON.stringify({gk:T.gk,gdn:T.lay.all.filter(c=>c.gdn).length,ter:T.ter})}))}
console.log('err',errs);await b.close()})();
