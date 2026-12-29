const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1400,height:860}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'}));
await p.route('https://fonts.**/**',r=>r.fulfill({body:'',contentType:'text/css'}));
await p.goto('file:///home/user/proposals/sunflower/page_sun/index.html#v2',{timeout:0,waitUntil:'domcontentloaded'});await p.waitForTimeout(240000);
await p.screenshot({path:'/home/user/proposals/sunflower/work_sun/page_v2.png'});console.log('errs',errs.length,errs.slice(0,2));await b.close()})();
