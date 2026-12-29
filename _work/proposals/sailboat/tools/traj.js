// node traj.js html n b optsJSON out.json : boat positions every 100 ms over 300 s + land cells + wind
const {chromium}=require('playwright');const fs=require('fs');const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const [HTML,n,bd,O,OUT]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:300,height:200}});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+HTML);await p.waitForFunction(()=>window.__mk&&window.__R3g,null,{timeout:120000});
 await p.evaluate(([n,bd,o])=>window.__mk(n,bd,o),[n,bd,JSON.parse(O)]);await p.waitForFunction(()=>!window.__R3g.busy,null,{timeout:600000,polling:200});
 const r=await p.evaluate(()=>{const T=window.__town,L=T.lay,N=L.N,A=window.__getAnim(),B=window.__boats,tr=B.map(()=>[]);
  for(let t=0;t<=300000;t+=100){A.forEach(f=>{try{f(t)}catch(e){}});B.forEach((g,i)=>tr[i].push([+g.position.x.toFixed(4),+g.position.z.toFixed(4),+g.rotation.y.toFixed(4),+(g.children.find(c=>c.isGroup&&c.position.y>.1)?.rotation.y||0).toFixed(3)]))}
  return {N,wind:T.wind,land:L.all.filter(c=>c.t!=='sea').map(c=>[c.i-N/2,c.j-N/2]),tr,whr:L.whr||null}});
 fs.writeFileSync(OUT,JSON.stringify(r));await b.close()})();
