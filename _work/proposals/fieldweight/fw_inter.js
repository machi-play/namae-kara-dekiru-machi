// node fw_inter.js OUT.json ROUNDS : one page; every round rebuilds each row in place (random order) and benches it, so slow drifts of the shared machine hit all rows alike
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const OUT=process.argv[2],R=+(process.argv[3]||5),ROWS='natsu:0,natsu:1,natsu:2,natsu:3,aki:0,aki:1,aki:2,aki:3,max:0,avg:0'.split(',');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:900,height:640}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('console:'+m.text())});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'}));
await p.goto('file:///home/user/proposals/fieldweight/index.html#v0-avg');
await p.waitForFunction(()=>window.__R3&&window.__R3.ready&&document.getElementById('mk').hidden&&window.__fwBuildMs,null,{timeout:180000});
await p.evaluate(()=>{document.getElementById('fig').scrollIntoView({block:'center'});document.getElementById('fwlive').style.display='none'});
const res=[];
for(let r=0;r<R;r++){const order=[...ROWS].sort(()=>Math.random()-.5);
 for(const row of order){const [k,v]=row.split(':');const h=`#v${v}${k==='natsu'?'':'-'+k}`;
  await p.evaluate(h=>{history.replaceState(null,'',h);window.__fwShow()},h);await p.waitForTimeout(500);
  const o={round:r,k,v:+v,all:await p.evaluate(()=>window.__fwBench(6,1))};
  if(k==='natsu'||k==='aki'){await p.evaluate(()=>window.__fwCam('near'));o.near=await p.evaluate(()=>window.__fwBench(6,1))}
  res.push(o);console.log(r,row,Math.round(o.all.median),o.near?Math.round(o.near.median):'',Math.round(o.all.build));fs.writeFileSync(OUT,JSON.stringify(res))}}
console.log('errs',errs.length,JSON.stringify(errs.slice(0,5)));fs.writeFileSync(OUT.replace('.json','_errs.json'),JSON.stringify(errs));await b.close()})();
