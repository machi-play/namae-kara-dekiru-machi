// node orc_shot.js OUTDIR "v,s,t,view;..."  view=far|close|top
const {chromium}=require('playwright');
const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const OUT=process.argv[2],JOBS=process.argv[3].split(';').map(s=>s.split(',')),NAME=process.argv[4]||'';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1100,height:760}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
for(const [v,s,t,view,fn] of JOBS){
 await p.goto(`file:///home/user/proposals/orchard/index.html?v=${v}&s=${encodeURIComponent(s)}&t=${encodeURIComponent(t)}`+(NAME?`&n=${encodeURIComponent(NAME)}`:''));
 await p.waitForFunction(()=>window.__R3&&document.getElementById('mk')&&document.getElementById('mk').hidden&&window.__orcCells,null,{timeout:90000}).catch(e=>errs.push('wait '+e.message));
 await p.waitForTimeout(2500);
 await p.evaluate(()=>{document.activeElement&&document.activeElement.blur();scrollTo(0,0)});
 if(view==='close')await p.evaluate(()=>window.__R3.focusOrc());
 if(view==='close2')await p.evaluate(()=>window.__R3.focusOrc({d:1.8,el:.32,h:.12,az:-.4}));
 if(view==='top')await p.evaluate(()=>window.__R3.focusOrc({d:3.5,el:1.2}));
 if(view==='closep')await p.evaluate(()=>{document.getElementById('ovp').open=false;window.__R3.focusOrc()});
 if(view==='farp')await p.evaluate(()=>{document.getElementById('ovp').open=false});
 await p.waitForTimeout(1800);
 await p.locator('#fig').screenshot({path:`${OUT}/${fn||('v'+v+'_'+s+'_'+t+'_'+view)}.png`});
 const n=await p.evaluate(()=>window.__orcCells.length);console.log(v,s,t,view,'cells',n);}
console.log(errs.slice(0,5).join('\n'));await b.close()})();
