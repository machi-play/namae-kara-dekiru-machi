// node fw_probe.js '<json list of [n1,b1,n2,b2]>' [measure]
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:900,height:640}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('console:'+m.text())});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'}));
if(process.env.NOFONT)await p.route(/fonts\.(googleapis|gstatic)/,r=>r.abort());
await p.goto('file:///home/user/proposals/fieldweight/index.html'+(process.env.H||''));await p.waitForFunction(()=>window.__R3&&window.__R3.ready&&document.getElementById('mk').hidden,null,{timeout:180000});
await p.waitForTimeout(1500);
for(const t of JSON.parse(process.argv[2])){const info=await p.evaluate(t=>window.__fwTown(...t),t);await p.evaluate(()=>document.getElementById('fig').scrollIntoView({block:'center'}));
 let m={};if(process.argv[3]){m=await p.evaluate(s=>window.__fwBench(s),+process.argv[3])}else{await p.waitForTimeout(400);m=await p.evaluate(()=>({...window.__fwLast(),geo:window.__R3.dbg().renderer.info.memory.geometries,build:window.__fwBuildMs}))}
 console.log(JSON.stringify({t,info,m}))}
console.log('errs',errs.length,JSON.stringify(errs.slice(0,5)));await b.close()})();
