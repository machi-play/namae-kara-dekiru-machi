// node pagetest.js page.html outprefix : open #v0 and #v1, town 0, spot camera; errors + screenshots (dsf 2)
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';const [HTML,OUT]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const [v,tw,sc,cam] of (process.env.JOBS?JSON.parse(process.env.JOBS):[[1,5,'昼','all'],[1,6,'夜','spot']])){const p=await b.newPage({viewport:{width:1100,height:900},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
  await p.goto('file://'+HTML+'#v'+v);await p.waitForFunction(()=>window.__lgReady,null,{timeout:180000});
  if(tw||sc!=='昼'){await p.evaluate(([tw,sc])=>window.__lgSet({town:tw,scene:sc}),[tw,sc]);await p.waitForTimeout(3000);await p.waitForFunction(()=>window.__R3&&!window.__R3.busy,null,{timeout:180000});await p.waitForTimeout(8000)}
  await p.evaluate(c=>window.__lgSet({cam:c}),cam);await p.waitForTimeout(2500);await p.evaluate(()=>{const e=document.getElementById('fig');window.scrollTo(0,e.getBoundingClientRect().top+scrollY-40)});await p.waitForTimeout(500);
  await p.screenshot({path:`${OUT}_v${v}_t${tw}.png`,timeout:240000});console.log(v,tw,await p.evaluate(()=>document.querySelector('#n1')&&document.querySelector('#n1').value+' '+(window.town&&window.town.name)),'errs',errs.length,errs.slice(0,3).join(' | '));await p.close()}
 await b.close()})();
