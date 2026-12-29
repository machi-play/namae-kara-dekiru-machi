const {chromium}=require('playwright');const fs=require('fs');
const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const OUT=process.env.OUT||'/home/user/proposals/dropanim/q/';const PM=process.env.PM||'A';fs.mkdirSync(OUT,{recursive:true});
const T=+(process.env.T||1),VS=(process.env.VS||'0,1,2,3,4,5').split(',').map(Number),STEP=+(process.env.STEP||100),MAXF=+(process.env.MAXF||200),SPEED=process.env.SPEED||'100';
const res=fs.existsSync(OUT+'seq.json')?JSON.parse(fs.readFileSync(OUT+'seq.json','utf8')):{};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const v of VS){
  const ctx=await b.newContext({viewport:{width:900,height:640}});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.clock.install({time:new Date('2026-12-09T10:00:00')});await p.clock.pauseAt(new Date('2026-12-09T10:00:02'));
  await p.addInitScript(()=>{const D0=Date.now();performance.now=()=>Date.now()-D0;window.__rafN=0;const r=window.requestAnimationFrame;window.requestAnimationFrame=f=>r(t=>{window.__rafN++;f(t)})});
  await p.goto(`file:///home/user/proposals/dropanim/index.html?nobuild#v${v}-s${SPEED}-t${T}-p${PM}`);
  for(let i=0;i<200;i++){await p.clock.runFor(100);if(await p.evaluate(()=>!!(window.__RVC&&window.__R3&&window.__R3.reveal&&document.getElementById('rvxCombo').textContent)))break}
  await p.addStyleTag({content:'#rvx{display:none!important}'});
  await p.evaluate(()=>{__RVC.chk=true;__ctl.autoRotate=false;
    window.__sync=ST=>{const now=performance.now();document.getAnimations().forEach(a=>{if(a.__t0===undefined)a.__t0=now-ST/2;a.pause();a.currentTime=now-a.__t0})}});
  const rec=[];await p.evaluate(()=>{window.__rvAgain()});
  let tDone=null;
  for(let f=0;f<MAXF;f++){await p.clock.runFor(STEP);await p.evaluate(s=>__sync(s),STEP);
    const s=await p.evaluate(()=>({mk:!document.getElementById('mk').hidden,mkOut:document.getElementById('mk').classList.contains('out'),run:!!__RVC.running,done:!document.getElementById('done').hidden,doneAt:__RVC.doneAt,startAt:__RVC.startAt,birds:(()=>{let n=0,ok=0;__scene.traverse(o=>{if(o.userData&&o.userData.bird){n++;if(o.parent&&o.parent.parent===__scene||o.parent===__scene||(o.parent&&!o.parent.name.startsWith('rvPivot')))ok++}});return n+'/'+ok})(),pre:__RVC.usedPrep,lo:__RVC.lo,same:__RVC.same,diff:__RVC.diff,now:performance.now(),raf:window.__rafN}));
    rec.push(s);await p.locator('#fig').screenshot({path:`${OUT}v${v}_t${T}${PM==='A'?'':'_p'+PM}_${String(f).padStart(3,'0')}.png`});
    if(s.done&&tDone===null)tDone=f;if(tDone!==null&&f>=tDone+14)break}
  const go=rec[0].now-STEP;const ph=k=>rec.findIndex(k);
  const sum={v,T,frames:rec.length,step:STEP,mkOutAt:ph(s=>s.mkOut)*STEP/1000,dropStart:rec.find(s=>s.startAt)?(rec.find(s=>s.startAt).startAt-go)/1000:null,dropEnd:rec.find(s=>s.doneAt)?(rec.find(s=>s.doneAt).doneAt-go)/1000:null,badgeAt:ph(s=>s.done)*STEP/1000,
    badgeAfterLanding:rec.findIndex(s=>s.done)>=rec.findIndex(s=>s.doneAt),minLo:Math.min(...rec.map(s=>s.lo).filter(x=>x!==null&&x<1e8)),same:rec[rec.length-1].same,errs};
  sum.pm=PM;sum.birds=rec.map(r=>r.birds).filter((x,i,a)=>a.indexOf(x)===i);sum.pre=rec.map(r=>r.pre).filter((x,i,a)=>a.indexOf(x)===i);sum.plants=await p.evaluate(()=>__RVC.plants);sum.units=await p.evaluate(()=>__RVC.units+__RVC.inst);res['v'+v+'_t'+T+(PM==='A'?'':'_p'+PM)]={sum,rec};fs.writeFileSync(OUT+'seq.json',JSON.stringify(res));console.log(JSON.stringify(sum));await ctx.close()}
await b.close()})();
