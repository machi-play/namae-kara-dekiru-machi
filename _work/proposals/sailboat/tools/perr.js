// node perr.js html : load the page and print page errors (syntax check)
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage();
 p.on('pageerror',e=>console.log('ERR',e.message,(e.stack||'').slice(0,300)));p.on('console',m=>{if(m.type()==='error')console.log('CERR',m.text().slice(0,400))});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+process.argv[2]);await p.waitForFunction(()=>window.__mk&&window.__R3g,null,{timeout:120000});if(process.argv[3]){await p.evaluate(([n,b,o])=>window.__mk(n,b,o),[process.argv[3],process.argv[4],JSON.parse(process.argv[5]||'{}')]);await p.waitForFunction(()=>!window.__R3g.busy,null,{timeout:600000,polling:200})}console.log('done');await b.close()})();
