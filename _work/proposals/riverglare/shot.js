/* node shot.js OUTDIR "v,t,s,c" ...   -> OUTDIR/v{v}_{t}_{s}_{c}.png ; prints page errors */
const {chromium}=require('/opt/node-tools/node_modules/playwright');
const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [OUT,...jobs]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const ctx=await b.newContext({viewport:{width:900,height:620},reducedMotion:process.env.RM?'reduce':'no-preference'});
const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('console: '+m.text())});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
let last='';
for(const j of jobs){const [v,t,s,c]=j.split(',');const key=t+s;
  if(key!==last){await p.goto(`file://${__dirname}/index.html?v=${v}&t=${encodeURIComponent(t)}&s=${encodeURIComponent(s)}&c=${c}`);await p.waitForTimeout(9000);last=key;
    await p.evaluate(()=>document.body.classList.add('shot'))}
  await p.evaluate(([v,c])=>{document.querySelector(`#rgp [data-v="${v}"]`).click();document.querySelector(`#rgp [data-c="${c}"]`).click()},[v,c]);await p.waitForTimeout(1200);
  await p.locator('#stage').screenshot({path:`${OUT}/v${v}_${t}_${s}_${c}.png`});
  console.log(j,JSON.stringify(await p.evaluate(()=>window.__RGinfo())))}
console.log('ERRORS',errs.length,errs.slice(0,8).join('\n'));await b.close()})();
