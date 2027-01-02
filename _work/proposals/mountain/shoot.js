// node shoot.js OUTDIR "v,s,t,n,cam;..."  -> OUTDIR/v{v}_{n}_{s}_{t}_{cam}.png
const L=require('./lib.js');const fs=require('fs');
(async()=>{const out=process.argv[2];fs.mkdirSync(out,{recursive:true});const jobs=process.argv[3].split(';').map(j=>j.split(','));const b=await L.launch();
const [v0,s0,t0,n0]=jobs[0];const VP=process.env.VP?JSON.parse(process.env.VP):{width:960,height:640};const p=await L.open(b,`v${v0[0]}${v0[1]||''}${v0[2]==='2'?'&w=2':''}&s=${s0}&t=${t0}&n=${encodeURIComponent(n0)}`,VP);
if(process.env.H45){await p.evaluate(()=>{const c=document.getElementById('fig');c.style.height=(c.clientWidth*1.25)+'px'});await p.waitForTimeout(800);await p.evaluate(()=>window.__R3.mtView('all'))}
await p.evaluate(()=>{const st=document.createElement('style');st.textContent='#done{display:none!important} #mvp{display:none!important}';document.head.appendChild(st)});
const cur={v:v0,s:s0,t:t0,n:n0};
const click=async sel=>{const b0=await p.evaluate(()=>window.__mtB);await p.evaluate(s=>document.querySelector(s).click(),sel);await p.waitForFunction(b0=>window.__mtB>b0,b0,{timeout:120000}).catch(e=>console.log('timeout',sel));await p.waitForTimeout(1200)};
for(const [v,s,t,n,cam] of jobs){if(n!==cur.n){await click(`[data-n="${n}"]`);cur.n=n}if(s!==cur.s){await click(`[data-s="${s}"]`);cur.s=s}if(t!==cur.t){await click(`[data-t="${t}"]`);cur.t=t}if(v!==cur.v){const b0=await p.evaluate(()=>window.__mtB);await p.evaluate(c=>window.__mtSet(+c[0],c[1]||'a',+(c[2]||1)),v);await p.waitForFunction(b0=>window.__mtB>b0,b0,{timeout:120000});await p.waitForTimeout(1200);cur.v=v}
  await p.evaluate(c=>{window.__R3.mtView(c)},cam);await p.waitForTimeout(900);await p.locator('#fig canvas').first().screenshot({path:`${out}/v${v}_${n}_${s}_${t}_${cam}.png`});console.log('shot',v,n,s,t,cam)}
console.log('errors',p.errs.length,p.errs.slice(0,5));await b.close()})();
