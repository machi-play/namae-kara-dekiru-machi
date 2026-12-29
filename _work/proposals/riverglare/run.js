/* renders every variant x time x season x camera, a river mask per view, and a two-frame pair per view (reduced motion)
   node run.js OUTDIR [times] [seasons] [variants] */
const {chromium}=require('/opt/node-tools/node_modules/playwright');
const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const OUT=process.argv[2],TS=(process.argv[3]||'昼,夕方,夜').split(','),SS=(process.argv[4]||'夏,冬').split(','),VS=(process.argv[5]||'0,1,2,3,4').split(',').map(Number);
const fs=require('fs');fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const ctx=await b.newContext({viewport:{width:900,height:620},reducedMotion:'reduce'});
const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('console: '+m.text())});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
const st=p.locator('#stage');
for(const s of SS)for(const t of TS){
  await p.goto(`file://${__dirname}/index.html?v=0&t=${encodeURIComponent(t)}&s=${encodeURIComponent(s)}&c=river`);await p.waitForTimeout(9000);
  await p.evaluate(()=>document.body.classList.add('shot'));
  const info=await p.evaluate(()=>window.__RGinfo());if(info.t!==t||info.s!==s)errs.push('override failed '+t+s);
  for(const c of ['river','all']){
    await p.evaluate(c=>document.querySelector(`#rgp [data-c="${c}"]`).click(),c);await p.waitForTimeout(800);
    await p.evaluate(()=>window.__RGmask(1));await p.waitForTimeout(500);await st.screenshot({path:`${OUT}/mask_${t}_${s}_${c}.png`});
    await p.evaluate(()=>window.__RGmask(0));await p.waitForTimeout(500);
    for(const v of VS){await p.evaluate(v=>document.querySelector(`#rgp [data-v="${v}"]`).click(),v);await p.waitForTimeout(700);
      await st.screenshot({path:`${OUT}/v${v}_${t}_${s}_${c}.png`});await p.waitForTimeout(400);await st.screenshot({path:`${OUT}/v${v}_${t}_${s}_${c}_f2.png`})}}
  console.log('done',s,t)}
/* a low, grazing view along the river (for variant 4) by day */
console.log('ERRORS',errs.length,JSON.stringify(errs.slice(0,8)));await b.close()})();
