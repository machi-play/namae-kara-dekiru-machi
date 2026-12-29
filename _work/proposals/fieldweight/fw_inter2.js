// node fw_inter2.js OUT.json ROUNDS [SHOT=1] : one page; each round rebuilds every row in place (random order) and benches it at each view
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const OUT=process.argv[2],R=+(process.argv[3]||4);
const ROWS=[];for(const k of ['natsu','aki'])for(const v of [0,3,4,5,6])ROWS.push([k,v,['all','near','low']]);ROWS.push(['max',0,['all']],['avg',0,['all']]);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:900,height:640}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('console:'+m.text())});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'}));
await p.goto('file:///home/user/proposals/fieldweight/index.html#v0-avg');
await p.waitForFunction(()=>window.__R3&&window.__R3.ready&&document.getElementById('mk').hidden&&window.__fwBuildMs,null,{timeout:180000});
await p.evaluate(()=>{document.getElementById('fig').scrollIntoView({block:'center'});document.getElementById('fwlive').style.display='none'});
const res=[];const shot=async f=>{const bb=await p.locator('#fig').boundingBox();await p.screenshot({path:f,clip:bb,timeout:120000})};
for(let r=0;r<R;r++){const order=process.env.SHOT?ROWS:[...ROWS].sort(()=>Math.random()-.5);
 for(const [k,v,views] of order){if(process.env.SHOT&&(v===3||k==='max'||k==='avg'))continue;const h=`#v${v}${k==='natsu'?'':'-'+k}`;
  await p.evaluate(h=>{history.replaceState(null,'',h);window.__fwShow()},h);await p.waitForTimeout(500);const o={round:r,k,v,build:await p.evaluate(()=>window.__fwBuildMs),views:{}};
  for(const w of views){await p.evaluate(w=>window.__fwCam(w),w);
   if(process.env.SHOT){await p.waitForTimeout(2500);await shot(`/home/user/proposals/fieldweight/shots2/${k}_v${v}_${w}.png`);continue}
   o.views[w]=await p.evaluate(()=>window.__fwBench(5,1))}
  res.push(o);console.log(r,k,v,Object.entries(o.views).map(([w,x])=>w+':'+Math.round(x.median)+'/'+x.shown).join(' '));fs.writeFileSync(OUT,JSON.stringify(res))}}
console.log('errs',errs.length,JSON.stringify(errs.slice(0,5)));fs.writeFileSync(OUT.replace('.json','_errs.json'),JSON.stringify(errs));await b.close()})();
