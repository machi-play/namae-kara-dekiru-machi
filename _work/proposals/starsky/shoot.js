// node shoot.js '[[v,"星","over"],...]' outdir  -> {out}/sv{v}_{name}_{kind}.png ; kinds: over (default view), low (the app's lowest view, 「空を見上げる」), sky (free eye at the island edge looking out and up), page
const {chromium}=require('playwright');
const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/',D='/home/user/proposals/starsky/';
const JOBS=JSON.parse(process.argv[2]||'null')||[0,1,2,3,4].flatMap(v=>[[v,'星','over'],[v,'星','low'],[v,'星','sky']]);const OUT=process.argv[3]||D;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  const p=await b.newPage({viewport:{width:1000,height:760}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'})});
  for(const [v,n,kind,c] of JOBS){
    await p.goto(`file://${D}index.html?v=${v}&n=${encodeURIComponent(n)}&m=8&c=${c||'stars'}`);
    await p.waitForFunction(()=>window.__R3&&document.getElementById('mk').hidden&&window.__R3.dbg().world,null,{timeout:90000});await p.waitForTimeout(1500);
    if(kind!=='page')await p.evaluate(()=>{const h=document.getElementById('svp');h.style.display='none'});
    if(kind.startsWith('low'))await p.evaluate(k=>{window.__R3.lowView();const a=+(k.slice(3)||0)*Math.PI/180;if(a){const {camera:c,controls:t}=window.__R3.dbg();c.position.sub(t.target).applyAxisAngle(new (c.up.constructor)(0,1,0),a).add(t.target);t.update()}},kind);
    if(kind==='sky')await p.evaluate(()=>{window.__freeT=1;const {camera:cam,controls:ctl}=window.__R3.dbg();ctl.minDistance=0;ctl.maxDistance=1e9;ctl.minPolarAngle=0;ctl.maxPolarAngle=Math.PI;
      const T=ctl.target.clone(),o=cam.position.clone().sub(T),d=o.length(),hx=o.x/Math.hypot(o.x,o.z),hz=o.z/Math.hypot(o.x,o.z);cam.position.set(T.x+hx*d*.8,T.y+d*.12,T.z+hz*d*.8);ctl.target.set(T.x,T.y+d*.5,T.z);ctl.update()});
    await p.waitForTimeout(1800);
    const out=`${OUT}/sv${v}_${n}_${kind}${c?'_'+c:''}.png`;
    await p.locator('#fig').screenshot({path:out});console.log(out)}
  console.log('errs',JSON.stringify(errs));await b.close()})();
