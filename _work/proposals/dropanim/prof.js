const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const T=+(process.env.T||0),FIX=process.env.FIX||'',V=process.env.V||'1',RUNS=+(process.env.RUNS||2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const out=[];
for(let run=0;run<RUNS;run++){
const p=await b.newPage({viewport:{width:900,height:640}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
await p.goto(`file:///home/user/proposals/dropanim/index.html?nobuild#v${V}-s100-t${T}-pA${FIX}`);
for(let i=0;i<100;i++){await p.waitForTimeout(200);if(await p.evaluate(()=>!!(window.__RVC&&window.__R3&&window.__R3.reveal&&window.__ren)))break}
await p.waitForTimeout(1500);
const r=await p.evaluate(()=>new Promise(res=>{const ren=__ren,o=ren.render.bind(ren);const F=[];let cur={rj:0,prog:0};ren.render=(s,c)=>{const t0=performance.now();o(s,c);cur.rj+=performance.now()-t0;cur.prog=ren.info.programs.length};
  let last=performance.now(),run=true,t0=last;const L=()=>{if(!run)return;const n=performance.now();F.push({t:last-t0,dt:n-last,rj:cur.rj,prog:cur.prog,mk:!document.getElementById('mk').hidden,out:document.getElementById('mk').classList.contains('out'),rv:!!__RVC.running,done:!document.getElementById('done').hidden});cur={rj:0,prog:cur.prog};last=n;requestAnimationFrame(L)};requestAnimationFrame(L);
  window.__rvAgain();const chk=setInterval(()=>{if(__RVC.doneAt&&performance.now()-__RVC.doneAt>800){run=false;clearInterval(chk);res({F,PM:(window.__PM||[]).map(x=>[x[0],x[1]-t0,x[2]-x[1]]),lift:__RVC.liftMs,start:__RVC.startAt-t0,end:__RVC.doneAt-t0,pre:[__RVC.prepMs,__RVC.revealMs,__RVC.usedPrep]})}},50)}));
const long=r.F.filter(f=>f.dt>50);const ph=f=>f.rv?'drop':f.out?'fade':f.mk?'overlay':f.done?'badge':'?';
console.log(`run${run} T${T} fix=${FIX||'none'} frames ${r.F.length} max ${Math.max(...r.F.map(f=>f.dt)).toFixed(0)}ms >50ms: ${long.length} build ${JSON.stringify(r.PM.slice(-1))} lift ${r.lift&&r.lift.toFixed(0)} drop ${r.start.toFixed(0)}-${r.end.toFixed(0)} pre ${JSON.stringify(r.pre)}`);
console.log(' top:',r.F.map((f,i)=>({...f,i})).sort((a,b)=>b.dt-a.dt).slice(0,8).map(f=>`${f.t.toFixed(0)}:${f.dt.toFixed(0)}ms[${ph(f)} rj${f.rj.toFixed(0)} prog${f.prog}]`).join(' '));
out.push({run,r,errs});await p.close()}
fs.writeFileSync(`/home/user/proposals/dropanim/m/prof_t${T}${FIX?'_fix':''}.json`,JSON.stringify(out));await b.close()})();
