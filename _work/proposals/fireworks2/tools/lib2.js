// harness for fireworks2.html (after /home/user/proposals/newparts/lib.js)
const {chromium}=require('playwright');const SP='/tmp/claude-0/s/053378638906/scratchpad/';
exports.SP=SP;
exports.launch=()=>chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
exports.open=async(b,hash,vp={width:1000,height:700},file='/home/user/proposals/fireworks2/fireworks2.html')=>{const ctx=await b.newContext({viewport:vp,deviceScaleFactor:1});
  const T3=SP+'t3/node_modules/three/';await ctx.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await ctx.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await ctx.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
  const p=await ctx.newPage();p.errs=[];p.on('pageerror',e=>p.errs.push(e.message+' @'+(e.stack||'').split('\n').slice(1,3).join(' ')));p.on('console',m=>{if(m.type()==='error'||(m.type()==='warning'&&/^THREE\./.test(m.text())&&!/KHR_parallel/.test(m.text())))p.errs.push('console:'+m.text())});
  await p.addInitScript(()=>{let a=20261209;Math.random=()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}});
  await p.goto('file://'+file+'#'+hash);
  for(let i=0;i<400;i++){if(p.errs.length)throw new Error('page errors: '+p.errs.join(' | '));if(await p.evaluate(()=>!!(window.__npReady&&window.__R3&&!window.__R3.busy)))break;await p.waitForTimeout(500)}
  await p.evaluate(()=>{const st=document.createElement('style');st.textContent='#done{display:none!important}';document.head.appendChild(st)});await p.waitForTimeout(600);return p};
exports.set=async(p,o)=>{await p.evaluate(o=>{window.__npSet(o)},o);await p.waitForFunction(()=>window.__R3&&!window.__R3.busy&&window.__fw2,null,{timeout:240000});await p.waitForTimeout(500);await p.evaluate(()=>window.__npCam())};
exports.shot=async(p,path)=>{await p.evaluate(()=>{if(!document.getElementById('npHideUI')){const st=document.createElement('style');st.id='npHideUI';st.textContent='#fig *:not(canvas):not(#stage):not(#fig){visibility:hidden!important}#fig canvas,#stage{visibility:visible!important}';document.head.appendChild(st)}});await p.locator('#fig canvas').first().screenshot({path,timeout:120000})};
exports.TB=4192000;
/* hold every animation at the moment shell b is age seconds into its cycle (tc) */
exports.at=async(p,b,tc,back=3000)=>p.evaluate(([b,tc,back,TB])=>{window.__simHold=true;const {anim}=window.__R3.dbg(),F=window.__fw2,P=F.T.P,ph=F.sh[b].ph;
  let t=(tc*1000/P-ph)*P;t+=Math.ceil((TB-t)/P)*P;for(let x=t-back;x<=t;x+=16)anim.forEach(f=>{try{f(x)}catch(e){}});anim.forEach(f=>{try{f(t)}catch(e){}});return t},[b,tc,back,exports.TB]);
