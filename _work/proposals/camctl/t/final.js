const L=require('./lib.js');(async()=>{const b=await L.launch();
for(const phone of [false,true]){const c=await b.newContext(phone?{...L.devices['iPhone 13']}:{viewport:{width:1280,height:860}});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/'+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.goto('file:///home/user/proposals/camctl/index.html#v3');await p.waitForFunction(()=>window.CC&&CC.state&&document.getElementById('intro').hidden,null,{timeout:90000});await p.waitForTimeout(8000);
 await p.screenshot({path:'/home/user/proposals/camctl/t/final_'+(phone?'m':'d')+'.png'});console.log(phone,'errs',errs,await p.evaluate(()=>JSON.stringify(CC.state())));await c.close()}
await b.close()})();
