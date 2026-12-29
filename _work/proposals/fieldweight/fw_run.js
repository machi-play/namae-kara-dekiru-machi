// node fw_run.js OUT.json [rows] : fresh page per row (#vN-town), bench at 全体 (and 花畑アップ for flower towns), optional screenshots (SHOT=1)
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const OUT=process.argv[2],ROWS=(process.argv[3]||'natsu:0,natsu:1,natsu:2,natsu:3,aki:0,aki:1,aki:2,aki:3,max:0,avg:0').split(',');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:900,height:640}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('console:'+m.text())});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'}));
const res=[];const shot=async f=>{const bb=await p.locator('#fig').boundingBox();await p.screenshot({path:f,clip:bb,timeout:120000})};
for(const row of ROWS){const [k,v]=row.split(':');const h=`#v${v}${k==='natsu'?'':'-'+k}`;
 await p.goto('about:blank');await p.goto('file:///home/user/proposals/fieldweight/index.html'+h);
 await p.waitForFunction(()=>window.__R3&&window.__R3.ready&&document.getElementById('mk').hidden&&window.__fwBuildMs,null,{timeout:180000});
 await p.evaluate(()=>window.__fwShow());await p.evaluate(()=>{document.getElementById('fig').scrollIntoView({block:'center'});document.getElementById('fwlive').style.display='none'});await p.waitForTimeout(4000);
 const info=await p.evaluate(()=>window.__fwInfo());
 const B=async()=>process.env.NOBENCH?{}:await p.evaluate(()=>window.__fwBench(8,3));const r={k,v:+v,info,...await B()};
 if(process.env.SHOT)await shot(`/home/user/proposals/fieldweight/shots/${k}_v${v}_all.png`);
 if(k==='natsu'||k==='aki'){await p.evaluate(()=>window.__fwCam('near'));await p.waitForTimeout(1500);r.near=await B();
   if(process.env.SHOT)await shot(`/home/user/proposals/fieldweight/shots/${k}_v${v}_near.png`)}
 res.push(r);console.log(JSON.stringify(r));fs.writeFileSync(OUT,JSON.stringify(res))}
console.log('errs',errs.length,JSON.stringify(errs.slice(0,5)));fs.writeFileSync(OUT.replace('.json','_errs.json'),JSON.stringify(errs));await b.close()})();
