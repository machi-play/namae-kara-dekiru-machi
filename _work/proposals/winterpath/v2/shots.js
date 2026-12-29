// node shots.js page.html outdir towns(csv idx) vars(csv) cam : panel + 3D view of the test page at deviceScaleFactor 2; skips existing files, reopens after a crash
const {chromium}=require('playwright');const fs=require('fs');
const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [HTML,OUT,TW,VV,CAM]=process.argv.slice(2);fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});let p=null,errs=[];
 const fresh=async()=>{if(p)await p.close().catch(()=>{});p=await b.newPage({viewport:{width:1100,height:1000},deviceScaleFactor:2});p.setDefaultTimeout(600000);p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
  await p.goto('file://'+HTML+'#v0');await p.waitForFunction(()=>window.__lgReady,null,{timeout:600000})};
 const todo=[];for(const t of TW.split(',').map(Number))for(const v of VV.split(',').map(Number)){const f=`${OUT}/t${t}_v${v}_${CAM||'path'}.png`;if(!fs.existsSync(f))todo.push([t,v,f])}
 for(let i=0,tries=0;i<todo.length;i++){const [t,v,f]=todo[i];
  try{if(!p)await fresh();const n0=await p.evaluate(()=>window.__lgBuilt||0);
   await p.evaluate(([t,v,c])=>window.__lgSet({town:t,v,scene:'冬',cam:c}),[t,v,CAM||'path']);
   await p.waitForFunction(n=>(window.__lgBuilt||0)>n&&!window.__R3.busy,n0,{timeout:600000});await p.waitForTimeout(2500);
   await p.evaluate(()=>window.__lgCam());await p.waitForTimeout(800);
   const r=await p.evaluate(()=>{const z=document.getElementById('zop');z.scrollIntoView();const a=z.getBoundingClientRect(),b=document.getElementById('fig').getBoundingClientRect();return {y:a.y,h:b.bottom-a.y}});await p.waitForTimeout(300);
   await p.screenshot({path:f,clip:{x:0,y:r.y,width:1100,height:Math.min(r.h,1000-r.y)}});console.log('shot',t,v,errs.length);tries=0}
  catch(e){console.log('crash',t,v,e.message.slice(0,80));if(++tries<4){i--;p=null}else tries=0}}
 console.log('errors',JSON.stringify(errs.slice(0,5)));await b.close()})();
