const {chromium,devices}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const f of ['test.html','orig.html']){for(const [x,y,ms] of [[60,600,800],[370,20,1500],[200,150,300],[20,640,4000]]){
 const ctx=await b.newContext({...devices['iPhone 13']});const p=await ctx.newPage();const err=[];p.on('pageerror',e=>err.push(e.message));p.on('console',m=>{if(m.type()==='error')err.push(m.text())});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const u=r.request().url().split('three@0.160.0/')[1];r.fulfill({path:'/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/'+u,contentType:'application/javascript'})});
 await p.goto('file://'+path.resolve(f));await p.waitForTimeout(ms);
 const hit=await p.evaluate(([x,y])=>{const e=document.elementFromPoint(x,y);return e?(e.id||e.className||e.tagName):null},[x,y]);const before=await p.evaluate(()=>!!document.getElementById('opw'));console.log('hit',hit);await p.touchscreen.tap(x,y);await p.waitForTimeout(400);
 const after=await p.evaluate(()=>!!document.getElementById('opw'));const sy=await p.evaluate(()=>scrollY);
 console.log(f,x,y,ms,'before',before,'after',after,'scrollY',sy,'err',err.length,err.slice(0,2));await ctx.close()}}
await b.close()})();
