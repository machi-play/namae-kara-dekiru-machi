// sheet.js: screenshots for preview.png. One page; the panel's buttons switch design / season / time; the camera presets frame portal 0 of 滝台.
const {chromium}=require('playwright');const SP='/tmp/claude-0/s/053378638906/scratchpad/',O='/home/user/proposals/tunnel/shots/';
const MODE=process.argv[2]||'grid';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:900,height:620}});
const T3=SP+'t3/node_modules/three/';await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
const errs=[];p.on('pageerror',e=>{errs.push(e.message);console.log('PERR',e.message)});
await p.addInitScript(()=>{let a=20261209;Math.random=()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}});
const town=process.env.TOWN||'滝台';
await p.goto('file:///home/user/proposals/tunnel/index.html#v0&s=春&t=昼&n='+encodeURIComponent(town));await p.waitForFunction(()=>window.__R3&&window.__tunP&&window.__tunReal&&document.getElementById("stage").parentNode.id==="fig",null,{timeout:60000});await p.waitForFunction(()=>!window.__R3.rvBusy(),null,{timeout:120000});await p.waitForTimeout(2000);
await p.evaluate(()=>{document.getElementById('tvp').open=false;const st=document.createElement('style');st.textContent='#done{display:none!important} #tvp{display:none!important}';document.head.appendChild(st)});
const click=async sel=>{const b0=await p.evaluate(()=>window.__tunB);await p.evaluate(s=>document.querySelector(s).click(),sel);await p.waitForFunction(b0=>window.__tunB>b0,b0,{timeout:90000}).catch(()=>{});await p.waitForTimeout(1500)};
const shot=async(cam,f,pi=0)=>{await p.evaluate(([c,i])=>{window.__T=200000;window.__R3.tunView(c,i)},[cam,pi]);await p.waitForTimeout(900);await p.locator('#fig').screenshot({path:O+f})};
if(MODE==='grid'){for(const [s,t,lab] of [['春','昼','day'],['春','夜','night'],['冬','昼','winter']]){await click(`[data-s="${s}"]`);await click(`[data-t="${t}"]`);
  for(const v of [0,1,2,3,4]){await click(`[data-v="${v}"]`);await shot('front',`v${v}_${lab}_front.png`);await shot('oblique',`v${v}_${lab}_oblique.png`);if(lab==='day'){await shot('low',`v${v}_${lab}_low.png`);await shot('all',`v${v}_${lab}_all.png`)}console.log(v,lab)}}}
if(MODE==='car'){/* a car driving into portal 0 over 2 s */for(const [v,t,lab] of [[1,'昼','day'],[3,'夜','night'],[0,'昼','day']]){await click(`[data-t="${t}"]`);await click(`[data-v="${v}"]`);
  await p.evaluate(()=>{window.__T=300000;window.__R3.tunView('car',0);window.__R3.tunSend(0,.4,true)});
  let T=0;for(const ms of [0,500,1000,1500,2000]){await p.evaluate(async n=>{for(let k=0;k<n;k++){window.__T+=40;await new Promise(r=>requestAnimationFrame(r))}},Math.round((ms-T)/40));T=ms;await p.waitForTimeout(300);await p.locator('#fig').screenshot({path:O+`car_v${v}_${lab}_${ms}.png`})}console.log('car',v,lab)}}
if(MODE==='train'){for(const [v,t,lab] of [[1,'昼','day'],[4,'夜','night']]){await click(`[data-t="${t}"]`);await click(`[data-v="${v}"]`);await p.evaluate(()=>window.__R3.tunView('railo',0));
  for(const f of [.9,.925,.95,.975,.995]){await p.evaluate(f=>{window.__T=16000*20+f*16000},f);await p.waitForTimeout(900);await p.locator('#fig').screenshot({path:O+`train_v${v}_${lab}_${f}.png`})}console.log('train',v,lab)}}
console.log('errors',errs.length);await b.close()})();
