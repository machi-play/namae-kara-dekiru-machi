const {chromium}=require('playwright');const fs=require('fs');
const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const OUT='/home/user/proposals/dropanim/m/';const TOWNS=(process.env.TOWNS||'0,1,2,3').split(',').map(Number);const ROUNDS=+(process.env.ROUNDS||3);
const res={};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1000,height:700}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
for(const t of TOWNS){
  await p.goto('file:///home/user/proposals/dropanim/index.html?v=0&t='+t);
  for(let i=0;i<80;i++){await p.waitForTimeout(500);if(await p.evaluate(()=>window.__RVC&&window.__RVC.doneAt))break}
  const badge=await p.evaluate(()=>!document.getElementById('done').hidden);
  await p.addStyleTag({content:'#rvx,#done,#mk{display:none!important}'});
  await p.evaluate(()=>{__ctl.autoRotate=false;const r=__ren,o=r.render.bind(r);window.__rj=0;window.__rcalls=0;r.render=(s,c)=>{const t0=performance.now();o(s,c);window.__rj+=performance.now()-t0;window.__rcalls+=r.info.render.calls}});
  await p.waitForTimeout(800);
  const R=res['t'+t]={town:await p.evaluate(()=>({name:__town.name,ter:__town.ter,fx:[...__town.fx]})),badge,base:[],v:{}};
  for(let r=0;r<ROUNDS;r++){
    R.base.push(await p.evaluate(async()=>{const run=n=>new Promise(res=>{const f=[],rj=[],rc=[];let l=performance.now();const L=()=>{const n2=performance.now();f.push(n2-l);rj.push(__rj);rc.push(__rcalls);__rj=0;__rcalls=0;l=n2;if(f.length<n)requestAnimationFrame(L);else res({f:f.slice(2),rj:rj.slice(2),rc:rc.slice(2)})};requestAnimationFrame(L)});
      const avg=x=>x.reduce((p,q)=>p+q,0)/x.length;const a=await run(12);__ren.shadowMap.autoUpdate=false;const b=await run(12);__ren.shadowMap.autoUpdate=true;__ren.shadowMap.needsUpdate=true;
      return {live:avg(a.f),frozen:avg(b.f),rjLive:avg(a.rj),rjFrozen:avg(b.rj),callsLive:avg(a.rc),callsFrozen:avg(b.rc)}}));
    for(let v=0;v<6;v++){await p.evaluate(v=>{__RVC.v=v;__RVC.speed=1;__RVC.manual=false},v);
      const x=await p.evaluate(()=>new Promise(res=>{__RVC.log=[];__RVC.tlog=[];const fr=[],rj=[],rc=[];let l=0,run=true;__rj=0;__rcalls=0;
        const L=()=>{if(!run)return;const n=performance.now();if(l){fr.push(n-l);rj.push(__rj);rc.push(__rcalls)}__rj=0;__rcalls=0;l=n;requestAnimationFrame(L)};
        const t0=performance.now();__R3.reveal(()=>{run=false;const lg=__RVC.log;res({wall:performance.now()-t0,frames:fr,renderJs:rj,calls:rc,move:lg.map(x=>x.ms),fly:lg.map(x=>x.fly),liftMs:__RVC.liftMs,units:__RVC.units,inst:__RVC.inst,patches:__RVC.patches,tlog:__RVC.tlog.map(([a,b])=>[a-t0,b])});__RVC.log=null;__RVC.tlog=null});requestAnimationFrame(L)}));
      (R.v[v]=R.v[v]||[]).push(x);await p.waitForTimeout(300);
      const avg=a=>a.reduce((p,q)=>p+q,0)/a.length;console.log('t',t,'r',r,'v',v,'frame',avg(x.frames).toFixed(0),'rj',avg(x.renderJs).toFixed(1),'move',avg(x.move).toFixed(2),'max',Math.max(...x.move).toFixed(1),'calls',avg(x.calls).toFixed(0),'lift',x.liftMs.toFixed(0))}}
  fs.writeFileSync(OUT+'perf2.json',JSON.stringify(res))}
res.errs=errs;fs.writeFileSync(OUT+'perf2.json',JSON.stringify(res));console.log('ERR',errs.length,errs.slice(0,3).join('|'));await b.close()})();
