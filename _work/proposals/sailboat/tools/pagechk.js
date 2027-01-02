// node pagechk.js url... : load each test-page variant URL, wait for the town, report page errors
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const u of process.argv.slice(2)){const p=await b.newPage();const E=[];p.on('pageerror',e=>E.push(e.message));
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
  await p.goto(u);await p.waitForTimeout(45000);const t=await p.evaluate(()=>document.body.innerText.slice(0,80).replace(/\n/g,' '));console.log(u.split('/').slice(-2).join('/'),'errors',E.length,E[0]||'',t);await p.close()}
 await b.close()})();
