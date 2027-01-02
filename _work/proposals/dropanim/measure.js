const {chromium}=require('playwright');const fs=require('fs');
const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const OUT='/home/user/proposals/dropanim/m/';fs.mkdirSync(OUT,{recursive:true});
const TOWNS=(process.env.TOWNS||'0,1').split(',').map(Number);const VS=(process.env.VS||'0,1,2,3,4,5').split(',').map(Number);
const DO_STRIP=!process.env.NOSTRIP,DO_PERF=!process.env.NOPERF,WEBP_T=process.env.WEBP_T?+process.env.WEBP_T:-1;
const res=fs.existsSync(OUT+'res.json')?JSON.parse(fs.readFileSync(OUT+'res.json','utf8')):{};
const raf2=p=>p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:900,height:640}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
for(const t of TOWNS){
  await p.goto('file:///home/user/proposals/dropanim/index.html?v=0&t='+t);
  for(let i=0;i<80;i++){await p.waitForTimeout(500);if(await p.evaluate(()=>window.__RVC&&window.__RVC.doneAt))break}
  const badge=await p.evaluate(()=>!document.getElementById('done').hidden);
  await p.addStyleTag({content:'#rvx,#done,#mk{display:none!important}'});
  await p.evaluate(()=>{__ctl.autoRotate=false;__ctl.enableDamping=false;__ctl.update();const r=__ren,o=r.render.bind(r);window.__rj=0;window.__rc=0;r.render=(s,c)=>{const t0=performance.now();o(s,c);window.__rj+=performance.now()-t0;window.__rc++}});
  await p.waitForTimeout(800);
  const town=await p.evaluate(()=>({name:__town.name,ter:__town.ter,fx:[...__town.fx]}));
  const R=res['t'+t]=res['t'+t]||{town,badge,v:{}};R.town=town;R.badge=badge;
  /* static baseline: frame interval with shadows every frame vs frozen */
  if(DO_PERF){R.base=await p.evaluate(async()=>{const run=n=>new Promise(res=>{const f=[];let l=performance.now();const L=()=>{const n2=performance.now();f.push(n2-l);l=n2;if(f.length<n)requestAnimationFrame(L);else res(f.slice(2))};requestAnimationFrame(L)});
    const a=await run(14);__ren.shadowMap.autoUpdate=false;const b=await run(14);__ren.shadowMap.autoUpdate=true;const i=__ren.info.render;
    const avg=x=>x.reduce((p,q)=>p+q,0)/x.length;return {live:avg(a),frozen:avg(b),calls:i.calls,tris:i.triangles}})}
  for(const v of VS){const rv=R.v[v]=R.v[v]||{};
    if(DO_PERF){await p.evaluate(v=>{__RVC.v=v;__RVC.speed=1;__RVC.manual=false},v);
      rv.perf=await p.evaluate(()=>new Promise(res=>{__RVC.log=[];__RVC.tlog=[];const fr=[],rj=[];let l=0,run=true;window.__rj=0;
        const L=()=>{if(!run)return;const n=performance.now();if(l){fr.push(n-l);rj.push(window.__rj)}window.__rj=0;l=n;requestAnimationFrame(L)};
        const t0=performance.now();__R3.reveal(()=>{run=false;const lg=__RVC.log;res({wall:performance.now()-t0,frames:fr,renderJs:rj,move:lg.map(x=>x.ms),fly:lg.map(x=>x.fly),touched:lg.map(x=>x.touched),liftMs:__RVC.liftMs,units:__RVC.units,inst:__RVC.inst,patches:__RVC.patches,tlog:__RVC.tlog.map(([a,b])=>[a-t0,b])});__RVC.log=null;__RVC.tlog=null});requestAnimationFrame(L)}));
      await p.waitForTimeout(400);console.log('perf',t,v,rv.perf.frames.length,'frames avg',(rv.perf.frames.reduce((a,b)=>a+b,0)/rv.perf.frames.length).toFixed(1),'move avg',(rv.perf.move.reduce((a,b)=>a+b,0)/rv.perf.move.length).toFixed(2))}
    if(DO_STRIP){await p.evaluate(v=>{__RVC.v=v;__RVC.manual=true;window.__dn=0;__R3.reveal(()=>{window.__dn=1})},v);const dur=await p.evaluate(()=>__rvDur());rv.dur=dur;rv.lo=[];
      const n=Math.ceil(dur/.1);for(let i=0;i<=n;i++){const tt=Math.min(i*.1,dur);await p.evaluate(tt=>__rvSet(tt),tt);const c=await p.evaluate(()=>__rvChk());rv.lo.push(c?c.lo:null);await raf2(p);
        await p.locator('#fig').screenshot({path:`${OUT}s_t${t}_v${v}_${String(i).padStart(2,'0')}.png`})}
      await p.evaluate(()=>{__rvFinish();__RVC.manual=false});await raf2(p);rv.dn=await p.evaluate(()=>window.__dn);
      await p.locator('#fig').screenshot({path:`${OUT}s_t${t}_v${v}_end.png`});console.log('strip',t,v,n,'minLo',Math.min(...rv.lo.filter(x=>x!==null)).toFixed(4),'done',rv.dn)}
    if(WEBP_T===t){await p.evaluate(v=>{__RVC.v=v;__RVC.manual=true;__R3.reveal(()=>{})},v);const dur=await p.evaluate(()=>__rvDur());const n=Math.ceil(dur/.05);
      for(let i=0;i<=n+6;i++){await p.evaluate(tt=>__rvSet(tt),Math.min(i*.05,dur));await raf2(p);await p.locator('#fig').screenshot({path:`${OUT}w_v${v}_${String(i).padStart(3,'0')}.png`})}
      await p.evaluate(()=>{__rvFinish();__RVC.manual=false});console.log('webp',v,n)}
  }
  if(t===TOWNS[0]){R.poses=await p.evaluate(()=>{const o={};for(let v=0;v<6;v++){const a=[];for(let i=0;i<=500;i++){const r=__rvPose(v,i/500);a.push([r.y,r.sx,r.sy])}o[v]=a}return {o,V:__RVVAR}})}
  fs.writeFileSync(OUT+'res.json',JSON.stringify(res));
}
console.log('ERR',errs.length,errs.slice(0,5).join('\n'));res.errs=errs;fs.writeFileSync(OUT+'res.json',JSON.stringify(res));await b.close()})();
