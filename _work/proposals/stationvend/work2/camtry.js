// node camtry.js page.html#vN out_prefix '[{t,az,el,d},...]' : one load, several bin-camera trials
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [HTML,OUT,J]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1100,height:900},deviceScaleFactor:1});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+HTML,{timeout:0,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__lgReady,null,{timeout:0});
 const L=JSON.parse(J);for(let i=0;i<L.length;i++){await p.evaluate(c=>{window.__SVCFG.camDef.bin=c;window.__lgSet({cam:'bin'})},L[i]);await p.waitForTimeout(2500);await (await p.$('#fig')).screenshot({path:OUT+i+'.png',timeout:0})}
 await b.close()})();
