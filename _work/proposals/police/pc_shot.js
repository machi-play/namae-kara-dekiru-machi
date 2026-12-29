// node pc_shot.js OUTDIR "v,t,cam[,file];..." [name]   (traffic paused so every shot shows the same moment)
const {chromium}=require('playwright');
const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const OUT=process.argv[2],JOBS=process.argv[3].split(';').filter(Boolean).map(s=>s.split(',')),NAME=process.argv[4]||'';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1100,height:760}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('console '+m.text())});
await p.addInitScript(()=>{window.__pcStop=true});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
for(const [v,t,cam,fn] of JOBS){
 await p.goto('about:blank');
 await p.goto(`file:///home/user/proposals/police/index.html?t=${encodeURIComponent(t)}&cam=${cam}`+(NAME?`&n=${encodeURIComponent(NAME)}`:'')+`#v${v}`);
 await p.waitForFunction(()=>window.__R3&&document.getElementById('mk')&&document.getElementById('mk').hidden&&window.__pcSettled,null,{timeout:120000}).catch(e=>errs.push('wait '+e.message));
 await p.waitForTimeout(2500);
 await p.evaluate(()=>{document.activeElement&&document.activeElement.blur();scrollTo(0,0);document.getElementById('pcp').open=false;window.__cam()});
 await p.waitForTimeout(1800);
 for(let tr=0;tr<3;tr++){try{await p.locator('#fig').screenshot({path:`${OUT}/${fn||('v'+v+'_'+t+'_'+cam)}.png`,timeout:90000});break}catch(e){console.log('retry',e.message.slice(0,60))}}
 console.log(v,t,cam,fn||'');}
console.log('errors',errs.length);console.log(errs.slice(0,8).join('\n'));await b.close()})();
