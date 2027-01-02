const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const T=+(process.env.T||0),FIX=process.env.FIX||'';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:900,height:640}});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
await p.goto(`file:///home/user/proposals/dropanim/index.html?nobuild#v1-s100-t${T}-pA${FIX}`);
for(let i=0;i<100;i++){await p.waitForTimeout(200);if(await p.evaluate(()=>!!(window.__RVC&&window.__R3&&window.__R3.reveal&&window.__ren)))break}
await p.waitForTimeout(1500);
await b.startTracing(p,{path:process.env.OUTT,categories:['devtools.timeline','v8.execute','disabled-by-default-devtools.timeline','blink.user_timing','gpu']});
await p.evaluate(()=>window.__rvAgain());
for(let i=0;i<200;i++){await p.waitForTimeout(200);if(await p.evaluate(()=>__RVC.doneAt))break}
await b.stopTracing();await b.close()})();
