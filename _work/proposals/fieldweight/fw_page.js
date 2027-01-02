const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1000,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('console:'+m.text())});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'}));
await p.goto('file:///home/user/proposals/fieldweight/index.html'+(process.env.H||'#v3-aki'));
await p.waitForFunction(()=>window.__R3&&window.__R3.ready&&document.getElementById('mk').hidden&&window.__fwBuildMs,null,{timeout:180000});await p.waitForTimeout(6000);
await p.screenshot({path:'/tmp/claude-0/s/053378638906/scratchpad/fw_page.png',fullPage:true,timeout:120000});
// click card 1 and the town buttons to exercise the UI
await p.click('[data-v="1"]');await p.waitForTimeout(4000);await p.click('[data-k="max"]');await p.waitForTimeout(4000);await p.click('[data-c="near"]');await p.waitForTimeout(3000);
console.log(await p.evaluate(()=>[location.hash,document.getElementById('fwlive').innerText,JSON.stringify(window.__fwInfo())]));
console.log('errs',errs.length,JSON.stringify(errs.slice(0,5)));await b.close()})();
