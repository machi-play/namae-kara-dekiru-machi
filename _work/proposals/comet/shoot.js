// node shoot.js '[[v,"kind"],...]' -> c{v}_{kind}.png ; kinds: def (starting view), look (after 彗星を見る), side (look, then turned 60° right), top (high view), phone (390x780 default+look), page (with panel)
const {chromium}=require('playwright');
const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/',D='/home/user/proposals/comet/';
const JOBS=JSON.parse(process.argv[2]||'null')||[0,1,2,3,4,5].flatMap(v=>[[v,'def'],[v,'look']]);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  const errs=[];
  for(const [v,kind] of JOBS){const phone=kind.startsWith('phone');
    const p=await b.newPage({viewport:phone?{width:390,height:800}:{width:1100,height:900},deviceScaleFactor:phone?2:1});p.on('pageerror',e=>errs.push(v+kind+': '+e.message));
    await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'})});
    await p.goto(`file://${D}index.html?v=${v}`);
    await p.waitForFunction(()=>window.__R3&&document.getElementById('mk').hidden&&window.__R3.dbg().skyDome,null,{timeout:90000});await p.waitForTimeout(1500);
    if(kind!=='page')await p.evaluate(()=>{const h=document.getElementById('cvp');h.open=false;h.style.display='none'});
    await p.evaluate(()=>{document.activeElement.blur();scrollTo(0,0)});
    if(kind.includes('look')||kind==='side'){await p.evaluate(()=>window.__R3.lookComet({now:1}));await p.waitForTimeout(800)}
    if(kind==='side'){await p.evaluate(()=>{const {camera,controls,THREE}=window.__R3.dbg();camera.position.sub(controls.target).applyAxisAngle(new THREE.Vector3(0,1,0),.22).add(controls.target);controls.update()});await p.waitForTimeout(800)}
    if(kind==='top'){await p.evaluate(()=>{const {camera,controls,THREE}=window.__R3.dbg();const o=camera.position.clone().sub(controls.target),s=new THREE.Spherical().setFromVector3(o);s.phi=controls.minPolarAngle;camera.position.copy(controls.target).add(o.setFromSpherical(s));controls.update()});await p.waitForTimeout(800)}
    if(kind==='anim'){await p.evaluate(()=>window.__R3.lookComet({now:1}));await p.waitForTimeout(500);await p.locator('#fig').screenshot({path:`${D}c${v}_animA.png`});await p.waitForTimeout(8000);await p.locator('#fig').screenshot({path:`${D}c${v}_animB.png`});console.log('anim',v);await p.close();continue}
    if(kind==='page')await p.screenshot({path:`${D}c${v}_page.png`});else await p.locator('#fig').screenshot({path:`${D}c${v}_${kind}.png`});
    console.log('shot',v,kind);await p.close()}
  console.log('errors:',errs.slice(0,8).join('\n')||'none');await b.close()})();
