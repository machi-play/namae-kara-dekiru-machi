const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>errs.push(m.type()+':'+m.text()));
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file:///home/user/proposals/later_rail/later_rail.html#v1');await p.waitForTimeout(25000);
 console.log(errs.slice(0,8).join('\n'));console.log(await p.evaluate(()=>({town:typeof town,r3:!!window.__R3,rd:window.__R3&&window.__R3.ready,busy:window.__R3&&window.__R3.busy,w:!!(window.__R3&&window.__R3.dbg&&window.__R3.dbg().world),mk:document.getElementById('mk')&&document.getElementById('mk').hidden,ready:window.__lgReady})));await b.close()})();
