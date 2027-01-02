// node page.js file.html outprefix [sets json]: open the test page, apply each set via __lgSet, screenshot whole frame
const {chromium}=require('playwright');const fs=require('fs');const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const [HTML,OUT,SETS]=process.argv.slice(2);const sets=JSON.parse(SETS||'[{}]');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1100,height:900},deviceScaleFactor:2});const errs=[];
 p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
 await p.goto('file://'+HTML+(sets[0].hash||''));await p.waitForFunction(()=>window.__lgReady,null,{timeout:120000});await p.waitForTimeout(1500);const BB=await p.evaluate(()=>{const r=document.getElementById('fig').getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height}});
 for(let i=0;i<sets.length;i++){const s=sets[i];const o={...s};delete o.hash;if(Object.keys(o).length){await p.evaluate(o=>window.__lgSet(o),o);await p.waitForTimeout(800);await p.waitForFunction(()=>window.__R3&&!window.__R3.busy,null,{timeout:180000});await p.waitForTimeout(1500)}
  await p.waitForTimeout(1500);{const R=await p.evaluate(()=>{const r=document.getElementById('fig').getBoundingClientRect();return {x:Math.max(0,r.x),y:Math.max(0,r.y),width:r.width,height:Math.min(r.height,innerHeight-Math.max(0,r.y))}});await p.screenshot({path:`${OUT}_${i}.png`,clip:R,timeout:180000})}const st=await p.evaluate(()=>[window.__lgState(),location.hash,(window.__lgFoc||[]).length]);console.log(i,JSON.stringify(st))}
 console.log('errors',errs.length,errs.slice(0,5).join(' | '));await b.close()})();
