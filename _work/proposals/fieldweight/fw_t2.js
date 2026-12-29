const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:900,height:640}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('console:'+m.text())});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'}));
await p.goto('file:///home/user/proposals/fieldweight/index.html#v0');
await p.waitForFunction(()=>window.__R3&&window.__R3.ready&&document.getElementById('mk').hidden&&window.__fwBuildMs,null,{timeout:180000});
await p.evaluate(()=>{document.getElementById('fig').scrollIntoView({block:'center'});document.getElementById('fwlive').style.display='none'});
for(const v of [0,4,5,6]){await p.evaluate(h=>{history.replaceState(null,'',h);window.__fwShow()},'#v'+v);
 for(const w of (process.env.W||'all,near,low').split(',')){await p.evaluate(w=>window.__fwCam(w),w);await p.waitForTimeout(2500);
  const o=await p.evaluate(()=>({...window.__fwLast(),...window.__fwShown(),drawn:window.__fwRegs().reduce((s,r)=>s+r.drawn,0)}));
  const bb=await p.locator('#fig').boundingBox();await p.screenshot({path:`/tmp/claude-0/s/053378638906/scratchpad/t2_v${v}_${w}.png`,clip:bb,timeout:120000});console.log(v,w,JSON.stringify(o))}}
console.log('errs',errs.length,JSON.stringify(errs.slice(0,5)));await b.close()})();
