// node pshot_hole.js (pshot.js waiting 6 s, past the app's notice) page.html outdir v,v,.. scene,scene cam : screenshots of the comparison page's #fig, one browser, one page at a time
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [HTML,OUT,VS,SC,CAM]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const v of VS.split(','))for(const sc of SC.split(',')){if(require('fs').existsSync(`${OUT}/p_v${v}_${sc}_${CAM}.png`))continue;const p=await b.newPage({viewport:{width:1100,height:900},deviceScaleFactor:2});let errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
  await p.goto('file://'+HTML+'?sc='+encodeURIComponent(sc)+'#v'+v,{timeout:0,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__lgReady,null,{timeout:0});
  await p.evaluate(cam=>window.__lgSet({cam}),CAM);await p.waitForTimeout(6000);
  const el=await p.$('#fig');await el.screenshot({path:`${OUT}/p_v${v}_${sc}_${CAM}.png`,timeout:0});console.log(v,sc,CAM,'errors',errs.length,errs.slice(0,2).join('|'));await p.close()}
 await b.close()})();
