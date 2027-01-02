// shared harness
const {chromium}=require('playwright');const SP='/tmp/claude-0/s/053378638906/scratchpad/';
exports.open=async(b,hash,vp={width:1000,height:700},init)=>{const p=await b.newPage({viewport:vp});
  const T3=SP+'t3/node_modules/three/';await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));p.on('console',m=>{if(m.type()==='error')p.errs.push('console:'+m.text())});
  await p.addInitScript(()=>{let a=20261209;Math.random=()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}});
  if(init)await p.addInitScript(init);
  await p.goto('file:///home/user/proposals/mountain/live.html#'+hash);
  await p.waitForFunction(()=>window.__R3&&window.__mtB&&document.getElementById("stage").parentNode.id==="fig",null,{timeout:90000});
  await p.waitForFunction(()=>!window.__R3.busy,null,{timeout:120000}).catch(()=>{});await p.waitForTimeout(2500);return p};
exports.launch=()=>chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
