const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const rm of ['no-preference','reduce']){
const c=await b.newContext({viewport:{width:1100,height:760},reducedMotion:rm});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
await p.goto('file:///home/user/proposals/dropanim/index.html#v2-s90-t3-pC-f0');
const wd=async()=>{for(let i=0;i<80;i++){await p.waitForTimeout(500);if(await p.evaluate(()=>window.__RVC&&window.__RVC.doneAt&&!window.__RVC.running))return}};
await p.evaluate(()=>{window.__bd=[];const d=document.getElementById('done');new MutationObserver(()=>{if(!d.hidden)__bd.push([performance.now(),window.__RVC.doneAt])}).observe(d,{attributes:true})});
await wd();
const r1=await p.evaluate(()=>({fix:__RVC.fix,pre:__RVC.usedPrep,pm:__RVC.pm,plants:__RVC.plants,v:__RVC.v,s:__RVC.speed,hash:location.hash,combo:document.getElementById('rvxCombo').textContent,same:__RVC.same,bd:__bd}));
await p.$eval('#rvxS',e=>{e.value='0.75';e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))});
await p.waitForTimeout(1000);const mid=await p.evaluate(()=>({s:__RVC.speed,hash:location.hash,mk:!document.getElementById('mk').hidden}));
await p.evaluate(()=>{__RVC.doneAt=null});await wd();
const st=await p.evaluate(()=>({st:document.getElementById('rvxStat').textContent,same:__RVC.same}));
if(rm==='no-preference')await p.screenshot({path:'/tmp/claude-0/s/053378638906/scratchpad/dz_final.png'});
console.log(rm,JSON.stringify({r1,mid,st}),'ERR',errs.length,errs.slice(0,3));await c.close()}
await b.close()})();
