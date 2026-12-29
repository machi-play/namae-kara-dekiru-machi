// node shoot.js  -> cv{v}_close.png (day), cv{v}_night.png, cv{v}_winter.png, page_panel.png, and a sails-down detail per variant
const {chromium}=require('playwright');
const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/',D='/home/user/proposals/windmill/';
const JOBS=JSON.parse(process.argv[2]||'null')||[0,1,2,3,4].flatMap(v=>[[v,'hiru','close'],[v,'yoru','night'],[v,'fuyu','winter'],[v,'hiru','side'],[v,'hiru','hub']]).concat([[1,'hiru','page']]);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  const p=await b.newPage({viewport:{width:1200,height:1160}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'})});
  for(const [v,c,kind] of JOBS){
    await p.goto(`file://${D}index.html?v=${v}&c=${c}`);
    await p.waitForFunction(()=>window.__millAt&&document.getElementById('mk').hidden,null,{timeout:90000});await p.waitForTimeout(800);
    await p.evaluate(k=>{window.__freeT=k==='hub'||k==='side'},kind);
    if(kind!=='page')await p.evaluate(()=>{const h=document.getElementById('mvp');h.open=false;h.style.display='none'});
    /* freeze the sails with one pointing straight down (the critical pose) */
    await p.evaluate(k=>{const h=window.__millHub;if(!h)return;const r=h.rot;Object.defineProperty(r.rotation,'z',{get:()=>0,set:()=>{},configurable:true});r.rotation.set(0,0,0)},kind);
    if(kind.startsWith('az')){const [a,e,d]=kind.slice(2).split('_').map(Number);await p.evaluate(o=>window.__R3.focusMill(o),{az:a,el:e,d,centre:1})}
    else if(kind==='hub')await p.evaluate(()=>window.__R3.focusMill({az:.62,el:.12,d:2.6,h:1.42,r:.35,centre:1}));
    else if(kind==='side')await p.evaluate(()=>window.__R3.focusMill({az:1.62,el:.06,d:3.3,h:1.05,r:.25,centre:1}));
    else await p.evaluate(()=>document.getElementById('mfocus').click());
    await p.waitForTimeout(1500);
    const out=kind==='page'?D+'page_panel.png':`${D}cv${v}_${kind}.png`;
    await (kind==='page'?p.locator('#fig'):p.locator('#fig')).screenshot({path:out});console.log(out)}
  console.log('errs',JSON.stringify(errs));await b.close()})();
