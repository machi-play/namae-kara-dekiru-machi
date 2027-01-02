const {chromium}=require('playwright');
const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const q=process.argv[2]||'v=1&t=1';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1100,height:720}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('console:'+m.text())});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
await p.goto('file:///home/user/proposals/dropanim/index.html?'+q);
for(let i=0;i<60;i++){await p.waitForTimeout(500);const d=await p.evaluate(()=>window.__RVC&&window.__RVC.doneAt);if(d)break}
const r=await p.evaluate(()=>({c:{v:__RVC.v,liftMs:__RVC.liftMs,units:__RVC.units,inst:__RVC.inst,patches:__RVC.patches,doneAt:__RVC.doneAt},done:!document.getElementById('done').hidden,txt:document.getElementById('rvxStat').textContent,url:location.search}));
console.log(JSON.stringify(r));await p.screenshot({path:SP+'dz_smoke.png'});
console.log('ERR',errs.join('\n'));await b.close()})();
