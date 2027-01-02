const {chromium,devices}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const f of ['orig.html','test.html'])for(const [nm,vp] of [['pc',{viewport:{width:1280,height:900}}],['sp',devices['iPhone 13']]]){
 const ctx=await b.newContext(vp);const p=await ctx.newPage();const err=[];p.on('pageerror',e=>err.push(e.message));
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const u=r.request().url().split('three@0.160.0/')[1];r.fulfill({path:'/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/'+u,contentType:'application/javascript'})});
 await p.goto('file://'+path.resolve(f));await p.waitForFunction(()=>!document.getElementById('opw'),null,{timeout:30000});await p.waitForTimeout(500);
 const g=await p.evaluate(()=>{const h=document.querySelector('#pcard h2').getBoundingClientRect(),s=document.getElementById('story').getBoundingClientRect();return {gap:Math.round(s.top-h.bottom)}});
 await p.locator('#pcard').screenshot({path:`${nm}_${f.replace('.html','')}_pre.png`});
 await p.fill('#n1','山田');await p.selectOption('#b1m','4');await p.click('#go');await p.waitForTimeout(6000);
 const g2=await p.evaluate(()=>{const h=document.querySelector('#pcard h2').getBoundingClientRect(),m=document.getElementById('mean').getBoundingClientRect();return {pre:document.getElementById('pcard').classList.contains('pre'),meanH:Math.round(m.height),gap:Math.round(m.top-h.bottom)}});
 await p.locator('#pcard').screenshot({path:`${nm}_${f.replace('.html','')}_post.png`});
 console.log(f,nm,'empty',JSON.stringify(g),'made',JSON.stringify(g2),'err',err.length);await ctx.close()}
await b.close()})();
