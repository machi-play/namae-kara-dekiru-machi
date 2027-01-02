// node probe.js app.html out.json name,name,... month,month,...  : time, season, fx and the number of yards with a 物干し for each name and birth month (layout only, no build)
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [SRC,OUT,NS,MS]=process.argv.slice(2);const INST=OUT.replace(/\.json$/,'_probe.html');
require('/tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/instr2.js')(SRC,INST);
let h=fs.readFileSync(INST,'utf8');const a="window.__LMALL=";if(h.split(a).length!==2)throw new Error('anchor');
h=h.replace(a,()=>"window.__lay=(n,b)=>{const t=makeTown('one',n,b);t.lay=layout(t);return {n,b,time:t.time,season:t.season,fx:[...t.fx],shed:t.lay.all.filter(c=>c.use&&c.use.k==='shed').length}};"+a);fs.writeFileSync(INST,h);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+INST);await p.waitForFunction(()=>window.__lay,null,{timeout:180000});
 const R=[];for(const n of NS.split(','))for(const m of MS.split(',')){const bd=`2000-${String(m).padStart(2,'0')}-01`;R.push(await p.evaluate(([n,bd])=>window.__lay(n,bd),[n,bd]))}
 fs.writeFileSync(OUT,JSON.stringify(R));R.forEach(r=>console.log(r.n,r.b,r.time,r.season,r.shed,r.fx.join(',')));console.log('errors',errs.length,errs.slice(0,2).join('|'));await b.close()})();
