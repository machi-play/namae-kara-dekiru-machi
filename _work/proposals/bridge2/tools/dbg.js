const {chromium}=require('playwright');const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const [HTML,H]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1100,height:900}});const errs=[];
 p.on('pageerror',e=>errs.push(e.stack||e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
 await p.goto('file://'+HTML+(H||''));await p.waitForTimeout(40000);
 console.log(await p.evaluate(()=>JSON.stringify({ready:window.__lgReady,r3:!!window.__R3,mk:document.getElementById('mk')&&document.getElementById('mk').hidden,town:typeof town})));
 console.log(errs.join('\n').slice(0,3000));await p.screenshot({path:'/home/user/proposals/bridge2/work/dbg.png'});await b.close()})();
