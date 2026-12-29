const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:600,height:400}});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
for(const nm of process.argv.slice(2)){await p.goto(`file:///home/user/proposals/paddy/index.html?v=0&n=${encodeURIComponent(nm)}`);
await p.waitForFunction(()=>window.__R3&&document.getElementById('mk').hidden&&window.__pdCells,null,{timeout:90000});
console.log(nm,JSON.stringify(await p.evaluate(()=>window.__townInfo())))}await b.close()})();
