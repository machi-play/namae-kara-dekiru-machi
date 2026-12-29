// the patched app itself (main + pkg + fix_fireworks2.py): build a fireworks town, let it run, count errors, one screenshot
const {chromium}=require('playwright');const SP='/tmp/claude-0/s/053378638906/scratchpad/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const f of process.argv.slice(2)){const ctx=await b.newContext({viewport:{width:1000,height:800},deviceScaleFactor:1});
 await ctx.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>r.fulfill({path:SP+'t3/node_modules/three/'+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'}));
 await ctx.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await ctx.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
 const p=await ctx.newPage(),errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.goto('file://'+f);await p.waitForTimeout(3000);await p.fill('#n1','炎川');await p.fill('#b1','2000-07-01').catch(()=>{});await p.click('#go');
 await p.waitForTimeout(60000);const mk=await p.evaluate(()=>{const m=document.getElementById('mk');if(m&&!m.hidden)m.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));return 1});
 await p.waitForTimeout(25000);await p.locator('#fig canvas').first().screenshot({path:SP+'fw2/main_'+f.split('/').pop()+'.png'}).catch(e=>errs.push('shot '+e.message));
 console.log(f.split('/').pop(),'errors',errs.length,errs.slice(0,3).join(' | ').slice(0,300));await ctx.close()}
await b.close()})();
