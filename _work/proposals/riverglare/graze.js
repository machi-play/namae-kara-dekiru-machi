/* low, grazing view of the river by day (and at sunset) for v0/v2/v4: node graze.js OUTDIR */
const {chromium}=require('/opt/node-tools/node_modules/playwright');
const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';const OUT=process.argv[2];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const ctx=await b.newContext({viewport:{width:900,height:620},reducedMotion:'reduce'});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
for(const t of (process.env.TS||'昼,夕方').split(',')){await p.goto(`file://${__dirname}/index.html?t=${encodeURIComponent(t)}&s=夏`);await p.waitForTimeout(9000);await p.evaluate(()=>document.body.classList.add('shot'));
 /* turn so the camera faces the sun side (sun reflection in view), low polar angle */
 for(const az of (process.env.AZ||'0,1').split(',').map(Number)){await p.evaluate(az=>{const ctl=window.__ctl,cam=window.__cam;window.__RGaim();const tg=ctl.target.clone(),d=cam.position.distanceTo(tg),pol=78*Math.PI/180,a=az>1?az*Math.PI/180:(az?Math.PI/4+Math.PI:Math.PI/4);cam.position.set(tg.x+Math.sin(pol)*Math.sin(a)*d,tg.y+Math.cos(pol)*d,tg.z+Math.sin(pol)*Math.cos(a)*d);ctl.update()},az);
  for(const v of [0,2,4]){await p.evaluate(v=>document.querySelector(`#rgp [data-v="${v}"]`).click(),v);await p.waitForTimeout(700);await p.locator('#stage').screenshot({path:`${OUT}/g_v${v}_${t}_${az}.png`})}}}
console.log('ERRORS',errs.length,errs.slice(0,5));await b.close()})();
