// node pd_shot.js OUTDIR "v,s,t,cam[,file];..." [name]
const {chromium}=require('playwright');
const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const OUT=process.argv[2],JOBS=process.argv[3].split(';').filter(Boolean).map(s=>s.split(',')),NAME=process.argv[4]||'';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1100,height:760}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('console '+m.text())});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
for(const [v,s,t,cam,fn] of JOBS){
 await p.goto(`file:///home/user/proposals/paddy/index.html?v=${v}&s=${encodeURIComponent(s)}&t=${encodeURIComponent(t)}&cam=${cam}`+(NAME?`&n=${encodeURIComponent(NAME)}`:''));
 await p.waitForFunction(()=>window.__R3&&document.getElementById('mk')&&document.getElementById('mk').hidden&&window.__pdCells,null,{timeout:90000}).catch(e=>errs.push('wait '+e.message));
 await p.waitForTimeout(2500);
 await p.evaluate((OPEN)=>{document.activeElement&&document.activeElement.blur();scrollTo(0,0);document.getElementById('pdp').open=OPEN;window.__cam&&window.__cam()},!!(fn&&fn.startsWith('P')));
 await p.waitForTimeout(1800);
 await p.locator('#fig').screenshot({path:`${OUT}/${fn||('v'+v+'_'+s+'_'+t+'_'+cam)}.png`});
 const n=await p.evaluate(()=>[window.__pdCells.length,window.__pdTer?window.__pdTer.size:0,[...(window.__pdI||new Map()).entries()].map(([k,e])=>k+':'+e.list.length).join(' ')]);console.log(v,s,t,cam,'cells',JSON.stringify(n));}
console.log(errs.slice(0,8).join('\n'));await b.close()})();
