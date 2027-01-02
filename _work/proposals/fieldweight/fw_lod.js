const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:900,height:640}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('console:'+m.text())});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'}));
await p.goto('file:///home/user/proposals/fieldweight/index.html#v5'+(process.env.T||''));
await p.waitForFunction(()=>window.__R3&&window.__R3.ready&&document.getElementById('mk').hidden&&window.__fwBuildMs,null,{timeout:180000});
await p.evaluate(()=>{document.getElementById('fig').scrollIntoView({block:'center'});document.getElementById('fwlive').style.display='none'});
for(const v of [5,6]){await p.evaluate(h=>{history.replaceState(null,'',h);window.__fwShow()},'#v'+v+(process.env.T||''));
 await p.evaluate(()=>window.__fwCam('far'));await p.waitForTimeout(2500);
 console.log(v,JSON.stringify(await p.evaluate(()=>({...window.__fwLast(),...window.__fwShown()}))));
 const bb=await p.locator('#fig').boundingBox();await p.screenshot({path:`/tmp/claude-0/s/053378638906/scratchpad/lod_v${v}.png`,clip:bb,timeout:120000})}
console.log('errs',errs.length);await b.close()})();
