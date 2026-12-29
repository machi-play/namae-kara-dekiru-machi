// node anim.js [outdir] -> v3: a shooting star fixed at mid-flight (sv3_shoot.png, plus a close crop), counts real spawns in 30 s, and checks that reduced motion shows none
const {chromium}=require('playwright');
const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/',D='/home/user/proposals/starsky/',OUT=process.argv[2]||D;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  for(const rm of ['no-preference','reduce']){const p=await b.newPage({viewport:{width:1000,height:760},reducedMotion:rm});
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'})});
  await p.goto(`file://${D}index.html?v=3&n=${encodeURIComponent('朔')}&m=8`);
  await p.waitForFunction(()=>window.__R3&&document.getElementById('mk').hidden&&window.__R3.dbg().world,null,{timeout:90000});
  await p.evaluate(()=>{document.getElementById('svp').style.display='none';window.__R3.lowView()});
  let seen=0;const t0=Date.now();while(Date.now()-t0<30000){if(await p.evaluate(()=>window.__R3.dbg().skyDome.children.some(o=>o.isMesh&&o.visible&&o.material.vertexColors)))seen++;await p.waitForTimeout(300)}
  console.log(rm,'samples with a shooting star in 30 s:',seen);
  if(rm!=='reduce'){await p.evaluate(()=>{window.__shootFix={x:-.35,y:.7,ang:.7,sx:1,k:.5}});await p.waitForTimeout(1200);await p.locator('#fig').screenshot({path:`${OUT}/sv3_shoot.png`});await p.evaluate(()=>{window.__shootFix=null})}
  await p.close()}
  await b.close()})();
