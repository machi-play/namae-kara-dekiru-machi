const L=require('./lib.js');const {chromium}=require('playwright');(async()=>{const b=await L.launch();const p=await b.newPage();
const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
p.on('pageerror',e=>console.log('PERR',e.message));p.on('console',m=>console.log('C',m.type(),m.text().slice(0,200)));
await p.goto('file:///home/user/proposals/mountain/live.html#v0');await p.waitForTimeout(15000);
console.log(await p.evaluate(()=>({r3:!!window.__R3,b:window.__mtB,par:document.getElementById('stage').parentNode.id})));await b.close()})();
