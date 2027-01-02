// harness for the station-name page (Playwright + SwiftShader; three from the local copy)
const {chromium}=require('/opt/node-tools/node_modules/playwright');const SP='/tmp/claude-0/s/053378638906/scratchpad/';
exports.SP=SP;
exports.launch=()=>chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
exports.page=async(b,url,vp={width:1000,height:700})=>{const p=await b.newPage({viewport:vp});
  const T3=SP+'t3/node_modules/three/';await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
  p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));p.on('console',m=>{if(m.type()==='error')p.errs.push('console:'+m.text())});
  await p.addInitScript(()=>{let a=20261209;Math.random=()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}});
  await p.goto(url);return p};
exports.open=async(b,hash,vp,q='')=>{const p=await exports.page(b,'file:///home/user/proposals/stationname/stationname.html'+q+'#'+hash,vp);
  for(let i=0;i<360;i++){if(p.errs.length)throw new Error('page errors: '+p.errs.join(' | '));if(await p.evaluate(()=>!!(window.__npReady&&window.__R3&&!window.__R3.busy)))break;await p.waitForTimeout(500)}
  await p.evaluate(()=>{const st=document.createElement('style');st.textContent='#done{display:none!important}';document.head.appendChild(st)});await p.waitForTimeout(800);return p};
exports.set=async(p,o)=>{await p.evaluate(o=>{window.__snSet(o)},o);await p.waitForFunction(()=>window.__R3&&!window.__R3.busy,null,{timeout:180000});await p.waitForTimeout(700)};
exports.TB=4192000;
exports.sim=async(p,ms)=>p.evaluate(([ms,TB])=>{window.__simHold=true;const {anim}=window.__R3.dbg();for(let t=TB+ms-4000;t<=TB+ms;t+=16)anim.forEach(f=>{try{f(t)}catch(e){}});return true},[ms,exports.TB]);
