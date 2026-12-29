const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [HTML,OUT,TI,NAMES]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1000,height:900},deviceScaleFactor:1,reducedMotion:'reduce'});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+HTML+'#v5');await p.waitForFunction(()=>window.__lgReady,null,{timeout:600000});
 for(const n of NAMES.split(',')){const n0=await p.evaluate(()=>window.__lgBuilt||0);
  await p.evaluate(([t,n])=>{window.__ZOCFG.towns[t][0]=n;window.__lgSet({town:t,v:5,scene:'春',cam:'path'})},[+TI,n]);
  await p.waitForFunction(n=>(window.__lgBuilt||0)>n&&!window.__R3.busy,n0,{timeout:600000});await p.waitForTimeout(1500);await p.evaluate(()=>window.__lgCam());await p.waitForTimeout(500);
  const r=await p.evaluate(()=>{const c=document.querySelector('#fig canvas');c.scrollIntoView();const a=c.getBoundingClientRect();return {x:a.x,y:a.y,w:a.width,h:a.height}});
  await p.screenshot({path:`${OUT}/probe_${TI}_${n}.png`,clip:{x:r.x,y:r.y,width:r.w,height:Math.min(r.h,900-r.y)}});console.log('ok',n)}
 await b.close()})();
