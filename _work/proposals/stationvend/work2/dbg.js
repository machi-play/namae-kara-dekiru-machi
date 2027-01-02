const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1100,height:900}});
 p.on('pageerror',e=>console.log('PE',e.message));p.on('console',m=>{if(m.type()==='error')console.log('CE',m.text().slice(0,200))});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+process.argv[2],{timeout:0,waitUntil:'domcontentloaded'});
 for(let i=0;i<40;i++){await p.waitForTimeout(5000);const s=await p.evaluate(()=>({r:window.__lgReady,b:window.__lgBuilt,R3:!!window.__R3,busy:!!(window.R3&&R3.busy),mk:document.getElementById('mk')&&document.getElementById('mk').hidden}));console.log(i,JSON.stringify(s));if(s.r)break}
 await b.close()})();
